# Music-to-Dance Generation: A Survey — Curated Resources

[![Paper](https://img.shields.io/badge/Paper-CVM-blue.svg)](https://jcvm.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Datasets](https://img.shields.io/badge/Datasets-12-orange.svg)](Datasets/)

Curated resources accompanying our survey **"Music-to-dance generation: A
survey"** (*Computational Visual Media*). This repository is the home of the
"curated resources" referenced in the paper's abstract, and collects three
things that the survey contributes:

1. **📊 Dataset analysis** — structured pages for **12 representative datasets**
   (modality coverage, joint layout, cultural/style diversity, annotation
   fidelity, strengths/limitations, and the papers that use them).
2. **🧮 Unified evaluation toolkit** — open-source, unit-tested reference
   implementations of every metric in the survey, including the **group-dance
   metrics (GMR, GMC, TIF)** that prior work described only textually.
3. **🗂️ Method/paper index** — a taxonomy-organized reading list (retrieval /
   generative / hybrid, plus text-mediated alignment and the video track):
   [`Methods/`](Methods/).

## Repository layout

```
.
├── Datasets/            # 12 dataset pages (5 MoCap + 7 in-the-wild) + comparison index
│   ├── README.md        # quick-comparison tables + selection guide
│   ├── Mocap/           # GrooveNet, DanceWithMelody, Music2Dance, FineDance, SoulDance
│   └── Wild/            # EA-MUD, AIST++, PhantomDance, MMD, AIOZ-GDANCE, PopDanceSet, OpenDance
├── evaluation/          # mtd_eval — unified metric toolkit (Sec. 5 of the paper)
│   ├── mtd_eval/        #   BAS, FID, Diversity, PFC, FSR, GMR, GMC, TIF
│   ├── examples/demo.py #   run every metric on synthetic motion (no download)
│   ├── tests/           #   unit tests
│   └── README.md
├── Methods/             # taxonomy-organized paper index (retrieval/generative/hybrid)
│   └── README.md
└── README.md
```

## The 12 datasets at a glance

| Type | Datasets |
|------|----------|
| **Motion capture** | [GrooveNet](Datasets/Mocap/GrooveNet.md) · [Dance w/ Melody](Datasets/Mocap/DanceWithMelody.md) · [Music2Dance](Datasets/Mocap/Music2Dance.md) · [FineDance](Datasets/Mocap/FineDance.md) · [SoulDance](Datasets/Mocap/SoulDance.md) |
| **In-the-wild** | [EA-MUD](Datasets/Wild/EA-MUD.md) · [AIST++](Datasets/Wild/AIST++.md) · [PhantomDance](Datasets/Wild/PhantomDance.md) · [MMD](Datasets/Wild/MMD.md) · [AIOZ-GDANCE](Datasets/Wild/AIOZ-GDANCE.md) · [PopDanceSet](Datasets/Wild/PopDanceSet.md) · [OpenDance](Datasets/Wild/OpenDance.md) |

See [`Datasets/README.md`](Datasets/README.md) for the full comparison tables
(hours, genres, joints, hand/face/group support, SMPL/rotation availability) and
a research-focus selection guide.

## Evaluation toolkit

```bash
cd evaluation
pip install -r requirements.txt
python examples/demo.py        # BAS, FID, Diversity, PFC, FSR, GMR, GMC, TIF
```

Every metric maps to an equation in **Section 5** of the paper; see
[`evaluation/README.md`](evaluation/README.md) for the metric ↔ equation table
and usage. The group-dance metrics (GMR/GMC/TIF) provide the canonical,
runnable implementation of the formulas introduced in the survey.

## Citation

If you use these resources, please cite the survey:

```bibtex
@article{wu2025music2dance,
  title   = {Music-to-Dance Generation: A Survey},
  author  = {YuFei Gao, Qian Wu, and JinJia Zhou},
  journal = {Computational Visual Media},
  year    = {2025}
}
```

Please also cite the individual datasets you use — each dataset page lists the
original citation and project link.

## Contributing

Issues and pull requests are welcome: new dataset pages, benchmark
feature-extractor wrappers for FID, video-track metrics (FVD, AV-Align), and the
taxonomy-organized method index. Please keep dataset pages consistent with the
existing template.

## License

Documentation and code in this repository are released under the
[MIT License](LICENSE). Individual datasets retain their own licenses — check
each dataset's official page before use.
