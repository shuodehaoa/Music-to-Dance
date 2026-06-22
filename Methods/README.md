# Methods — A Taxonomy-Organized Reading List

A curated index of music-to-dance methods, organized by the **three-paradigm
taxonomy** from our survey (retrieval-based · generative · hybrid), plus the
cross-cutting **text-mediated** paradigm and the **end-to-end video synthesis**
track. Each entry: **Method/System** *(Year, Venue)* — one-line summary, with
links where available.

> Links: `[arXiv]`/`[DOI]` point to the published record; `[Code]` is listed
> only where an official implementation is known. Contributions that add
> missing code/project links are very welcome.

Legend of paradigms (see the survey's Fig. 1 and Section 4):
`🔎 retrieval` · `🧠 generative` · `🔀 hybrid` · `📝 text-mediated` · `🎬 video`

---

## 1. 🔎 Retrieval-Based Methods

### 1.1 Grammar- & Probabilistic-Based Sequencing
- **Learn2Dance** *(2012, IEEE TMM)* — HMM-style music-measure→figure emissions + figure-transition grammar, decoded by modified Viterbi. [DOI](https://doi.org/10.1109/TMM.2011.2181492)
- **GP Choreography (Fukayama & Goto)** *(2014, ACM ACE)* — bar-level Gaussian-process regression from beat-phase trajectories to poses; no symbolic figure lexicon.
- **Graphical Models for Human Motion** *(2008, Computational Imaging & Vision)* — Dynamic Bayesian Network motion modeling.
- **Sticky HDP-HMM Motion Segmentation** *(2011, Advanced Robotics)* — unsupervised motion-primitive discovery for imitation.

### 1.2 Similarity-Driven Fragment Retrieval
- **Dancing-to-Music (Shiratori et al.)** *(2006, CASA)* — foundational "match-then-stitch": rhythm + intensity audio matching with transition costs.
- **Music-Driven (Fan et al.)** *(2012)* — adds dynamic-programming sequence-level optimization of match quality + visual smoothness.
- **Music-Similarity Interactive (Lee et al.)** *(2013)* — retrieval as a suggestion engine with human-in-the-loop authoring.

### 1.3 Graph-Based Global Retrieval
- **ChoreoGraph** *(2022, ACM MM)* — dynamic motion graph in a shared style–tempo space; edges instantiated on demand after tempo warping for minute-long output.
- **Style-Based Motion Analysis** *(2017, The Visual Computer)* — style-aware motion-graph connectivity (Laban-inspired) for coherent transitions.
- **ChoreoMaster** *(2021, ACM TOG / SIGGRAPH)* — production-oriented choreography graph with learned choreomusical embeddings + global selection. [DOI](https://doi.org/10.1145/3450626.3459932)
- Foundations: **Motion Graphs** *(2002, SIGGRAPH)* · **Interactive Motion Generation from Examples** *(2002, SIGGRAPH)*.

---

## 2. 🧠 Generative Approaches

### 2.1 Recurrent & Early Autoregressive Models
- **GrooveNet** *(2017, KDD ML4Creativity Workshop)* — first real-time neural music-driven dance generation.
- **Listen to Dance** *(2018, arXiv)* — autoregressive encoder–decoder audio→pose. [arXiv](https://arxiv.org/abs/1811.00818)
- **Chor-RNN** *(2016, ICCC)* — generative choreography with deep recurrent networks.
- **Dance Revolution** *(2021, ICLR)* — LSTM decoder + self-attention music encoder + curriculum learning for long sequences. [Code](https://github.com/liruilong940607/DanceRevolution)
- **Generative Autoregressive Nets (Ahn et al.)** *(2020, IEEE RA-L)* — continuous-space AR generation for 3D dance.
- **AniDance** *(2018, ACM MM)* · **Temporally-Guided M2BM (Kao & Su)** *(2020, ACM MM)* · **Music2Dance / DanceNet** *(2022, ACM TOMM)* — AR/LSTM variants.
- **Weakly-Supervised Dance-Step RNN (Yalta et al.)** *(2018, arXiv)* — early beat-aligned RNN with user-study evaluation. [arXiv](https://arxiv.org/abs/1807.01126)

### 2.2 GAN-Augmented Models *(adversarial objective spans RNN/Transformer backbones)*
- **DeepDance** *(2021, IEEE TMM)* — adversarial training with spatial + temporal discriminators.
- **GCN-GAN / Learning to Dance (Ferreira et al.)** *(2021, Computers & Graphics)* — graph-conv generator + adversarial realism. [DOI](https://doi.org/10.1016/j.cag.2020.09.009) · [Code](https://github.com/verlab/Learning2Dance_CAG_2020)
- **Dancing to Music** *(2019, NeurIPS)* — decomposition-to-composition GAN; beat-phase embeddings.
- **A Brand New Dance Partner / MNET++** *(2022 CVPR / 2023 TPAMI)* — music-conditioned pluralistic multi-genre dancing.
- **HarmoGAN** *(2025, arXiv)* — harmony-aware synthesis with perceptual constraints. [arXiv](https://arxiv.org/abs/2506.07076)

### 2.3 Transformer-Based Architectures

**Autoregressive (GPT-style):**
- **Bailando** *(2022, CVPR)* — VQ-VAE upper/lower-body codebooks + causal GPT + actor–critic RL on beat-alignment rewards. [Code](https://github.com/lisiyao21/Bailando)
- **GTN-Bailando** *(2023, ICASSP)* — pre-trained genre-token network for genre-consistent long-term generation.
- **Expressive Bailando (Huang et al.)** *(2024, ICASSP)* — integrates frequency-domain + music-style information into the VQ-AR framework.

**Cross-modal / full-attention:**
- **AI Choreographer (FACT)** *(2021, ICCV)* — Full-Attention Cross-modal Transformer; introduced **AIST++**. [Code](https://github.com/google-research/mint)
- **DanceFormer / DanceNet3D** *(2022, AAAI)* — parametric motion Transformer disentangling body structure from dynamics.
- **TM2D** 📝 *(2023, ICCV)* — bimodality (music + text) driven 3D dance via shared VQ latent. [Code](https://github.com/Garfield-kh/TM2D)
- **Rhythm is a Dancer** *(2023, IEEE TVCG)* — explicit motif/phrase-level global structure modeling.
- **Transflower** *(2021, arXiv)* — probabilistic autoregressive generation with multimodal normalizing-flow attention. [arXiv](https://arxiv.org/abs/2106.13871) · [Code](https://github.com/guillefix/transflower-lightning)
- **Diverse Dance Transformer** *(2020, arXiv)* [arXiv](https://arxiv.org/abs/2008.08171) · **Genre-Conditioned Long-Term** *(2022, ICASSP)* [Code](https://github.com/GuHuangAI/GCDG) · **Everything2Motion** *(2024, AAAI)*.

**Masked generative:**
- **DanceMosaic** 📝 *(2025, arXiv)* — progressive masked training; iterative unmasking; music/text/pose editing. [arXiv](https://arxiv.org/abs/2504.04634)
- **DuetGen** *(2025, arXiv)* — hierarchical masked modeling for two-person dance. [arXiv](https://arxiv.org/abs/2506.18680)
- **🆕 TokenDance** *(2026, CVPR Workshops)* — token-to-token generation with bidirectional Mamba (state-space) backbone.

### 2.4 Diffusion Models

**Theme 1 — Entry & editability**
- **DiffDance** *(2023, ACM MM)* — cascaded coarse→fine motion diffusion. [arXiv](https://arxiv.org/abs/2308.02915) · [DOI](https://doi.org/10.1145/3581783.3612307)
- **EDGE** *(2023, CVPR)* — Transformer denoiser, editing (joint/keyframe/inpainting); introduced the **PFC** metric. [Code](https://github.com/Stanford-TML/EDGE)
- **GMD (Guided Motion Diffusion)** *(2023, ICCV)* — spatial/trajectory guidance for controllable motion (origin of FSR usage). [Code](https://github.com/korrawe/guided-motion-diffusion)
- **Listen, Denoise, Action!** *(2023, ACM TOG)* — diffusion audio-driven motion synthesis. [Code](https://github.com/simonalexanderson/ListenDenoiseAction)

**Theme 2 — Long-sequence structure**
- **LongDanceDiff** *(2023, arXiv)* — conditional diffusion propagating structure across long horizons. [arXiv](https://arxiv.org/abs/2308.11945)
- **LODGE** *(2024, CVPR)* — hierarchical coarse-to-fine diffusion via characteristic dance primitives; 2–4 min generation. [Code](https://github.com/li-ronghui/LODGE)
- **BADM** *(2024, CVPR)* — bidirectional autoregressive diffusion to prevent energy decay / drift.
- **Rethinking Sampling** *(2024, ACCV)* — sampling strategies for long-term generation.

**Theme 3 — Multi-axis control & groups**
- **DanceChat** 📝 *(2025, arXiv)* — LLM choreographic planner emits textual instructions guiding diffusion. [arXiv](https://arxiv.org/abs/2506.10574)
- **GCDance** 📝 *(2025, ICML)* — classifier-free guidance combining music + text-extracted genre embeddings.
- **Beat-It** *(2025, ECCV 2024)* — beat-synchronized multi-condition keyframe control.
- **DisCo** *(2024, CVPR)* — disentangled control for realistic dance. [Code](https://github.com/Wangt-CN/DisCo)
- **MeloDance** *(2025, ACM ICMR)* — dual-pathway structure (beat/tempo/form) vs. emotion (harmony/dynamics).
- **🆕 DanceLDM** 📝 *(2026, Multimedia Systems)* — latent diffusion for dance generation & editing conditioned on music **and** text prompts.
- **POPDG** *(2024, CVPR)* — popular-style 3D generation with PopDanceSet. [Code](https://github.com/Luke-Luo1/POPDG) · **DanceCamera3D** *(2024, CVPR)* — joint camera-movement synthesis. [Code](https://github.com/Carmenw1203/DanceCamera3D-Official)
- Groups: **Controllable Group Choreography** *(2023, ACM TOG)* [DOI](https://doi.org/10.1145/3618356) · **Music-Driven Group Choreography / AIOZ-GDANCE** *(2023, CVPR)* · **Dance-with-You** *(2023, ACM MM)* · **InterDance** *(2024, arXiv)* [arXiv](https://arxiv.org/abs/2412.16982) · [Code](https://github.com/li-ronghui/InterDance) · **CoheDancers** *(2024, arXiv)* [arXiv](https://arxiv.org/abs/2412.19123).

**Theme 4 — Physics integration**
- **PAMD** *(2025)* — differentiable physics inside every denoising step (foot sliding / joint limits / penetration gradients).

---

## 3. 🔀 Hybrid (Retrieval + Generation) Approaches

### 3.1 Structure-First Hybrids
- **DanceIt** *(2021, ACM MM)* — cross-modal hashing retrieval → ST-alignment → conditional-GAN pose-to-video synthesis.
- **Style-Aware Decompose–Recombine (Gao et al.)** *(2025)* — multi-stage unit decomposition/recombination with style preservation.

### 3.2 Retrieval-Guided Generation
- **FineNet + GCRM** *(2023, ICCV)* — dual body/hand diffusion experts; **Genre & Coherent-aware Retrieval Module** selects among generated candidates. [Code](https://github.com/li-ronghui/FineDance)
- **KeyPoseDance** *(2024, CVPR)* — sparse keypose-conditioned diffusion (user-specified or retrieved anchors).

### 3.3 Retrieval-Augmented Refinement
- **MotionRAG-Diff** *(2025)* — hierarchical phrase/section/song retrieval + graph composition → diffusion refinement (RAG for dance).
- **ExGes** *(2025)* — retrieve-then-modulate template paradigm (gesture synthesis; transfers to dance).

---

## 4. 🎬 End-to-End Video Synthesis Track
- **X-Dancer** *(2025, arXiv)* — expressive music→human dance video. [arXiv](https://arxiv.org/abs/2502.17414) · [Code](https://github.com/zychen-ustc/XDancer)
- **MusicInfuser** *(2025, arXiv)* — makes video-diffusion priors "listen and dance." [arXiv](https://arxiv.org/abs/2503.14505) · [Code](https://github.com/SusungHong/MusicInfuser)
- **Dance Any Beat (DabFusion)** *(2025, WACV)* — beat-conditioned dance video generation. [Project](https://dabfusion.github.io)
- **MM-Diffusion** *(2023, CVPR)* — joint audio–video diffusion (coupled generation). [Code](https://github.com/researchmm/MM-Diffusion)
- T2V priors adapted to dance: **Make-A-Video** *(2022)* · **Stable Video Diffusion** *(2023)*.

---

## 5. Related Directions, Foundations & Surveys
- **Reverse direction (dance→music):** **🆕 Dance2MIDI** *(2024, Computational Visual Media, 10(4):791–802)* — dance-driven multi-instrument music generation.
- **Multi-subject motion modeling:** **🆕 Causal Convolutional NN for Multi-Subject Motion** *(2024, Computational Visual Media, 10(1):45–59)* — relevant to group-dance modeling.
- **Body models:** SMPL *(2015, ACM TOG)* · SMPL-X *(2019, CVPR)*.
- **Surveys:** Human Motion Generation *(2023)* · Multimodal RAG *(2025, ACL Findings)* · Vision-to-Music Generation *(2025)*.

---

### How this maps to the paper
Sections 4.1–4.3 of the survey detail these paradigms; the datasets each method
trains/evaluates on are in [`../Datasets/`](../Datasets/), and the metrics used
to compare them are implemented in [`../evaluation/`](../evaluation/).
The 🆕 entries are recent additions to keep the list current.
