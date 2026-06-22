# PopDanceSet

A dataset targeting popular social dance styles from online platforms, featuring the highest genre diversity with 19 categories.

## 📊 Overview

- **Released** 2024 · [Paper](https://arxiv.org/abs/2405.03178) · [Project](https://github.com/Luke-Luo1/POPDG)
- **Scale** 3.56 hours · Multiple sequences · Various dancers
- **Representation** 17/24 joints · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Video reconstruction · 30 fps
- **Genre** 19 genres (TikTok, K-pop, Urban, Viral dances)
- **Split** Train/Test available

## 📁 Data Format

```
popdanceset/
├── motion/               # SMPL parameters (.pkl)
├── keypoints2d/          # 2D keypoints from video
├── audio/                # Music tracks (.wav)
└── metadata/             # Genre labels, source info
```

- **Motion** SMPL format or `(T, 17/24, 3)` keypoints
- **Audio** `.wav` popular music tracks

<details>
<summary><b>Joint Configuration</b></summary>

```
COCO-17 format or SMPL-24 joints
depending on preprocessing pipeline
(no hand articulation)
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **19 genres** — highest genre count among wild datasets | **Small scale** — only 3.56 hours |
| **Social dance focus** — captures viral/trending styles | **Reconstruction noise** — in-the-wild artifacts |
| **SMPL support** — body model compatible | **No hand joints** — body skeleton only |
| **Contemporary content** — TikTok and K-pop era | **Short sequences** — limited per-genre data |

## 📚 Papers Using This Dataset

- **POPDG: Popular 3D Dance Generation with PopDanceSet**  
  arXiv 2024 · [Paper](https://arxiv.org/abs/2405.03178) · [Code](https://github.com/Luke-Luo1/POPDG)
