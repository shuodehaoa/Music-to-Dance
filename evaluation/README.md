# `mtd_eval` — Unified Evaluation Toolkit for Music-to-Dance Generation

Open-source reference implementations of every metric formalized in **Section 5**
of our survey *"Music-to-dance generation: A survey"* (Computational Visual
Media). The goal is a single, dependency-light codebase so that the
"reproducible protocols" described in the paper can actually be run, and so that
group-dance metrics (previously described only textually) have a canonical
implementation.

Each function's docstring cites the corresponding **equation number** in the
paper and states the *higher/lower-is-better* direction.

## Metrics

| Category | Metric | Function | Eq. | Better |
|----------|--------|----------|-----|--------|
| Temporal alignment | Beat Alignment Score (BAS) | `beat_alignment_score` | 2–3 | ↑ |
| Distributional | Fréchet Distance (FID_g / FID_k) | `frechet_distance` | 4 | ↓ |
| Distributional | Generation Diversity (Div_g / Div_k) | `diversity` | 5 | ↑ |
| Physical | Physical Foot Contact (PFC) | `physical_foot_contact` | 6–7 | see [EDGE] |
| Physical | Foot Skating Ratio (FSR) | `foot_skating_ratio` | 8 | ↓ |
| Physical | Ground Penetration Rate | `ground_penetration_rate` | §5.1.3 | ↓ |
| Group | Group Motion Realism (GMR) | `group_motion_realism` | 9–10 | ↓ |
| Group | Group Motion Correlation (GMC) | `group_motion_correlation` | 11–12 | ↑ |
| Group | Trajectory Intersection Freq. (TIF) | `trajectory_intersection_frequency` | 13 | ↓ |

`FID_g/FID_k` and `Div_g/Div_k` are obtained by pairing `frechet_distance` /
`diversity` with the **geometric** or **kinematic** feature extractor
(`geometric_features` / `kinematic_features`).

## Install

```bash
cd evaluation
pip install -r requirements.txt   # numpy + scipy; librosa optional (audio beats)
```

## Quick start

```python
import numpy as np
from mtd_eval import (
    beat_alignment_score, frechet_distance, diversity,
    physical_foot_contact, foot_skating_ratio,
    group_motion_realism, group_motion_correlation,
    trajectory_intersection_frequency, geometric_features,
)

# A motion clip is (T, J, 3): T frames, J joints, 3D positions in metres.
motion = np.load("generated.npy")        # e.g. SMPL-24 joints, 30 fps
music_beats = [0.5, 1.0, 1.5, ...]       # seconds (e.g. from librosa.beat_track)

bas = beat_alignment_score(motion, music_beats, fps=30)
pfc = physical_foot_contact(motion, left_foot=10, right_foot=11, fps=30)
fsr = foot_skating_ratio(motion, foot_joints=[10, 11], fps=30)

# Distributional metrics compare two *sets* of clips in one feature space:
real = np.vstack([geometric_features(c) for c in real_clips])
gen  = np.vstack([geometric_features(c) for c in gen_clips])
fid_g = frechet_distance(real, gen)
div_g = diversity(gen)
```

Group metrics take a **list of per-dancer clips**, all `(T, J, 3)`:

```python
group = [dancer0, dancer1, dancer2]      # one group clip
gmc = group_motion_correlation(group)
tif = trajectory_intersection_frequency(group)         # uses hip-width scaling
gmr = group_motion_realism(real_groups, gen_groups)    # lists of group clips
```

## Run the demo / tests

```bash
python examples/demo.py          # runs every metric on synthetic motion
python tests/test_metrics.py     # or: pytest tests/
```

## Conventions & reporting

* **Coordinates** are in metres; `up_axis` (1 = y-up, 2 = z-up) is explicit on
  every function that needs it. SMPL data is typically y-up.
* **Joint indices** (`left_foot`, `left_hip`, …) follow your skeleton; defaults
  assume the SMPL-24 layout (root 0, hips 1/2, feet 10/11). See
  `../Datasets/` for per-dataset joint tables.
* **Comparability** — FID and Diversity must use the *identical* feature
  extractor and preprocessing across methods (the paper recommends a fixed
  benchmark extractor; the hand-crafted stacks here are the documented
  fallback). PFC follows the EDGE definition; report any rescaling.
* For group metrics, evaluate on the **same clip segmentation** (window length +
  stride) used for BAS/FID and report it.

## Status

Implemented and unit-tested: BAS, FID, Diversity, PFC, FSR, ground penetration,
GMR, GMC, TIF. Planned: benchmark feature-extractor wrappers (AIST++/Bailando),
FVD and AV-Align for the video track, and skeleton-conversion utilities.
Contributions welcome.

[EDGE]: https://github.com/Stanford-TML/EDGE
