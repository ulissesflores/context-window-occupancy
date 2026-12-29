<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. README and picture files outside the seal; claims narrowed to what the evidence supports

- Status: accepted
- Date: 2026-12-22

## Context

The README had one language and no pictures, and an independent read of the repository (run offline, with the
code executed) found several sentences that went further than the evidence: every output "regenerates byte for
byte" while the three PNG figures only warn when they differ; the quota result stated without the
whole-event caveat of the continuous knapsack; the fusion factor described as holding in expectation although a
partial block still costs one fused event; the pre-registration dates presented without saying what the
repository can and cannot show about them; and estimates presented without saying which inputs are assumptions.
The seal covers `code/`, `scripts/make_figures.py`, `configs/stages.json`, the pre-registrations and grids, the
outputs under `output/` and the listed tests; the README, `docs/`, `NOTICE`, `pyproject.toml` and `assets/` are
outside it.

## Decision

1. The README is rewritten in English, Portuguese (Brazil), Spanish, Italian and Hebrew with a banner, four
   finding cards, a chart of the DDP all-reduce to compute ratio by link and a terminal recording of the seal
   check. The pictures are drawn by `assets/brand/make_brand.py` from `output/results.json`; no number is typed
   by hand.
2. Claims follow the evidence: the README states what the byte comparison covers, that the closed forms are
   fluid-model statements, that Corollary 5 is a continuous-knapsack statement that whole events can break in single instances, that the pre-registration
   dates rest on the author's statement, and which estimate inputs are assumptions; `docs/THEORY.md` states the
   non-degeneracy conditions of the occupancy-weighted mean and corrects the expectation claim for fusion.
3. Tests outside the seal check selected strings and numbers of the presentation: `assets/brand/test_brand_numbers.py` recomputes every drawn number
   from the summaries; `assets/brand/test_readme_numbers.py` checks the picture descriptions, the numeric parity of
   the five languages and the pictures each README embeds. `pyproject.toml` lists `assets/brand` in `testpaths`.
4. No sealed file changed: `python make_provenance.py --verify` prints the same root before and after.

## Points that need a new version (sealed files, not edited)

- `configs/estimates_inputs.json` and `code/estimates.py`: the number of GPUs per node, the average window length,
  the number of passes and the FLOP convention are implicit; they should be explicit `ASSUMPTION` inputs.
- `code/quotas_analytic_table.py`: the Poisson support is truncated and tiny weights are dropped; the
  truncated mass and a convergence check should be reported.
- `code/case_figures.py` and the Figure 2 image: the legend should say inside the picture that it is an
  illustrative reconstruction from separate public sources.
- `run_all.py`: the image comparison only warns; an archived run log would make the strict and advisory
  comparisons auditable.

## Alternatives considered

- Editing the sealed files now: rejected, the seal and the published record would no longer describe the same
  files; the release already has a DOI, so a new version can carry these changes with a new seal.
- Counting the new tests in `tests/`: rejected, the listed tests are inside the chain and a new file changes the seal.
- Keeping one-language README text with pictures only: rejected, the pictures carry the claims and each language
  has its own set.
