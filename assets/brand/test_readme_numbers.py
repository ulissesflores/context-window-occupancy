# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Lock the numbers of the five README files and their pictures to the sealed results.

Purpose
-------
``tests/test_doc_numbers.py`` locks the English README, THEORY and REPRODUCIBILITY against the
sealed outputs. This test adds what that file does not see: the numbers in the picture
descriptions, the parity of the numeric tokens among the five languages, and the presence of the
language selector and of the pictures in every README.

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

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FILES = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
ISOLATES = dict.fromkeys(map(ord, "\u2066\u2067\u2068\u2069\u200e\u200f"))


def _text(lang: str) -> str:
    """Return one README with the bidirectional isolates removed."""
    return (ROOT / FILES[lang]).read_text(encoding="utf-8").translate(ISOLATES)


def _numbers(lang: str) -> set[str]:
    """Return the numeric tokens of one README (link targets removed, point as decimal)."""
    t = re.sub(r"\]\([^)]*\)", "](x)", _text(lang))
    t = re.sub(r"(?<=\d)[,.](?=\d{3}\b)", "", t)
    if lang not in ("en", "he"):
        t = re.sub(r"(?<=\d),(?=\d)", ".", t)
    return set(re.findall(r"\d+(?:\.\d+)?", t))


def test_picture_descriptions_state_the_sealed_numbers() -> None:
    """The English banner and card descriptions print the counts of ``results.json``."""
    r = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    rep, kat, est = r["replication"], r["token_kat"], r["estimates"]
    t = _text("en")
    assert (rep["cells"], rep["q2_tested"], rep["q2_discordant"]) == (720, 2011, 0)
    assert "followed the closed form in 2,011 of 2,011 tested comparisons (0 discordant)" in t
    assert "0 of 2,011 tested sign comparisons discordant" in t
    assert (kat["kt_s_cells"], kat["kt_s_agree"], kat["kt_n_combos"]) == (8, 8, 16)
    assert "8 of 8 token-budget cells agree in sign" in t
    assert round(kat["kt_n_max_abs_deviation"], 4) == 0.0019
    assert "largest AUC deviation 0.0019" in t
    assert round(est["E1_razao"], 1) == 3.9
    assert "an estimate of 3.9 times more transactions" in t


def test_the_five_languages_carry_the_same_numbers() -> None:
    """Same numeric tokens in every README (decimal marks normalised)."""
    base = _numbers("en")
    for lang in ("pt-BR", "es", "it", "he"):
        other = _numbers(lang)
        assert not base - other, (lang, sorted(base - other))
        assert not other - base, (lang, sorted(other - base))


def test_every_readme_has_the_selector_and_the_pictures() -> None:
    """Language selector, banner, cards, chart, recording and lockup in each README."""
    for lang, name in FILES.items():
        t = (ROOT / name).read_text(encoding="utf-8")
        for target in FILES.values():
            if target != name:
                assert f"]({target})" in t, (lang, target)
        for kind in ("banner", "cards", "chart"):
            for theme in ("light", "dark"):
                assert f"assets/brand/{kind}-{lang}-{theme}.svg" in t, (lang, kind, theme)
        assert "assets/demo/verify-light.gif" in t and "assets/demo/verify-dark.gif" in t, lang
        assert "assets/brand/lab-lockup-light.png" in t, lang


def test_every_referenced_picture_exists() -> None:
    """Each ``assets/`` path that a README names is a file of the repository."""
    for name in FILES.values():
        t = (ROOT / name).read_text(encoding="utf-8")
        for rel in set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', t)):
            assert (ROOT / rel).is_file(), (name, rel)
