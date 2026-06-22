"""Physical-plausibility metrics: PFC and FSR (survey Sec. 5.1.3)."""

from __future__ import annotations

import numpy as np

from .utils import as_motion, center_of_mass, body_height


def physical_foot_contact(positions: np.ndarray,
                          left_foot: int, right_foot: int,
                          fps: float,
                          up_axis: int = 1,
                          com_weights: np.ndarray | None = None) -> float:
    r"""Physical Foot Contact score (Eq. 6-7).

    .. math::
        \mathrm{PFC} = \frac{1}{T\,\max_t\lVert\bar a_{COM}(t)\rVert}
        \sum_t s(t),\quad
        s(t)=\lVert\bar a_{COM}(t)\rVert\,\lVert v_L(t)\rVert\,\lVert v_R(t)\rVert

    where the up component of COM acceleration is clamped at 0
    (:math:`\bar a` zeroes downward acceleration to avoid penalising jumps).
    Follows the EDGE definition; the original implementation typically rescales
    the result (e.g. by ``1e4``) — report the convention you use.
    """
    p = as_motion(positions)
    dt = 1.0 / float(fps)

    com = center_of_mass(p, com_weights)
    vel_com = np.gradient(com, dt, axis=0)
    acc_com = np.gradient(vel_com, dt, axis=0)
    acc_com[:, up_axis] = np.maximum(acc_com[:, up_axis], 0.0)  # Eq. 7
    acc_mag = np.linalg.norm(acc_com, axis=-1)

    v_l = np.linalg.norm(np.gradient(p[:, left_foot], dt, axis=0), axis=-1)
    v_r = np.linalg.norm(np.gradient(p[:, right_foot], dt, axis=0), axis=-1)

    s = acc_mag * v_l * v_r
    denom = len(p) * (acc_mag.max() + 1e-8)
    return float(s.sum() / denom)


def foot_skating_ratio(positions: np.ndarray,
                       foot_joints,
                       fps: float,
                       up_axis: int = 1,
                       h_thr: float | None = None,
                       d_thr: float | None = None,
                       scale_by_height: bool = True) -> float:
    r"""Foot Skating Ratio (Eq. 8).

    .. math::
        \mathrm{FSR} = \frac{\sum_t \mathbb{I}[h_{\min}(t)<h_{thr}\,
        \wedge\,\Delta d_{\max}(t)>d_{thr}]}
        {\sum_t \mathbb{I}[h_{\min}(t)<h_{thr}]}

    Counts frames where a foot is near the ground yet sliding. Thresholds
    default to ``0.06*height`` and ``0.03*height`` when ``scale_by_height``
    (else the absolute 10 cm / 5 cm from the survey). Range ``[0, 1]``, lower
    is better.
    """
    p = as_motion(positions)
    foot_joints = list(foot_joints)

    if scale_by_height:
        h = body_height(p, up_axis)
        h_thr = 0.06 * h if h_thr is None else h_thr
        d_thr = 0.03 * h if d_thr is None else d_thr
    else:
        h_thr = 0.10 if h_thr is None else h_thr
        d_thr = 0.05 if d_thr is None else d_thr

    feet = p[:, foot_joints, :]                       # (T, F, 3)
    ground = feet[..., up_axis].min()                 # lowest point = floor
    height = feet[..., up_axis] - ground              # (T, F)
    h_min = height.min(axis=1)                        # (T,)

    horiz = [a for a in range(3) if a != up_axis]
    disp = np.linalg.norm(np.diff(feet[..., horiz], axis=0), axis=-1)  # (T-1,F)
    disp = np.vstack([disp[:1], disp])                # pad to T
    d_max = disp.max(axis=1)                           # (T,)

    low = h_min < h_thr
    skating = low & (d_max > d_thr)
    n_low = int(low.sum())
    if n_low == 0:
        return 0.0
    return float(skating.sum() / n_low)


def ground_penetration_rate(positions: np.ndarray, up_axis: int = 1,
                            tol: float = 0.0) -> float:
    """Fraction of frames with any joint below the ground plane.

    Complementary physical check noted in the survey (ground penetration).
    """
    p = as_motion(positions)
    ground = p[..., up_axis].min()
    below = (p[..., up_axis] < ground - tol).any(axis=1)
    return float(below.mean())
