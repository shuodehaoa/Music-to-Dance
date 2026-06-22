"""Distributional-quality metrics: FID and Generation Diversity (Sec. 5.1.2)."""

from __future__ import annotations

import numpy as np

try:
    from scipy.linalg import sqrtm
    _HAVE_SCIPY = True
except Exception:  # pragma: no cover
    _HAVE_SCIPY = False


def _matrix_sqrt(mat: np.ndarray) -> np.ndarray:
    """Symmetric PSD matrix square root, robust to small numerical error."""
    if _HAVE_SCIPY:
        s = sqrtm(mat)
        if np.iscomplexobj(s):
            s = s.real
        return s
    # Eigendecomposition fallback (mat is symmetric PSD by construction).
    vals, vecs = np.linalg.eigh(mat)
    vals = np.clip(vals, 0, None)
    return (vecs * np.sqrt(vals)) @ vecs.T


def frechet_distance(feats_real: np.ndarray, feats_gen: np.ndarray,
                     eps: float = 1e-6) -> float:
    r"""Fréchet Inception Distance between two feature sets (Eq. 4).

    .. math::
        \mathrm{FID} = \lVert \mu_r - \mu_g \rVert_2^2
        + \mathrm{Tr}\big(\Sigma_r + \Sigma_g
        - 2(\Sigma_r \Sigma_g)^{1/2}\big)

    ``feats_real`` / ``feats_gen`` are ``(N, D)`` matrices in an identical
    feature space (the survey stresses identical extractor and preprocessing).
    Lower is better.
    """
    xr = np.atleast_2d(np.asarray(feats_real, dtype=np.float64))
    xg = np.atleast_2d(np.asarray(feats_gen, dtype=np.float64))
    mu_r, mu_g = xr.mean(0), xg.mean(0)
    sig_r = np.cov(xr, rowvar=False)
    sig_g = np.cov(xg, rowvar=False)
    sig_r = np.atleast_2d(sig_r)
    sig_g = np.atleast_2d(sig_g)
    diff = mu_r - mu_g
    covmean = _matrix_sqrt(sig_r @ sig_g)
    if not np.isfinite(covmean).all():
        offset = np.eye(sig_r.shape[0]) * eps
        covmean = _matrix_sqrt((sig_r + offset) @ (sig_g + offset))
    fid = diff @ diff + np.trace(sig_r + sig_g - 2.0 * covmean)
    return float(max(fid, 0.0))


def diversity(feats: np.ndarray) -> float:
    r"""Generation Diversity (Eq. 5).

    .. math::
        \mathrm{Div} = \frac{1}{N(N-1)}
        \sum_{i=1}^{N-1}\sum_{j=i+1}^{N} \lVert \phi(x_i)-\phi(x_j) \rVert_2

    Uses the same feature space as :func:`frechet_distance`. The normalisation
    follows the survey's written form exactly (sum over unordered pairs divided
    by ``N(N-1)``). Higher indicates more varied outputs.
    """
    x = np.atleast_2d(np.asarray(feats, dtype=np.float64))
    n = x.shape[0]
    if n < 2:
        return 0.0
    total = 0.0
    for i in range(n - 1):
        d = np.linalg.norm(x[i] - x[i + 1:], axis=1)
        total += d.sum()
    return float(total / (n * (n - 1)))
