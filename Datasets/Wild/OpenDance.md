# OpenDance

The largest music-to-dance dataset with over 100 hours mined from internet videos, featuring multimodal text annotations for controllable generation.

## 📊 Overview

- **Released** 2025 · [Paper](https://arxiv.org/abs/2506.07565)
- **Scale** 101.68 hours · Large-scale sequences · Internet dancers
- **Representation** 24 joints · Position ✓ Rotation ✓ · SMPL ✓
- **Capture** Semi-automatic video reconstruction (YouTube, TikTok) · 30 fps
- **Genre** 14 genres (Urban, Pop, Traditional, Contemporary)
- **Split** Train/Val/Test with text annotations

## 📁 Data Format

```
opendance/
├── motion/               # 3D motion (.npy)
├── keypoints2d/          # 2D keypoints from video
├── audio/                # Music tracks (.wav)
├── text/                 # Fine-grained text descriptions
├── video_links/          # Source video URLs
└── splits/               # train.txt, val.txt, test.txt
```

- **Motion** `(T, 24, 3)` — SMPL-compatible 24-joint format
- **Text** Fine-grained choreographic descriptions (style, emotion, movement)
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
| **Unprecedented scale** — 101.68 hours, 10× larger than others | **Reconstruction quality** — variable due to in-the-wild sources |
| **Text annotations** — enables text-conditioned generation | **No hand joints** — body skeleton only |
| **Real-world diversity** — authentic performance variety | **Approximate alignment** — not frame-precise like MoCap |
| **Multi-modal** — motion + audio + text + 2D keypoints | **Single dancer** — no group choreography |

## 📚 Papers Using This Dataset

- **OpenDance: Multimodal Controllable 3D Dance Generation Using Large-Scale Internet Data**  
  arXiv 2025 · [Paper](https://arxiv.org/abs/2506.07565)
