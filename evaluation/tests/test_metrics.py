"""Sanity / correctness tests. Run with ``pytest`` or ``python tests/test_metrics.py``."""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from mtd_eval import (  # noqa: E402
    beat_alignment_score, frechet_distance, diversity,
    physical_foot_contact, foot_skating_ratio,
    group_motion_correlation, trajectory_intersection_frequency,
    geometric_features,
)
from mtd_eval.temporal import motion_beats  # noqa: E402

FPS = 30
J = 24
LF, RF = 10, 11


def _dancer(T=180, seed=0, freq=2.0, offset=(0, 0, 0)):
    rng = np.random.default_rng(seed)
    t = np.arange(T) / FPS
    m = rng.normal(0, 0.01, size=(T, J, 3))
    m[:, :, 1] += 1.0
    m[:, LF, 1] = 0.05 * (1 + np.sin(2 * np.pi * freq * t))
    m[:, RF, 1] = 0.05 * (1 + np.sin(2 * np.pi * freq * t + np.pi))
    m[:, 1, 0] -= 0.1; m[:, 2, 0] += 0.1
    m[:, 0] += np.array(offset, float)
    return m


def test_fid_zero_for_identical_sets():
    f = np.vstack([geometric_features(_dancer(seed=i)) for i in range(6)])
    assert frechet_distance(f, f) < 1e-6


def test_fid_nonnegative_and_larger_when_different():
    a = np.vstack([geometric_features(_dancer(seed=i, freq=2.0)) for i in range(6)])
    b = np.vstack([geometric_features(_dancer(seed=i, freq=6.0)) for i in range(6)])
    assert frechet_distance(a, b) >= frechet_distance(a, a) - 1e-9


def test_diversity_zero_for_repeated_sample():
    feat = geometric_features(_dancer(seed=1))
    repeated = np.tile(feat, (5, 1))
    assert diversity(repeated) < 1e-9


def test_bas_in_unit_range():
    bas = beat_alignment_score(_dancer(seed=0), np.arange(0.5, 6, 0.5), FPS)
    assert 0.0 <= bas <= 1.0


def test_bas_perfect_when_music_beats_equal_motion_beats():
    d = _dancer(seed=3)
    mb = motion_beats(d, FPS)
    assert len(mb) > 0
    bas = beat_alignment_score(d, mb, FPS)        # beats coincide exactly
    assert bas > 0.99


def test_pfc_nonnegative():
    assert physical_foot_contact(_dancer(seed=2), LF, RF, FPS) >= 0.0


def test_fsr_in_unit_range():
    fsr = foot_skating_ratio(_dancer(seed=2), [LF, RF], FPS)
    assert 0.0 <= fsr <= 1.0


def test_gmc_synced_higher_than_random():
    g = _stack = [_dancer(seed=0), _dancer(seed=0)]      # identical => sync
    synced = group_motion_correlation(g)
    rnd = group_motion_correlation([_dancer(seed=0, freq=2.0),
                                    _dancer(seed=9, freq=5.3)])
    assert synced >= rnd
    assert synced > 0.9


def test_tif_detects_overlap_and_clears_separation():
    close = [_dancer(seed=0, offset=(0, 0, 0)), _dancer(seed=1, offset=(0.05, 0, 0))]
    far = [_dancer(seed=0, offset=(0, 0, 0)), _dancer(seed=1, offset=(5.0, 0, 0))]
    assert trajectory_intersection_frequency(close) > \
        trajectory_intersection_frequency(far)
    assert trajectory_intersection_frequency(far) == 0.0


def _run_all():
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"\nAll {len(fns)} tests passed.")


if __name__ == "__main__":
    _run_all()
