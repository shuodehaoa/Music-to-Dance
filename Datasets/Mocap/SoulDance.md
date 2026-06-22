# SoulDance

The only dance dataset offering facial motion capture alongside full-body and hand kinematics, with group choreography support.

## 📊 Overview

- **Released** 2025 · [Paper](https://arxiv.org/abs/2507.14915)
- **Scale** 12.5 hours · Multiple sequences · Professional dancers · Avg 158.5s
- **Representation** 55 body + 52 face joints · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Optical MoCap + Face capture + Data gloves · 30 fps
- **Genre** 15 genres (Urban, Latin, Contemporary, Traditional)
- **Split** Train/Test with group choreography support

## 📁 Data Format

```
souldance/
├── body_motion/          # Body + hand motion (.pkl)
├── face_motion/          # Facial expression parameters (.pkl)
├── audio/                # Music tracks (.wav)
├── group/                # Multi-dancer synchronized captures
└── metadata/             # Genre labels, dancer info
```

- **Body Motion** `(T, 55, 3)` — 55 body joints including hands
- **Face Motion** `(T, 52)` — 52 facial blend shape coefficients
- **Audio** `.wav` synchronized with motion

<details>
<summary><b>Joint Configuration</b></summary>

```
Body (55 joints):
- Core body: 23 joints (SMPL-compatible)
- Left hand: 16 joints
- Right hand: 16 joints

Face (52 parameters):
- Blend shape coefficients
- Compatible with FLAME/ARKit standards
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Facial expression** — only dataset with face motion capture | **Recent release** — limited adoption so far |
| **Group choreography** — supports multi-dancer research | **Complex format** — multiple modality streams |
| **Full articulation** — body + hands + face | **Smaller than in-the-wild** — 12.5h vs 100h+ |
| **Long sequences** — 158.5s avg for structural research | **High processing requirements** — multi-modal data |
| **MoCap precision** — professional capture system | **Limited availability** — check paper for access |

## 📚 Papers Using This Dataset

- **Music-Aligned Holistic 3D Dance Generation via Hierarchical Motion Modeling** (introduces the SoulDance dataset)  
  arXiv 2025 · [Paper](https://arxiv.org/abs/2507.14915)
