# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers drawn in the README pictures to the sealed summaries.

Purpose
-------
``make_brand.py`` reads the pictures' numbers from ``output/results.json``. This test recomputes
them from the underlying summaries (``output/replication/resumo.json``,
``output/kat_token/resumo.json``, ``output/estimativas.json`` and
``output/tables/enlaces_allreduce.csv``) and compares them with ``facts.json`` and with the text
of the generated images.

How to run
----------
``python -m pytest assets/brand`` from the repository root.

Status
------
Presentation checks; the published numbers are locked by ``tests/test_paper_numbers.py``.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765.
https://github.com/ulissesflores/context-window-occupancy
"""

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

import make_brand  # noqa: E402


def _json(rel: str) -> dict:
    """Return one sealed JSON file of the repository."""
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def test_sign_counts_come_from_the_summaries() -> None:
    """0 discordant of 2,011 tested comparisons; 8 of 8 token-budget cells, 40 seed signs."""
    f = make_brand.measure()
    q2 = _json("output/replication/resumo.json")["avaliar_quebra"]["Q2"]
    assert (f["tested"], f["discordant"]) == (q2["testadas"], q2["discordantes"]) == (2011, 0)
    assert f["cells"] == 720
    kat = _json("output/kat_token/resumo.json")["avaliar_kat"]
    cells = kat["por_celula"]
    assert f["kat_cells"] == kat["KT_S"]["celulas"] == len(cells) == 8
    assert f["kat_agree"] == sum(c["sinal"] == "concorda" for c in cells) == 8
    assert f["kat_signs"] == 40


def test_deviation_and_estimates_come_from_the_summaries() -> None:
    """Largest AUC deviation of the token-budget test, and the two transaction counts."""
    f = make_brand.measure()
    levels = [
        n["desvio"]
        for c in _json("output/kat_token/resumo.json")["avaliar_kat"]["por_celula"]
        for n in c["nivel"].values()
    ]
    assert f["kat_dev"] == round(max(abs(x) for x in levels), 4) == 0.0019
    est = _json("output/estimativas.json")
    assert f["txn_compact"] == round(est["E1_txn_ctx_compacto"]) == 146
    assert f["txn_text"] == round(est["E1_txn_ctx_texto"]) == 37
    assert f["ratio"] == round(est["E1_txn_ctx_compacto"] / est["E1_txn_ctx_texto"], 1) == 3.9


def test_chart_rows_are_the_published_link_table() -> None:
    """The six bars are the DDP over compute ratios of the sealed link table."""
    f = make_brand.measure()
    with (ROOT / "output" / "tables" / "enlaces_allreduce.csv").open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    assert [f[f"link{i}"] for i in range(6)] == [float(r["razao_ddp_sobre_computo"]) for r in rows]
    assert [f[f"link{i}"] for i in range(6)] == [0.013, 0.009, 0.079, 0.158, 0.317, 1.268]


def test_committed_facts_are_current() -> None:
    """``facts.json`` equals what ``measure()`` returns now."""
    committed = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
    assert committed == make_brand.measure()


def test_images_show_the_numbers() -> None:
    """Every card and chart row, in every language and theme, prints the number it claims."""
    f = make_brand.measure()
    for lang in make_brand.LANGS:
        for theme in make_brand.THEMES:
            cards = (HERE / f"cards-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for card in make_brand.SPEC["cards"]:
                assert card["value"](f, lang) in cards
            chart = (HERE / f"chart-{lang}-{theme}.svg").read_text(encoding="utf-8")
            for i in range(6):
                assert make_brand.fmt(f[f"link{i}"], lang, 3) in chart
