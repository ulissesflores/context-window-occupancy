"""A reader that weights each event by ``d^1.1`` instead of ``d`` is not detected by the EXP grid.

``docs/THEORY.md`` (section EXP) says what the exponent grid detects. This file computes the
fluid change in AUC of the six EXP cells for a linear reader with weights ``d_s^q``: ``q = 1`` is
the optimal reader of the model, ``q = 1.1`` a slightly different one. All six signs survive and
the largest shift of the change in AUC is 0.000218, far below the frozen tolerance of every cell,
so the grid cannot tell the two readers apart (it excludes only the rival rules that the section
lists).

Run: ``python -I -m pytest -q tests/test_exponent_reader_power.py``.
"""

import json
import math
from pathlib import Path

from scipy.stats import norm

GRID = json.loads((Path(__file__).resolve().parents[1] / "data/exponent_grid.json").read_text())


def fluid_auc(sources, horizon_days, q):
    """Return the fluid AUC of a linear reader with weights ``d**q`` (``q = 1`` is optimal)."""
    k_total = GRID["K"]
    rate = sum(s["lam"] * s["k"] for s in sources)
    h = min(horizon_days, k_total / rate)
    num = sum(h * s["lam"] * s["d"] ** q * s["d"] for s in sources) ** 2
    den = sum(h * s["lam"] * s["d"] ** (2 * q) for s in sources)
    return norm.cdf(math.sqrt(num / den) / math.sqrt(2))


def test_a_slightly_different_reader_passes_the_exponent_grid():
    """All six signs agree and the largest shift of the change in AUC is below 0.00025."""
    largest = 0.0
    for cell in GRID["celulas"]:
        base = list(cell["R"].values())
        both = base + list(cell["S"].values())
        delta = {
            q: fluid_auc(both, cell["T"], q) - fluid_auc(base, cell["T"], q) for q in (1.0, 1.1)
        }
        assert (delta[1.0] > 0) == (delta[1.1] > 0), cell["id"]
        largest = max(largest, abs(delta[1.1] - delta[1.0]))
    assert 0.0002 < largest < 0.00025
