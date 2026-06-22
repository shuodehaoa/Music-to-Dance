# Music2Dance

The first dataset to include detailed hand joint articulation, enabling expressive upper-body dance research.

## 📊 Overview

- **Released** 2022 · [Paper](https://arxiv.org/abs/2002.03761)
- **Scale** 0.96 hours · ~58 minutes · Professional dancers
- **Representation** 55 joints (body + hands) · Position ✓ Rotation ✗ · SMPL ✗
- **Capture** Motion Capture · 30 fps
- **Genre** 2 genres (Modern, Chinese classical)
- **Split** Not standardized

## 📁 Data Format

```
music2dance/
├── motion/               # Joint positions with hands
└── audio/                # Music tracks
```

- **Motion** `(T, 55, 3)` — 55 joints including detailed hand articulation
- **Audio** `.wav` music tracks

<details>
<summary><b>55-Joint Skeleton</b></summary>

```
Body (0-24): Standard body skeleton
Left Hand (25-39): 15 hand joints
Right Hand (40-54): 15 hand joints
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Hand articulation pioneer** — first dataset with detailed hands | **Very small scale** — under 1 hour |
| **High joint count** — 55 joints total | **Limited genres** — only 2 styles |
| **Expressive motion** — captures nuanced hand movements | **Position only** — no rotation data |
| **Professional dancers** — high quality performances | **No standard splits** — reproducibility challenges |

## 📚 Papers Using This Dataset

- **Music2Dance: DanceNet for Music-Driven Dance Generation**  
  ACM TOMM 2022 · [Paper](https://arxiv.org/abs/2002.03761)