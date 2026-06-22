# AIST++

The de facto standard benchmark for music-to-dance generation, featuring multi-view video and 3D motion across 10 urban dance genres.

## 📊 Overview

- **Released** 2021 · [Paper](https://arxiv.org/abs/2101.08779) · [Project](https://google.github.io/aistplusplus_dataset/)
- **Scale** 5.2 hours · 1,408 sequences · 30 dancers · Avg 13.3s
- **Representation** 17 joints (COCO) / 24 joints (SMPL) · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Multi-view reconstruction (9 cameras) · 60 fps
- **Genre** 10 genres (Break, Pop, Lock, Middle Hip-hop, LA Hip-hop, House, Waack, Krump, Street Jazz, Ballet Jazz)
- **Split** Train 952 · Val 60 · Test 60

## 📁 Data Format

```
aist_plusplus/
├── motions/              # SMPL parameters (.pkl)
├── keypoints2d/          # Per-camera 2D keypoints (.pkl)
├── keypoints3d/          # 3D keypoints (.pkl)
├── cameras/              # Camera calibration
├── splits/               # crossmodal_{train,val,test}.txt
└── audio/                # From original AIST (.wav)
```

- **Motion (SMPL)** `smpl_poses (T, 72)` + `smpl_trans (T, 3)` — axis-angle, meters, Y-up
- **Motion (Keypoints)** `(T, 17, 3)` COCO or `(T, 24, 3)` SMPL joints
- **Audio** `.wav` @ 48000 Hz (original) / 16000 Hz (resampled)
- **Filename** `g[GENRE]_s[SITUATION]_d[DANCER]_m[MUSIC]_ch[CHOREO]`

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
| **Standard benchmark** — most papers report AIST++ results | **Short sequences** — 13.3s avg limits long-form research |
| **Multi-view video** — paired RGB for cross-modal research | **Urban-only** — no classical, folk, or traditional styles |
| **Clean splits** — non-overlapping choreography in test set | **No hand joints** — missing expressive hand articulation |
| **SMPL support** — compatible with body model pipelines | **Reconstruction noise** — occasional foot sliding artifacts |

## 📚 Papers Using This Dataset

- **AI Choreographer: Music Conditioned 3D Dance Generation with AIST++**  
  ICCV 2021 · [Paper](https://arxiv.org/abs/2101.08779) · [Code](https://github.com/google-research/mint)

- **Bailando: 3D Dance Generation by Actor-Critic GPT with Choreographic Memory**  
  CVPR 2022 · [Paper](https://arxiv.org/abs/2203.13055) · [Code](https://github.com/lisiyao21/Bailando)

- **EDGE: Editable Dance Generation From Music**  
  CVPR 2023 · [Paper](https://arxiv.org/abs/2211.10658) · [Code](https://github.com/Stanford-TML/EDGE)

- **LODGE: A Coarse to Fine Diffusion Network for Long Dance Generation**  
  CVPR 2024 · [Paper](https://arxiv.org/abs/2403.10518) · [Code](https://github.com/li-ronghui/LODGE)

- **Transflower: Probabilistic Autoregressive Dance Generation with Multimodal Attention**  
  ACM TOG 2021 · [Paper](https://arxiv.org/abs/2106.13871) · [Code](https://github.com/guillefix/transflower-lightning)
