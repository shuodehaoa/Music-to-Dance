# PhantomDance

An animator-created dataset with motions stored as parametric spline curves, offering smooth interpolation for transformer-based generation.

## 📊 Overview

- **Released** 2022 · [Paper](https://arxiv.org/abs/2103.10206)
- **Scale** 9.6 hours · Multiple sequences · Animator-created
- **Representation** 24 joints · Position ✓ Rotation ✗ · SMPL ✗
- **Capture** Animator keyframe + spline interpolation · Variable fps
- **Genre** 13 genres (Mixed contemporary and traditional)
- **Split** Train/Test available

## 📁 Data Format

```
phantomdance/
├── motion/               # Parametric spline curves
├── audio/                # Music tracks
└── metadata/             # Genre and style labels
```

- **Motion** Parametric spline representation — smooth interpolation
- **Audio** `.wav` music tracks

<details>
<summary><b>24-Joint Skeleton</b></summary>

```
Standard 24-joint skeleton
with spline-based trajectory representation
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Smooth motion** — spline curves ensure temporal continuity | **Synthetic origin** — animator-created, not captured |
| **Good scale** — 9.6 hours of data | **Position only** — no rotation data |
| **Genre diversity** — 13 different styles | **Stylized motion** — may differ from real dynamics |
| **Clean data** — no reconstruction artifacts | **No SMPL** — limited body model compatibility |

## 📚 Papers Using This Dataset

- **DanceFormer: Music Conditioned 3D Dance Generation with Parametric Motion Transformer**  
  AAAI 2022 · [Paper](https://arxiv.org/abs/2103.10206)
