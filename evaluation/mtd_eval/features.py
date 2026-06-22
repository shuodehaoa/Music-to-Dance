"""Motion feature extractors for distributional metrics (FID / Diversity).

The survey distinguishes two standard feature spaces (Sec. 5.1.2):

* **Geometric** features (``FID_g`` / ``Div_g``): joint positions and
  velocities, root-centred and facing-aligned.
* **Kinematic** features (``FID_k`` / ``Div_k``): joint angles and angular
  velocities.

For cross-method comparability the survey recommends a *fixed benchmark feature
extractor*. When one is unavailable, the hand-crafted stacks below provide a
fully documented, deterministic alternative (root-centred, scale-normalised).
Always report which extractor was used.
"""

from __future__ import annotations

import numpy as np

from .utils import as_motion


def root_center(positions: np.ndarray, root: int = 0) -> np.ndarray:
    """Translate every frame so the root joint sits at the origin."""
    p = as_motion(positions)
    return p - p[:, root:root + 1, :]


def geometric_features(positions: np.ndarray, root: int = 0,
                       scale_normalize: bool = True) -> np.ndarray:
    r"""Per-clip geometric feature vector (FID\ :sub:`g` / Div\ :sub:`g`).

    Concatenates flattened root-centred joint positions and joint velocities,
    summarised over time by their mean and standard deviation so that clips of
    different lengths map to a fixed-dimensional descriptor.
    """
    p = root_center(positions, root)
    if scale_normalize:
        scale = np.linalg.norm(p, axis=-1).mean() + 1e-8
        p = p / scale
    vel = np.diff(p, axis=0)
    pos_flat = p.reshape(p.shape[0], -1)
    vel_flat = vel.reshape(vel.shape[0], -1)
    return np.concatenate([
        pos_flat.mean(0), pos_flat.std(0),
        vel_flat.mean(0), vel_flat.std(0),
    ])


def _bone_angles(positions: np.ndarray, skeleton_parents) -> np.ndarray:
    """Angle of each bone relative to its parent bone (radians), per frame."""
    p = as_motion(positions)
    T, J, _ = p.shape
    angles = np.zeros((T, J))
    for j, parent in enumerate(skeleton_parents):
        if parent < 0:
            continue
        bone = p[:, j] - p[:, parent]
        gp = skeleton_parents[parent]
        ref = (p[:, parent] - p[:, gp]) if gp >= 0 else np.array([0.0, 1.0, 0.0])
        ref = np.broadcast_to(ref, bone.shape)
        num = np.sum(bone * ref, axis=-1)
        den = np.linalg.norm(bone, axis=-1) * np.linalg.norm(ref, axis=-1) + 1e-8
        angles[:, j] = np.arccos(np.clip(num / den, -1.0, 1.0))
    return angles


def kinematic_features(positions: np.ndarray = None,
                       rotations: np.ndarray = None,
                       skeleton_parents=None) -> np.ndarray:
    r"""Per-clip kinematic feature vector (FID\ :sub:`k` / Div\ :sub:`k`).

    Uses joint angles and angular velocities. Provide either:

    * ``rotations`` of shape ``(T, J, R)`` (axis-angle / quaternion / 6D), used
      directly as the angle representation, **or**
    * ``positions`` plus ``skeleton_parents`` (a list giving each joint's parent
      index, ``-1`` for the root), from which bone angles are derived.
    """
    if rotations is not None:
        r = np.asarray(rotations, dtype=np.float64)
        r = r.reshape(r.shape[0], -1)
    elif positions is not None and skeleton_parents is not None:
        r = _bone_angles(positions, skeleton_parents)
    else:
        raise ValueError(
            "kinematic_features needs `rotations`, or `positions` + "
            "`skeleton_parents`")
    ang_vel = np.diff(r, axis=0)
    return np.concatenate([
        r.mean(0), r.std(0), ang_vel.mean(0), ang_vel.std(0),
    ])


def feature_matrix(clips, kind: str = "geometric", **kwargs) -> np.ndarray:
    """Stack per-clip features into an ``(N, D)`` matrix.

    ``clips`` is an iterable of motion arrays. ``kind`` is ``"geometric"`` or
    ``"kinematic"``. Extra keyword arguments are forwarded to the extractor.
    """
    extractor = {"geometric": geometric_features,
                 "kinematic": kinematic_features}[kind]
    feats = []
    for clip in clips:
        if kind == "kinematic" and "rotations" not in kwargs:
            feats.append(extractor(positions=clip, **kwargs))
        else:
            feats.append(extractor(clip, **kwargs) if kind == "geometric"
                         else extractor(**kwargs))
    return np.vstack(feats)
