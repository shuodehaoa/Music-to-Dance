"""Low-level numerical helpers shared across metrics.

All functions operate on plain NumPy arrays so the toolkit has no hard
dependency on any deep-learning framework. Conventions used throughout:

* A *motion* clip is an array of shape ``(T, J, 3)`` holding the 3D position
  of ``J`` joints over ``T`` frames, in metres.
* ``fps`` is the frame rate of the clip; temporal tolerances in the paper are
  specified in seconds and converted to frames via ``fps``.
* ``up_axis`` selects the vertical axis (``1`` = y-up, ``2`` = z-up). Datasets
  differ, so it is always explicit.
"""

from __future__ import annotations

import numpy as np

try:  # SciPy is optional for smoothing/peak-picking; we degrade gracefully.
    from scipy.signal import savgol_filter, find_peaks
    _HAVE_SCIPY = True
except Exception:  # pragma: no cover - exercised only without SciPy
    _HAVE_SCIPY = False


def as_motion(x: np.ndarray) -> np.ndarray:
    """Validate and return a ``(T, J, 3)`` float array."""
    x = np.asarray(x, dtype=np.float64)
    if x.ndim != 3 or x.shape[-1] != 3:
        raise ValueError(f"expected motion of shape (T, J, 3), got {x.shape}")
    if x.shape[0] < 2:
        raise ValueError("motion needs at least 2 frames to form velocities")
    return x


def joint_speed(positions: np.ndarray) -> np.ndarray:
    r"""Average per-joint speed ``v(t)`` used by BAS and GMC.

    Implements Eq. (1) of the survey::

        v(t) = (1 / J) * sum_j || p_j(t) - p_j(t-1) ||

    Returns an array of length ``T`` (the first frame is set to the second
    frame's value so the output keeps the original length).
    """
    p = as_motion(positions)
    disp = np.linalg.norm(np.diff(p, axis=0), axis=-1)  # (T-1, J)
    v = disp.mean(axis=1)                                # (T-1,)
    return np.concatenate([v[:1], v])                    # pad to length T


def smooth(signal: np.ndarray, window: int = 7, poly: int = 3) -> np.ndarray:
    """Smooth a 1D signal with Savitzky-Golay (falls back to moving average)."""
    signal = np.asarray(signal, dtype=np.float64)
    if len(signal) < window:
        return signal
    if _HAVE_SCIPY:
        win = window if window % 2 == 1 else window + 1
        win = min(win, len(signal) - (1 - len(signal) % 2))
        if win <= poly:
            return signal
        return savgol_filter(signal, win, poly)
    kernel = np.ones(window) / window
    return np.convolve(signal, kernel, mode="same")


def pick_peaks(signal: np.ndarray, fps: float,
               min_distance_s: float = 0.25,
               prominence: float | None = None) -> np.ndarray:
    """Return peak frame indices with a minimum inter-peak distance.

    Matches the survey's recommendation (min distance 0.25 s, prominence
    threshold). Without SciPy a simple local-maxima rule is used.
    """
    signal = np.asarray(signal, dtype=np.float64)
    min_dist = max(1, int(round(min_distance_s * fps)))
    if prominence is None:
        prominence = 0.5 * float(np.std(signal))
    if _HAVE_SCIPY:
        peaks, _ = find_peaks(signal, distance=min_dist, prominence=prominence)
        return peaks
    # Fallback: greedy local maxima honouring the distance constraint.
    peaks = []
    last = -min_dist
    for t in range(1, len(signal) - 1):
        if signal[t] > signal[t - 1] and signal[t] >= signal[t + 1]:
            if t - last >= min_dist and signal[t] - np.median(signal) > prominence:
                peaks.append(t)
                last = t
    return np.asarray(peaks, dtype=int)


def center_of_mass(positions: np.ndarray,
                   weights: np.ndarray | None = None) -> np.ndarray:
    """Center-of-mass trajectory ``(T, 3)``.

    With ``weights`` it is a mass-weighted joint sum (per the survey's note on
    SMPL body-mass distribution); otherwise the unweighted joint centroid.
    """
    p = as_motion(positions)
    if weights is None:
        return p.mean(axis=1)
    w = np.asarray(weights, dtype=np.float64)
    w = w / w.sum()
    return np.einsum("tjc,j->tc", p, w)


def hip_width(positions: np.ndarray, left_hip: int, right_hip: int) -> float:
    """Median distance between the two hip joints; used to scale thresholds."""
    p = as_motion(positions)
    d = np.linalg.norm(p[:, left_hip] - p[:, right_hip], axis=-1)
    return float(np.median(d))


def body_height(positions: np.ndarray, up_axis: int = 1) -> float:
    """Approximate standing height = vertical extent of the joint cloud."""
    p = as_motion(positions)
    return float(p[..., up_axis].max() - p[..., up_axis].min())
