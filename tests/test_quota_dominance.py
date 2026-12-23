"""Where adaptive quotas by ``rho`` beat the recency cut, and where they do not (Corollary 5).

Corollary 5 is a continuous-knapsack statement. With whole events of unequal size the greedy
quota by ``rho = d²/k`` can fall below the recency cut for a single user, and for a population.
This file computes the cases that the documentation states, so that the statement of the README and
of ``docs/THEORY.md`` (where the dominance holds and where it fails) is a checked fact:

* two counterexamples, one of them in the cell KNP3 (1 older A event and 37 newer C events);
* a population in which the recency cut has the larger AUC;
* the bound of the loss, ``max_s rho_s (k_s - 1)`` (the idle tokens of the critical item);
* the sealed counts of histories in which a policy has less separability than the recency cut;
* the third addition of source B to the shortfall pattern of Table 4 (410 cells, 393 with it).

Run: ``python -I -m pytest -q tests/test_quota_dominance.py``.
"""

import csv
import math
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.stats import norm

import displacement as rd
import quotas as qt

RAIZ = Path(__file__).resolve().parents[1]
K = 2048


def recency_separability(sequence, costs, d2) -> float:
    """Return ``sum d²`` of the recency window of ``sequence`` (oldest event first)."""
    used, total = 0, 0.0
    for source in reversed(sequence):
        if used + costs[source] > K:
            break
        used += costs[source]
        total += d2[source]
    return total


def quota_separability(counts, costs, d2) -> float:
    """Return ``sum d²`` of the adaptive quotas by ``rho`` (greedy, the leftover passes on)."""
    d = [math.sqrt(x) for x in d2]
    n = qt.cotas("RHO", np.array([counts]), [0.0] * len(costs), d, costs, 1, K)[0]
    return float(sum(n[i] * d2[i] for i in range(len(costs))))


def test_knp3_user_where_quotas_lose():
    """One older A event and 37 newer C events (cell KNP3): the quota has 2.29, recency 2.3125."""
    costs, d2 = [14, 55], [0.20**2, 0.25**2]
    history = [0] + [1] * 37
    assert abs(quota_separability([1, 37], costs, d2) - 2.29) < 1e-12
    assert abs(recency_separability(history, costs, d2) - 2.3125) < 1e-12


def test_density_counterexample_of_the_theory_statement():
    """K = 2048, costs 55 and 14, densities 0.001001 and 0.001: quotas 2.037035, recency 2.044."""
    costs, d2 = [55, 14], [0.055055, 0.014]
    history = [0] * 37 + [1] * 146
    assert abs(quota_separability([37, 146], costs, d2) - 2.037035) < 1e-9
    assert abs(recency_separability(history, costs, d2) - 2.044) < 1e-9


def test_population_where_recency_has_the_larger_auc():
    """One shared population in which recency has the larger AUC than the quotas by ``rho``.

    Each history has 20,000 events; source X (cost 55, density 0.001001, the higher ``rho``) marks
    an event with probability 0.002 and source Y (cost 14, density 0.001) otherwise. The newest 400
    events and the older 19,600 come from the same stream, so both policies read the same history:
    recency the newest events, the quotas the counts of the whole history.
    ``AUC = E[Phi(sqrt(D1 + D0) / 2)]`` with ``D1, D0`` independent copies of the separability of
    the visible window (Section C5 of ``docs/THEORY.md``).
    """
    costs, d2 = [55, 14], [0.055055, 0.014]
    rng = np.random.default_rng(1)
    n_hist, n_events, n_recent = 40000, 20000, 400
    por_contagem = {}
    d_rec = np.empty(n_hist)
    d_quota = np.empty(n_hist)
    for i in range(n_hist):
        is_y = rng.random(n_recent) >= 0.002
        n_x = int((~is_y).sum()) + int(rng.binomial(n_events - n_recent, 0.002))
        if n_x not in por_contagem:
            por_contagem[n_x] = quota_separability([n_x, n_events - n_x], costs, d2)
        d_rec[i] = recency_separability(is_y.astype(int).tolist(), costs, d2)
        d_quota[i] = por_contagem[n_x]
    order = rng.permutation(n_hist)
    half = n_hist // 2

    def auc(d):
        """Return the AUC of independent pairs of histories (first half against second half)."""
        return norm.cdf(np.sqrt(d[order[:half]] + d[order[half:]]) / 2).mean()

    assert (d_rec > d_quota).mean() > 0.9
    assert auc(d_rec) - auc(d_quota) > 1e-4


def test_loss_of_the_quotas_is_bounded_by_the_critical_item():
    """On random instances recency never exceeds the quotas by more than ``max rho (k - 1)``."""
    rng = np.random.default_rng(20260922)
    worst, losses = 0.0, 0
    for _ in range(3000):
        m = int(rng.integers(2, 4))
        costs = [int(x) for x in rng.choice([14, 30, 55], size=m)]
        d2 = [float(x) for x in rng.uniform(0.005, 0.08, size=m)]
        counts = [int(x) for x in rng.integers(0, 200, size=m)]
        history = [s for s in range(m) for _ in range(counts[s])]
        rng.shuffle(history)
        gap = recency_separability(history, costs, d2) - quota_separability(counts, costs, d2)
        bound = max(d2[s] / costs[s] * (costs[s] - 1) for s in range(m))
        assert gap <= bound + 1e-9
        worst = max(worst, gap)
        losses += gap > 1e-12
    assert losses > 0  # integer events make the quotas lose for some users: dominance is not exact


def _sealed_counts():
    """Return, per cell and policy, the histories whose separability is below the recency cut."""
    path = RAIZ / "output" / "quotas" / "celulas.csv"
    below, total = defaultdict(float), defaultdict(int)
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["historia"] != "RS" or row["politica"] == "REC":
                continue
            n = int(row["n_pos"]) + int(row["n_neg"])
            key = (row["celula"], row["politica"])
            below[key] += float(row["frac_d_abaixo_rec"]) * n
            total[key] += n
    return {key: (round(below[key]), total[key]) for key in below}


def test_sealed_histories_below_recency_per_cell():
    """KNP1-KNP3 and FIX1: no history has RHO below REC; NUL1 (equal rho): 107,405 of 500,000."""
    counts = _sealed_counts()
    for cell in ("KNP1", "KNP2", "KNP3", "FIX1"):
        assert counts[(cell, "RHO")] == (0, 500000), cell
    assert counts[("NUL1", "RHO")] == (107405, 500000)
    assert counts[("DEC1", "RHO")] == (500000, 500000)  # outside assumption (ii), by design


def test_table4_pattern_counts_with_the_third_addition_of_b():
    """410 cells show the registered pattern; 393 also have ABC above AC (B added to AC helps)."""
    auc = defaultdict(list)
    path = RAIZ / "output" / "replication" / "celulas.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            auc[(int(row["i_celula"]), row["combo"])].append(float(row["auc"]))
    pattern = with_third = 0
    for cell in sorted({key[0] for key in auc}):
        mean = {c: sum(auc[(cell, c)]) / len(auc[(cell, c)]) for c in rd.COMBOS}
        if rd.padrao_p3(mean):
            pattern += 1
            with_third += mean["ABC"] > mean["AC"]
    assert (pattern, with_third) == (410, 393)


def test_fusion_null_cell_overflows_for_32_raw_histories_and_no_fused_one():
    """CMP6: the null is exact in the fluid model only; 32 of 500,000 raw windows overflow."""
    overflow, users, auc = defaultdict(float), defaultdict(int), {}
    path = RAIZ / "output" / "fusion" / "celulas.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["celula"] == "CMP6" and row["braco"] in ("RS", "RF"):
                n = int(row["n_pos"]) + int(row["n_neg"])
                overflow[row["braco"]] += float(row["frac_saturada"]) * n
                users[row["braco"]] += n
                auc[row["braco"], row["semente"]] = float(row["auc"])
    assert (round(overflow["RS"]), users["RS"]) == (32, 500000)
    assert (round(overflow["RF"]), users["RF"]) == (0, 500000)
    assert all(auc["RF", s] != auc["RS", s] for s in "01234")
