# FineDance

The most style-diverse MoCap dataset with 22 genres, detailed hand articulation, and long sequences for fine-grained choreography research.

## 📊 Overview

- **Released** 2023 · [Paper](https://arxiv.org/abs/2212.03741) · [Project](https://github.com/li-ronghui/FineDance)
- **Scale** 14.6 hours · 345 sequences · 27 dancers · Avg 152.3s
- **Representation** 52 joints (body 22 + hands 30) · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Optical MoCap (Vicon) · 30 fps
- **Genre** 22 genres (Hip-hop, Urban, Latin, Classical, Contemporary)
- **Split** Train ~285 · Test ~60

## 📁 Data Format

```
FineDance/
├── motion/
│   ├── train/        # .npy files
│   └── test/
├── music/
│   ├── train/        # .wav files
│   └── test/
├── label/            # Genre labels (.json)
└── smpl/             # SMPL parameters (optional)
```

- **Motion** `(T, 156)` or `(T, 52, 3)` — 52 joints × 3D positions, meters, Y-up
- **Audio** `.wav` @ 22050 Hz, mono

<details>
<summary><b>52-Joint Skeleton Index</b></summary>

```
Body (0-21):
 0: Pelvis         8: Right_Ankle   16: Left_Elbow
 1: Left_Hip       9: Spine3        17: Right_Elbow
 2: Right_Hip     10: Left_Foot     18: Left_Wrist
 3: Spine1        11: Right_Foot    19: Right_Wrist
 4: Left_Knee     12: Neck          20: Left_Hand
 5: Right_Knee    13: Head          21: Right_Hand
 6: Spine2        14: Left_Shoulder
 7: Left_Ankle    15: Right_Shoulder

Left Hand (22-36):
22-24: Thumb       28-30: Middle    34-36: Pinky
25-27: Index       31-33: Ring

Right Hand (37-51):
37-39: Thumb       43-45: Middle    49-51: Pinky
40-42: Index       46-48: Ring
```

</details>

## ⚖️ Strengths & Limitations
| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **22 genres** — most diverse style coverage | **Single dancer only** — no group choreography |
| **Hand articulation** — 30 hand joints for expressive motion | **No facial data** — despite detailed body capture |
| **Long sequences** — 152s avg enables long-form research | **Studio environment** — may cause domain overfitting |
| **MoCap precision** — sub-millimeter accuracy | **Smaller scale** — 14.6h vs 100h+ in-the-wild datasets |
| **Cultural diversity** — first dataset to include Chinese classical/folk | **Hand quality variance** — tracking errors in fast motion |

## 📚 Papers Using This Dataset

- **FineDance: A Fine-grained Choreography Dataset for 3D Full Body Dance Generation**  
  ICCV 2023 · [Paper](https://arxiv.org/abs/2212.03741) · [Code](https://github.com/li-ronghui/FineDance)

- **LODGE: A Coarse to Fine Diffusion Network for Long Dance Generation**  
  CVPR 2024 · [Paper](https://arxiv.org/abs/2403.10518) · [Code](https://github.com/li-ronghui/LODGE)

- **GCDance: Genre-Controlled 3D Full Body Dance Generation**  
  ICML 2025 · [Paper](https://arxiv.org/abs/2502.18309)