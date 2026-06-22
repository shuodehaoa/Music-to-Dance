# MMD

A community-driven dataset emphasizing Asian dance forms with hand articulation, derived from MikuMikuDance content.

## 📊 Overview

- **Released** 2021 · [Paper](https://dl.acm.org/doi/10.1145/3450626.3459932)
- **Scale** 9.9 hours · Multiple sequences · Community-created
- **Representation** 52 joints (body + hands) · Position ✓ Rotation ✓ · SMPL ✗
- **Capture** Animation/Community content · 30 fps
- **Genre** 4 genres (J-pop, Traditional Asian, Vocaloid, Idol)
- **Split** Train/Test available

## 📁 Data Format

```
mmd/
├── motion/               # VMD format motion files
├── audio/                # Music tracks
└── metadata/             # Song and dance info
```

- **Motion** `(T, 52, 3)` — 52 joints including detailed hands
- **Audio** `.wav` primarily J-pop and Vocaloid music

<details>
<summary><b>52-Joint Skeleton</b></summary>

```
Body (0-21): Standard body joints
Left Hand (22-36): 15 finger joints
Right Hand (37-51): 15 finger joints
(MikuMikuDance skeleton format)
```

</details>

## ⚖️ Strengths & Limitations

| ✅ Strengths | ❌ Limitations |
|:-------------|:---------------|
| **Hand articulation** — detailed finger movements | **No SMPL** — uses custom skeleton format |
| **Asian dance focus** — unique cultural coverage | **Animation origin** — not motion captured |
| **Good scale** — nearly 10 hours of data | **Limited genres** — focused on J-pop/Vocaloid |
| **Community diversity** — varied choreography styles | **Quality variance** — community-created varies |

## 📚 Papers Using This Dataset

- **ChoreoMaster: Choreography-Oriented Music-Driven Dance Synthesis**  
  ACM TOG 2021 · [Paper](https://dl.acm.org/doi/10.1145/3450626.3459932) · [Project](https://netease-gameai.github.io/ChoreoMaster/)
