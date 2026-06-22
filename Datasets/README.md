# Music-to-Dance Datasets

A comprehensive collection of datasets for music-to-dance generation research.

## 📊 Quick Comparison

### Motion Capture Datasets

| Dataset | Hours | Genres | Joints | Hand | Face | Group | SMPL | Rot |
|---------|-------|--------|--------|------|------|-------|------|-----|
| [GrooveNet](Mocap/GrooveNet.md) | 0.38 | 1 | 30 | ✗ | ✗ | ✗ | ✗ | ✗ |
| [Dance w/ Melody](Mocap/DanceWithMelody.md) | 1.60 | 4 | 21 | ✗ | ✗ | ✗ | ✗ | ✗ |
| [Music2Dance](Mocap/Music2Dance.md) | 0.96 | 2 | 55 | ✓ | ✗ | ✗ | - | ✗ |
| [FineDance](Mocap/FineDance.md) | 14.60 | 22 | 52 | ✓ | ✗ | ✗ | ✓ | ✓ |
| [SoulDance](Mocap/SoulDance.md) | 12.50 | 15 | 55+52 | ✓ | ✓ | ✓ | ✓ | ✓ |

### In-the-Wild Datasets

| Dataset | Hours | Genres | Joints | Hand | Face | Group | SMPL | Rot |
|---------|-------|--------|--------|------|------|-------|------|-----|
| [EA-MUD](Wild/EA-MUD.md) | 0.35 | 4 | 24 | ✗ | ✗ | ✗ | - | ✓ |
| [AIST++](Wild/AIST++.md) | 5.20 | 10 | 17/24 | ✗ | ✗ | ✗ | ✓ | ✓ |
| [PhantomDance](Wild/PhantomDance.md) | 9.60 | 13 | 24 | ✗ | ✗ | ✗ | ✗ | ✗ |
| [MMD](Wild/MMD.md) | 9.90 | 4 | 52 | ✓ | ✗ | ✗ | ✗ | ✓ |
| [AIOZ-GDANCE](Wild/AIOZ-GDANCE.md) | 16.70 | 7 | 24 | ✗ | ✗ | ✓ | ✓ | ✓ |
| [PopDanceSet](Wild/PopDanceSet.md) | 3.56 | 19 | 17/24 | ✗ | ✗ | ✗ | ✓ | ✓ |
| [OpenDance](Wild/OpenDance.md) | 101.68 | 14 | 24 | ✗ | ✗ | ✗ | ✓ | ✓ |

## 🎯 Dataset Selection Guide

### By Research Focus

| Research Goal | Recommended Dataset | Reason |
|---------------|---------------------|--------|
| **Standard Benchmark** | AIST++ | Most widely used, fair comparison |
| **Long-form Generation** | FineDance, SoulDance | Long sequences (150+ seconds) |
| **Hand Articulation** | FineDance, Music2Dance, MMD | Detailed hand joints |
| **Facial Expression** | SoulDance | Only dataset with face capture |
| **Group Choreography** | AIOZ-GDANCE, SoulDance | Multi-dancer support |
| **Style Diversity** | FineDance (22), PopDanceSet (19) | Most genres |
| **Large-scale Training** | OpenDance (101h) | Maximum data volume |
| **High-quality MoCap** | FineDance, SoulDance | Sub-millimeter accuracy |
| **Traditional/Folk Dance** | FineDance, MMD | Include non-Western styles |

### By Application Scenario

```
├── Academic Benchmarking
│   └── AIST++ (standard splits, most papers report results)
│
├── Production Quality
│   └── FineDance / SoulDance (MoCap precision)
│
├── Data-hungry Models (Diffusion, Large Transformers)
│   └── OpenDance + FineDance (combine for scale + quality)
│
├── VR/Avatar with Expressions
│   └── SoulDance (face + body + group)
│
└── Group/Formation Dance
    └── AIOZ-GDANCE (dedicated group choreography)
```

## ⚖️ Trade-offs Summary

### Acquisition Method
| Method | Pros | Cons |
|--------|------|------|
| **MoCap** | Sub-mm accuracy, clean data | Limited scale (≤15h), costly |
| **In-the-wild** | Large scale (up to 100h+), diverse | Reconstruction artifacts, noise |

### Key Gaps in Current Datasets
1. **Cultural Bias**: Heavy toward Western/urban dance styles
2. **Hand/Face**: Only 38h of 180h total include hands; only SoulDance has face
3. **Group Dance**: Only ~29h support multi-person choreography
4. **Long-form**: Most sequences <30s; only FineDance/SoulDance have 150s+ averages

## 🔧 Tooling

### Evaluation toolkit
Reference implementations of all survey metrics (BAS, FID, Diversity, PFC, FSR,
and the group-dance metrics GMR/GMC/TIF) live in [`../evaluation/`](../evaluation/).
Per-dataset joint layouts (needed to map motions to a common representation
before FID) are documented on each dataset page.

### Skeleton format conversion *(planned)*
A small utility to map between skeleton conventions
(SMPL-24 ↔ COCO-17 ↔ FineDance-52 ↔ Human3.6M-17) is on the roadmap; it is not
yet included. Contributions welcome — see the issues tracker.


## 📚 Citation

If you use this collection, please cite our survey:

```bibtex
@article{wu2025music2dance,
  title={Music-to-Dance Generation: A Survey},
  author={YuFei Gao, Qian Wu, and JinJia Zhou},
  journal={Computational Visual Media},
  year={2025}
}
```

And cite the individual datasets you use (see each dataset page for specific citations).


## 📄 License

This documentation is released under MIT License. Individual datasets have their own licenses - please check each dataset's official page.
