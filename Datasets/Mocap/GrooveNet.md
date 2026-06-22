# GrooveNet

The pioneering dataset that first demonstrated the feasibility of real-time neural music-to-dance generation.

## 📊 Overview

- **Released** 2017 · [Paper](https://omid.al/docs/groovenet-ml4c-2017.pdf)
- **Scale** 0.38 hours · ~23 minutes · 1 dancer
- **Representation** 30 joints · Position ✓ Rotation ✗ · SMPL ✗
- **Capture** Motion Capture · 120 fps
- **Genre** 1 genre (Electronic/Dance)
- **Split** Not standardized

## 📁 Data Format

```
groovenet/
├── motion/               # Joint positions
└── audio/                # Electronic music tracks
```

- **Motion** `(T, 30, 3)` — 30 joints × 3D positions
- **Audio** Electronic dance music tracks

<details>
<summary><b>30-Joint Skeleton</b></summary>

```
Standard MoCap skeleton with 30 joints
including spine chain, limbs, and head
(Exact indices vary by preprocessing)
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Historical significance** — first neural music-to-dance dataset | **Very small scale** — only 23 minutes total |
| **High frame rate** — 120 fps MoCap quality | **Single genre** — electronic music only |
| **Real-time focus** — designed for streaming generation | **Single dancer** — no style diversity |
| **Clean MoCap data** — no reconstruction artifacts | **Position only** — no rotation data |

## 📚 Papers Using This Dataset

- **GrooveNet: Real-Time Music-Driven Dance Movement Generation using Artificial Neural Networks**  
  KDD Workshop 2017 · [Paper](https://omid.al/docs/groovenet-ml4c-2017.pdf)

- **Transflower: Probabilistic Autoregressive Dance Generation with Multimodal Attention**  
  ACM TOG 2021 · [Paper](https://arxiv.org/abs/2106.13871) · [Code](https://github.com/guillefix/transflower-lightning)
  <br>(standardizes GrooveNet + AIST++ to a common skeleton for training)
