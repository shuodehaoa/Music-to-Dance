# Dance with Melody

An early multi-genre dataset emphasizing melody-motion alignment for ballroom dance synthesis.

## 📊 Overview

- **Released** 2018 · [Paper](https://dl.acm.org/doi/abs/10.1145/3240508.3240526)
- **Scale** 1.6 hours · ~96 minutes · Multiple dancers
- **Representation** 21 joints · Position ✓ Rotation ✗ · SMPL ✗
- **Capture** Motion Capture · 30 fps
- **Genre** 4 genres (Cha-cha, Rumba, Tango, Waltz)
- **Split** Not standardized

## 📁 Data Format

```
dance_with_melody/
├── motion/               # Joint positions (.bvh)
└── audio/                # Ballroom music (.wav)
```

- **Motion** `(T, 21, 3)` — 21 joints × 3D positions
- **Audio** `.wav` ballroom dance music

<details>
<summary><b>21-Joint Skeleton</b></summary>

```
Standard skeleton with 21 body joints
(spine, limbs, head - no fingers)
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Partner dance focus** — ballroom styles (Cha-cha, Waltz, etc.) | **Small scale** — only 1.6 hours |
| **Melody alignment** — designed for melodic correspondence | **Low joint count** — 21 joints, no hands |
| **Multiple genres** — 4 distinct ballroom styles | **Position only** — no rotation data |
| **Clean MoCap** — professional capture quality | **Limited availability** — dataset access varies |

## 📚 Papers Using This Dataset

- **Dance with Melody: An LSTM-Autoencoder Approach to Music-Oriented Dance Synthesis**  
  ACM MM 2018 · [Paper](https://dl.acm.org/doi/abs/10.1145/3240508.3240526)