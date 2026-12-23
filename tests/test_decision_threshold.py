"""In the displacement replication the floor 0.005 decides every sign comparison.

The pre-registered threshold of a sign comparison is ``max(0.005, 3·SE)``, with ``SE`` the standard
error of the difference of the means of two combinations over the seeds. This file recomputes the
largest ``3·SE`` over the 2,160 comparisons (three additions of source C in 720 cells) from the
sealed cells: it stays below 0.005, so the three-standard-error branch never decides and the 149
comparisons below the threshold are those whose predicted change is below the floor.

Run: ``python -I -m pytest -q tests/test_decision_threshold.py``.
"""

import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[1]


def test_three_standard_errors_never_exceed_the_floor():
    """Largest 3·SE over the 2,160 comparisons is 0.004161, below the floor 0.005."""
    auc = defaultdict(list)
    path = RAIZ / "output" / "replication" / "celulas.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            auc[(int(row["i_celula"]), row["combo"])].append(float(row["auc"]))
    comparisons, largest = 0, 0.0
    for cell in sorted({key[0] for key in auc}):
        for without, with_c in (("A", "AC"), ("B", "BC"), ("AB", "ABC")):
            x, y = np.array(auc[(cell, without)]), np.array(auc[(cell, with_c)])
            se = np.sqrt(x.var(ddof=1) / len(x) + y.var(ddof=1) / len(y))
            largest = max(largest, 3 * se)
            comparisons += 1
    assert comparisons == 2160
    assert abs(largest - 0.004161) < 1e-6
    assert largest < 0.005
