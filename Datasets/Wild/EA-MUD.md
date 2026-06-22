# EA-MUD

An early in-the-wild dataset for music-driven dance with emotion-aware annotations and adversarial learning focus.

## 📊 Overview

- **Released** 2021 · [Paper](https://ieeexplore.ieee.org/document/9145695)
- **Scale** 0.35 hours · ~21 minutes · Multiple dancers
- **Representation** 24 joints · Position ✓ Rotation ✓ · SMPL ✗
- **Capture** Video reconstruction · 25 fps
- **Genre** 4 genres (Pop, Jazz, Hip-hop, House)
- **Split** Not standardized

## 📁 Data Format

```
ea_mud/
├── motion/               # Reconstructed 3D motion
├── audio/                # Music tracks
└── emotion/              # Emotion annotations
```

- **Motion** `(T, 24, 3)` — 24 joints × 3D positions
- **Audio** `.wav` with emotion labels

<details>
<summary><b>24-Joint Skeleton</b></summary>

```
Standard 24-joint body skeleton
following common pose estimation format
(no hand articulation)
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Emotion-aware** — includes emotional context annotations | **Very small scale** — only 21 minutes |
| **Adversarial focus** — designed for GAN-based training | **Reconstruction noise** — in-the-wild artifacts |
| **Multiple genres** — 4 urban dance styles | **No hand joints** — body only |
| **Early benchmark** — pioneered DeepDance method | **Limited availability** — access may vary |

## 📚 Papers Using This Dataset

- **DeepDance: Music-to-Dance Motion Choreography with Adversarial Learning**  
  IEEE TMM 2021 · [Paper](https://ieeexplore.ieee.org/document/9145695)
