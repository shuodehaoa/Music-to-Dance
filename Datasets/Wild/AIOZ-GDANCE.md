# AIOZ-GDANCE

The first large-scale dataset dedicated to group choreography, enabling research on formation, coordination, and multi-dancer generation.

## 📊 Overview

- **Released** 2023 · [Paper](https://arxiv.org/abs/2303.12337) · [Project](https://aioz-ai.github.io/AIOZ-GDANCE/)
- **Scale** 16.7 hours · 7,672 sequences · 2–10 dancers per sequence
- **Representation** 24 joints · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Multi-view video reconstruction · 30 fps
- **Genre** 7 genres (K-pop, Bollywood, Jazz, Hip-hop, Latin, Contemporary, Folk)
- **Split** Train 6,932 · Test 740

## 📁 Data Format

```
aioz_gdance/
├── motion/               # Per-dancer motion (.pkl)
├── group/                # Synchronized multi-dancer data
├── audio/                # Music tracks (.wav)
├── formation/            # Spatial layout annotations
└── splits/               # train.txt, test.txt
```

- **Motion** `(N, T, 24, 3)` — N dancers × T frames × 24 joints
- **Formation** Spatial positions and orientations per dancer
- **Audio** `.wav` @ 22050 Hz

<details>
<summary><b>SMPL-24 Joint Index</b></summary>

```
 0: Pelvis         8: Right_Ankle   16: Left_Shoulder
 1: Left_Hip       9: Spine3        17: Right_Shoulder
 2: Right_Hip     10: Left_Foot     18: Left_Elbow
 3: Spine1        11: Right_Foot    19: Right_Elbow
 4: Left_Knee     12: Left_Collar   20: Left_Wrist
 5: Right_Knee    13: Right_Collar  21: Right_Wrist
 6: Spine2        14: Neck          22: Left_Hand
 7: Left_Ankle    15: Head          23: Right_Hand
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Group choreography** — only large-scale multi-dancer dataset | **No hand joints** — body skeleton only |
| **Formation data** — spatial layout annotations included | **Reconstruction noise** — in-the-wild artifacts |
| **Large scale** — 16.7 hours, largest group dataset | **Variable quality** — depends on video source |
| **Cultural diversity** — Bollywood, K-pop, Latin, Folk | **Occlusion challenges** — multi-person complexity |

## 📚 Papers Using This Dataset

- **Music-Driven Group Choreography**  
  CVPR 2023 · [Paper](https://arxiv.org/abs/2303.12337) · [Code](https://github.com/aioz-ai/AIOZ-GDANCE)

- **Controllable Group Choreography using Contrastive Diffusion**  
  ACM TOG 2023 · [Paper](https://arxiv.org/abs/2310.18986)

- **CoheDancers: Enhancing Interactive Group Dance Generation**  
  arXiv 2024 · [Paper](https://arxiv.org/abs/2412.19123)
