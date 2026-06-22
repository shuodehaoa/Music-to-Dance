"""End-to-end demo: run every metric on small synthetic clips.

    python examples/demo.py

No data download required -- motions are generated procedurally so the script
doubles as a smoke test of the toolkit.
"""

import numpy as np

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from mtd_eval import (  # noqa: E402
    beat_alignment_score, frechet_distance, diversity,
    physical_foot_contact, foot_skating_ratio,
    group_motion_realism, group_motion_correlation,
    trajectory_intersection_frequency, geometric_features,
)

FPS = 30
J = 24                       # SMPL-24 layout (root=0, hips=1/2, feet=10/11)
LEFT_FOOT, RIGHT_FOOT = 10, 11


def make_dancer(T=180, seed=0, phase=0.0, offset=(0.0, 0.0, 0.0)):
    """A walking-in-place skeleton with periodic foot lift."""
    rng = np.random.default_rng(seed)
    t = np.arange(T) / FPS
    base = rng.normal(0, 0.02, size=(T, J, 3))
    base[:, :, 1] += 1.0                                  # stand upright (y-up)
    base[:, LEFT_FOOT, 1] = 0.05 * (1 + np.sin(2 * np.pi * 2 * t + phase))
    base[:, RIGHT_FOOT, 1] = 0.05 * (1 + np.sin(2 * np.pi * 2 * t + phase + np.pi))
    base[:, 1, 0] -= 0.1; base[:, 2, 0] += 0.1           # hips apart
    base[:, 0] += np.array(offset)
    return base


def main():
    real = [make_dancer(seed=i) for i in range(8)]
    gen = [make_dancer(seed=i + 100, phase=0.3) for i in range(8)]
    music_beats = np.arange(0.5, 6.0, 0.5)               # 2 Hz beat grid

    print("== Single-dancer metrics ==")
    print(f"BAS        : {beat_alignment_score(gen[0], music_beats, FPS):.4f}")
    fr = np.vstack([geometric_features(c) for c in real])
    fg = np.vstack([geometric_features(c) for c in gen])
    print(f"FID_g      : {frechet_distance(fr, fg):.4f}")
    print(f"Diversity  : {diversity(fg):.4f}")
    print(f"PFC        : {physical_foot_contact(gen[0], LEFT_FOOT, RIGHT_FOOT, FPS):.6f}")
    print(f"FSR        : {foot_skating_ratio(gen[0], [LEFT_FOOT, RIGHT_FOOT], FPS):.4f}")

    print("\n== Group metrics (3 dancers) ==")
    real_groups = [[make_dancer(seed=i, offset=(k, 0, 0)) for k in range(3)]
                   for i in range(5)]
    gen_groups = [[make_dancer(seed=i + 50, offset=(k, 0, 0)) for k in range(3)]
                  for i in range(5)]
    print(f"GMR        : {group_motion_realism(real_groups, gen_groups):.4f}")
    print(f"GMC        : {group_motion_correlation(gen_groups[0]):.4f}")
    print(f"TIF        : {trajectory_intersection_frequency(gen_groups[0]):.4f}")


if __name__ == "__main__":
    main()
