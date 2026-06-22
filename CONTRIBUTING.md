# Contributing

Thanks for helping improve this curated resource for music-to-dance generation.

## What we welcome
- **New dataset pages** — follow the structure of an existing page in
  [`Datasets/`](Datasets/) (Overview · Data Format · joint index · Strengths &
  Limitations · Papers Using This Dataset) and add a row to
  [`Datasets/README.md`](Datasets/README.md).
- **Method/paper entries** — add to [`Methods/README.md`](Methods/README.md)
  under the correct paradigm, using the format
  `**Name** *(Year, Venue)* — one-line summary.` with `[arXiv]`/`[DOI]`/`[Code]`
  links where available. Please don't invent links — omit a link rather than
  guess a URL.
- **Evaluation toolkit** — see [`evaluation/`](evaluation/). New metrics should
  cite the corresponding equation, state the higher/lower-is-better direction,
  and ship with a unit test in `evaluation/tests/`.

## Evaluation toolkit conventions
- Pure NumPy/SciPy; no heavy framework dependencies in core code.
- Motions are `(T, J, 3)` in metres; make `up_axis` and joint indices explicit.
- Run the tests before submitting:
  ```bash
  cd evaluation && pip install -r requirements.txt
  python tests/test_metrics.py        # or: pytest tests/
  python examples/demo.py
  ```

## Pull requests
Keep PRs focused, describe the change, and update the relevant README. For
dataset/metric numbers, cite the source (paper, official page, or your
measurement protocol).
