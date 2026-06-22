"""Temporal-alignment metric: Beat Alignment Score (BAS), survey Sec. 5.1.1."""

from __future__ import annotations

import numpy as np

from .utils import joint_speed, smooth, pick_peaks


def motion_beats(positions: np.ndarray, fps: float,
                 min_distance_s: float = 0.25,
                 prominence: float | None = None) -> np.ndarray:
    r"""Detect kinematic beats :math:`\mathcal{B}^{(d)}` (in seconds).

    Motion beats are local maxima of the smoothed average joint speed ``v(t)``
    (Eq. 1), with a minimum inter-peak distance and prominence threshold, per
    the survey's recommended configuration.
    """
    v = joint_speed(positions)
    v = smooth(v)
    peaks = pick_peaks(v, fps, min_distance_s=min_distance_s,
                       prominence=prominence)
    return peaks / float(fps)


def beat_alignment_score(motion_positions: np.ndarray,
                         music_beats_s,
                         fps: float,
                         sigma_s: float = 0.1,
                         direction: str = "music") -> float:
    r"""Beat Alignment Score (Eq. 3).

    .. math::
        \mathrm{BAS} = \frac{1}{|\mathcal{B}^{(m)}|}
        \sum_{t_i^{(m)}} \exp\!\Big(-\frac{\min_{t_j^{(d)}}
        (t_i^{(m)}-t_j^{(d)})^2}{2\sigma^2}\Big)

    Parameters
    ----------
    motion_positions : ``(T, J, 3)`` array.
    music_beats_s : iterable of musical beat times in **seconds**
        (e.g. from ``librosa.beat.beat_track``).
    fps : frame rate of the motion clip.
    sigma_s : Gaussian tolerance in seconds (~0.1 s in the survey).
    direction : ``"music"`` iterates over music beats and finds the nearest
        motion beat (the survey's written form). ``"motion"`` is the symmetric
        EDGE/AIST++ variant (iterate motion beats, nearest music beat).

    Returns BAS in ``[0, 1]``; higher is better.
    """
    bm = np.asarray(list(music_beats_s), dtype=np.float64)
    bd = motion_beats(motion_positions, fps)
    if direction == "music":
        anchors, targets = bm, bd
    elif direction == "motion":
        anchors, targets = bd, bm
    else:
        raise ValueError("direction must be 'music' or 'motion'")
    if len(anchors) == 0 or len(targets) == 0:
        return 0.0
    diffs = anchors[:, None] - targets[None, :]
    nearest_sq = np.min(diffs ** 2, axis=1)
    return float(np.mean(np.exp(-nearest_sq / (2.0 * sigma_s ** 2))))
