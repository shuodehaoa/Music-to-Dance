"""Multi-agent (group) coordination metrics: GMR, GMC, TIF (Sec. 5.1.4).

These formalise the metrics introduced only textually by AIOZ-GDANCE, per the
survey's central evaluation contribution.

A *group clip* is a list/array of per-dancer motions, each ``(T, J, 3)``, all
sharing the same ``T`` and joint layout.
"""

from __future__ import annotations

import numpy as np

from .utils import as_motion, joint_speed
from .distributional import frechet_distance


def _stack_group(group):
    clips = [as_motion(d) for d in group]
    T = min(c.shape[0] for c in clips)
    return np.stack([c[:T] for c in clips], axis=0)  # (N_d, T, J, 3)


# --------------------------------------------------------------------------- #
# GMR - Group Motion Realism                                                   #
# --------------------------------------------------------------------------- #
def group_feature(group, up_axis: int = 1) -> np.ndarray:
    r"""Fixed-dimensional group descriptor :math:`\mathcal{F}_{group}` (Eq. 10).

    Concatenates, with pairwise terms mean-pooled so the descriptor size is
    independent of the number of dancers (the survey's recommendation for
    variable-sized groups):

    * per-dancer individual features (mean joint speed & its variability),
    * pooled pairwise relative position/velocity features,
    * formation centroid ``c`` (2D), spatial spread ``sigma``, orientation
      ``theta``.
    """
    g = _stack_group(group)                  # (N_d, T, J, 3)
    nd = g.shape[0]
    horiz = [a for a in range(3) if a != up_axis]

    # Individual features: speed statistics per dancer.
    ind = []
    for i in range(nd):
        s = joint_speed(g[i])
        ind.append([s.mean(), s.std()])
    ind = np.asarray(ind).reshape(-1)

    # Pairwise relative position/velocity, mean-pooled over all pairs.
    root = g[:, :, 0, :]                      # (N_d, T, 3) root trajectories
    vel = np.gradient(root, axis=1)
    rel_pos, rel_vel = [], []
    for i in range(nd):
        for j in range(i + 1, nd):
            rel_pos.append(np.linalg.norm(root[i] - root[j], axis=-1).mean())
            rel_vel.append(np.linalg.norm(vel[i] - vel[j], axis=-1).mean())
    rel = np.array([np.mean(rel_pos) if rel_pos else 0.0,
                    np.std(rel_pos) if rel_pos else 0.0,
                    np.mean(rel_vel) if rel_vel else 0.0,
                    np.std(rel_vel) if rel_vel else 0.0])

    # Formation geometry on the ground plane.
    floor = root[..., horiz]                  # (N_d, T, 2)
    centroid = floor.mean(axis=0)             # (T, 2)
    c = centroid.mean(axis=0)                 # (2,)
    spread = np.linalg.norm(floor - centroid[None], axis=-1).mean()
    # Principal orientation of the mean formation (PCA angle in [0, pi)).
    pts = floor.mean(axis=1) - c              # (N_d, 2)
    if nd >= 2:
        cov = np.cov(pts, rowvar=False)
        evals, evecs = np.linalg.eigh(np.atleast_2d(cov))
        major = evecs[:, int(np.argmax(evals))]
        theta = np.arctan2(major[1], major[0]) % np.pi
    else:
        theta = 0.0
    return np.concatenate([ind, rel, c, [spread, theta]])


def group_motion_realism(real_groups, gen_groups, up_axis: int = 1) -> float:
    r"""Group Motion Realism (Eq. 9): FID in the group feature space.

    ``real_groups`` / ``gen_groups`` are iterables of group clips. Lower is
    better.
    """
    fr = np.vstack([group_feature(g, up_axis) for g in real_groups])
    fg = np.vstack([group_feature(g, up_axis) for g in gen_groups])
    return frechet_distance(fr, fg)


# --------------------------------------------------------------------------- #
# GMC - Group Motion Correlation                                              #
# --------------------------------------------------------------------------- #
def _norm_cross_corr(si: np.ndarray, sj: np.ndarray, tau_max: int) -> float:
    """max_{|tau|<=tau_max} normalised cross-correlation C_ij(tau) (Eq. 11)."""
    si = si - si.mean()
    sj = sj - sj.mean()
    best = -1.0
    for tau in range(-tau_max, tau_max + 1):
        if tau >= 0:
            a, b = si[:len(si) - tau], sj[tau:]
        else:
            a, b = si[-tau:], sj[:len(sj) + tau]
        if len(a) < 2:
            continue
        denom = np.sqrt(np.sum(a ** 2) * np.sum(b ** 2)) + 1e-8
        c = float(np.sum(a * b) / denom)
        best = max(best, c)
    return best


def group_motion_correlation(group, tau_max: int = 10) -> float:
    r"""Group Motion Correlation (Eq. 12): mean pairwise max cross-correlation.

    .. math::
        \mathrm{GMC} = \frac{2}{N_d(N_d-1)}
        \sum_{i<j}\max_{|\tau|\le\tau_{\max}} C_{ij}(\tau)

    Motion intensity ``s_i(t)`` is the average joint speed (Eq. 1), consistent
    with BAS. Higher indicates stronger inter-dancer synchronisation.
    """
    g = _stack_group(group)
    nd = g.shape[0]
    if nd < 2:
        return 0.0
    intensities = [joint_speed(g[i]) for i in range(nd)]
    total, pairs = 0.0, 0
    for i in range(nd):
        for j in range(i + 1, nd):
            total += _norm_cross_corr(intensities[i], intensities[j], tau_max)
            pairs += 1
    return float(total / pairs)


# --------------------------------------------------------------------------- #
# TIF - Trajectory Intersection Frequency                                     #
# --------------------------------------------------------------------------- #
def trajectory_intersection_frequency(group,
                                      up_axis: int = 1,
                                      left_hip: int = 1, right_hip: int = 2,
                                      radius_scale: float = 0.6,
                                      delta_scale: float = 0.3) -> float:
    r"""Trajectory Intersection Frequency (Eq. 13).

    .. math::
        \mathrm{TIF} = \frac{1}{T}\sum_t
        \mathbb{I}\big[\min_{i\ne j} d(\mathcal{B}_i(t),\mathcal{B}_j(t))<\delta\big]

    Each dancer is approximated by a vertical cylinder of radius
    ``radius_scale * hip_width``; ``delta = delta_scale * hip_width``. Distance
    is the surface gap between cylinders on the ground plane. Lower is better.
    """
    g = _stack_group(group)                  # (N_d, T, J, 3)
    nd, T = g.shape[0], g.shape[1]
    if nd < 2:
        return 0.0
    horiz = [a for a in range(3) if a != up_axis]

    hw = np.median([np.linalg.norm(g[i, :, left_hip] - g[i, :, right_hip],
                                   axis=-1).mean() for i in range(nd)])
    radius = radius_scale * hw
    delta = delta_scale * hw

    centers = g[:, :, 0, :][..., horiz]      # (N_d, T, 2) root on ground
    collide = np.zeros(T, dtype=bool)
    for i in range(nd):
        for j in range(i + 1, nd):
            center_dist = np.linalg.norm(centers[i] - centers[j], axis=-1)
            surface_gap = center_dist - 2.0 * radius      # cylinder surfaces
            collide |= surface_gap < delta
    return float(collide.mean())
