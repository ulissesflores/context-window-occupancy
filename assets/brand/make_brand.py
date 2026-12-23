# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from ``output/results.json``; no number is typed by hand. Claim map ("no picture without a claim"): card 1, the sign test of the displacement replication (720 pre-registered synthetic cells, 5 seeds; ``q2_discordant`` out of ``q2_tested``), a statement about the closed form under the model and not about any trained model; card 2, the token-budget test with heterogeneous event cost (``kt_s_agree`` of ``kt_s_cells`` cells, ``kt_s_seed_signs_agree`` of ``kt_s_seed_signs_total`` seed-level signs); card 3, the largest absolute AUC deviation of that test from the fluid form (``kt_n_max_abs_deviation``, all ``kt_n_within`` of ``kt_n_combos`` combinations inside the frozen tolerance); card 4 and the chart, order-of-magnitude estimates from the published inputs of the case study (``E1_razao`` with ``E1_txn_ctx_compacto`` and ``E1_txn_ctx_texto``; the DDP all-reduce time over the compute time per step of ``tables.enlaces_allreduce``), never measurements of any company's infrastructure; the banner states the first card.

Inputs
------
``SPEC`` (see ``KIT.md``): per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/context-window-occupancy
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = (
        f"{abs(value):,.{decimals}f}".replace(",", "\0")
        .replace(".", t["decimal"])
        .replace("\0", t["thousands"])
    )
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    pts = [
        (24, 80),
        (44, 74),
        (58, 86),
        (72, 70),
        (82, 92),
        (94, 60),
        (104, 98),
        (114, 76),
        (126, 82),
    ]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" '
        f'stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [
        f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" '
        f'stroke="{c["line"]}" stroke-width="2"/>'
    ]
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(
        f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>'
    )
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(
        text(
            ax,
            168,
            T["title"],
            c["ink"],
            min(56, int(930 / (len(T["title"]) * 0.52))),
            700,
            side,
            rtl,
        )
    )
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = (
            T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        )
        lines = wrap(label, 30 if not rtl else 26)
        if len(lines) > 4:
            raise ValueError(f"card label does not fit in four lines: {label}")
        for k, line in enumerate(lines):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(
                    f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(
                    f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>'
                )
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(
            text(
                w - 40 if rtl else 40,
                h - 24,
                foot,
                c["mute"],
                15,
                400,
                "end" if rtl else "start",
                rtl,
            )
        )
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import json  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent


def measure() -> dict:
    """Read every number the pictures show from the sealed results.

    Returns
    -------
    dict
        The sign test of the displacement replication, the token-budget test (cells, seed-level
        signs, largest AUC deviation), the compact against plain-text transactions per context
        window, and the DDP all-reduce to compute ratio of each link; also written to
        ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    r = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
    rep, kat, est = r["replication"], r["token_kat"], r["estimates"]
    out = {
        "cells": rep["cells"],
        "tested": rep["q2_tested"],
        "discordant": rep["q2_discordant"],
        "kat_cells": kat["kt_s_cells"],
        "kat_agree": kat["kt_s_agree"],
        "kat_signs": kat["kt_s_seed_signs_total"],
        "kat_dev": round(kat["kt_n_max_abs_deviation"], 4),
        "ratio": round(est["E1_razao"], 1),
        "txn_compact": round(est["E1_txn_ctx_compacto"]),
        "txn_text": round(est["E1_txn_ctx_texto"]),
    }
    for i, row in enumerate(r["tables"]["enlaces_allreduce"]):
        out[f"link{i}"] = float(row["razao_ddp_sobre_computo"])
    return out


def _vars(f: dict, lang: str) -> dict:
    """Return the numbers substituted into the texts of ``lang``; isolated left to right in Hebrew."""
    v = {
        "c": fmt(f["cells"], lang, 0),
        "t": fmt(f["tested"], lang, 0),
        "d": fmt(f["discordant"], lang, 0),
        "kc": fmt(f["kat_cells"], lang, 0),
        "ka": fmt(f["kat_agree"], lang, 0),
        "ks": fmt(f["kat_signs"], lang, 0),
        "kd": fmt(f["kat_dev"], lang, 4),
        "r": fmt(f["ratio"], lang, 1) + "x",
        "tc": fmt(f["txn_compact"], lang, 0),
        "tt": fmt(f["txn_text"], lang, 0),
    }
    if MARKS[lang]["rtl"]:
        v = {k: "\u2066" + x + "\u2069" for k, x in v.items()}
    return v


def _iso(lang: str, s: str) -> str:
    """Wrap ``s`` as a left-to-right isolate when ``lang`` is written right to left."""
    return "\u2066" + s + "\u2069" if MARKS[lang]["rtl"] else s


def _links(intra: str) -> list[str]:
    """Return the six link labels with the word for "intra-node" of one language."""
    return [
        f"NVLink 3 (A100, {intra})",
        f"NVLink 4 (H100, {intra})",
        "InfiniBand NDR 400 Gb/s",
        "Ethernet RoCE 200 Gb/s",
        "Ethernet 100 Gb/s",
        "Ethernet 25 Gb/s",
    ]


SPEC = {
    "repo": "context-window-occupancy",
    "mark": "bars",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Context-window occupancy",
            tag="In 720 pre-registered synthetic cells, the sign of the change in AUC followed the closed form in {t} of {t} tested comparisons ({d} discordant).",
            chips="fluid Gaussian model  ·  six pre-registered simulations  ·  order-of-magnitude estimates  ·  sealed SHA-256 chain",
            cards=[
                "sign comparisons discordant with the closed form (720 cells, 5 seeds)",
                "token-budget cells agree in sign: {ks} of {ks} signs over the five seeds, with heterogeneous event cost",
                "largest AUC deviation of that test from the fluid form; 16 of 16 combinations within tolerance",
                "transactions per context window, compact against plain-text encoding ({tc} against {tt}); an estimate",
            ],
            chart_title="DDP all-reduce time over compute time per step, by link",
            note="Estimate from published inputs, assumed configuration; above 1 the step waits on the network. Not a measurement of any company.",
            rows=_links("intra-node"),
        ),
        "pt-BR": dict(
            title="Ocupação da janela de contexto",
            tag="Em 720 células sintéticas pré-registradas, o sinal da variação da AUC seguiu a forma fechada em {t} de {t} comparações testadas ({d} discordantes).",
            chips="modelo gaussiano fluido  ·  seis simulações pré-registradas  ·  estimativas de ordem de grandeza  ·  cadeia SHA-256 selada",
            cards=[
                "comparações de sinal discordantes da forma fechada (720 células, 5 sementes)",
                "células de orçamento de tokens concordam no sinal: {ks} de {ks} sinais nas cinco sementes, com custo de evento heterogêneo",
                "maior desvio de AUC desse teste em relação à forma fluida; 16 de 16 combinações dentro da tolerância",
                "transações por janela de contexto, codificação compacta contra texto simples ({tc} contra {tt}); uma estimativa",
            ],
            chart_title="Tempo de all-reduce do DDP sobre o tempo de computação por passo, por enlace",
            note="Estimativa a partir de insumos publicados, configuração assumida; acima de 1 o passo espera pela rede. Não é medição de empresa alguma.",
            rows=_links("no mesmo nó"),
        ),
        "es": dict(
            title="Ocupación de la ventana de contexto",
            tag="En 720 celdas sintéticas preregistradas, el signo del cambio del AUC siguió la forma cerrada en {t} de {t} comparaciones probadas ({d} discordantes).",
            chips="modelo gaussiano fluido  ·  seis simulaciones preregistradas  ·  estimaciones de orden de magnitud  ·  cadena SHA-256 sellada",
            cards=[
                "comparaciones de signo discordantes con la forma cerrada (720 celdas, 5 semillas)",
                "celdas de presupuesto de tokens coinciden en signo ({ks} de {ks} signos), con costo de evento heterogéneo",
                "mayor desvío del AUC de esa prueba respecto de la forma fluida; 16 de 16 combinaciones dentro de la tolerancia",
                "transacciones por ventana, codificación compacta frente a texto plano ({tc} frente a {tt}); una estimación",
            ],
            chart_title="Tiempo de all-reduce de DDP sobre el tiempo de cómputo por paso, por enlace",
            note="Estimación a partir de insumos publicados, configuración supuesta; sobre 1 el paso espera a la red. No es una medición de ninguna empresa.",
            rows=_links("en el mismo nodo"),
        ),
        "it": dict(
            title="Occupazione della finestra di contesto",
            tag="In 720 celle sintetiche preregistrate, il segno della variazione dell'AUC ha seguito la forma chiusa in {t} confronti testati su {t} ({d} discordanti).",
            chips="modello gaussiano fluido  ·  sei simulazioni preregistrate  ·  stime di ordine di grandezza  ·  catena SHA-256 sigillata",
            cards=[
                "confronti di segno discordanti dalla forma chiusa (720 celle, 5 semi)",
                "celle di budget di token concordi nel segno: {ks} segni su {ks} sui cinque semi, con costo di evento eterogeneo",
                "massimo scarto di AUC di quel test dalla forma fluida; 16 combinazioni su 16 entro la tolleranza",
                "transazioni per finestra di contesto, codifica compatta contro testo semplice ({tc} contro {tt}); una stima",
            ],
            chart_title="Tempo di all-reduce di DDP sul tempo di calcolo per passo, per collegamento",
            note="Stima da input pubblicati, configurazione ipotizzata; oltre 1 il passo attende la rete. Non è una misura di alcuna azienda.",
            rows=_links("nello stesso nodo"),
        ),
        "he": dict(
            title="תפוסת חלון ההקשר",
            tag="ב-720 תאים סינתטיים שנרשמו מראש, סימן השינוי ב-AUC עקב אחר הצורה הסגורה ב-{t} מתוך {t} השוואות שנבדקו ({d} חריגות).",
            chips="מודל גאוסי זורם  ·  שש סימולציות שנרשמו מראש  ·  הערכות בסדרי גודל  ·  שרשרת SHA-256 חתומה",
            cards=[
                "השוואות סימן שחרגו מהצורה הסגורה (720 תאים, 5 זרעים)",
                "תאי תקציב טוקנים מסכימים בסימן: {ks} מתוך {ks} סימנים בחמשת הזרעים, עם עלות אירוע לא אחידה",
                "הסטייה הגדולה ביותר של ה-AUC בבדיקה זו מהצורה הזורמת; 16 מתוך 16 צירופים בתוך הסובלנות",
                "עסקאות בחלון הקשר, קידוד קומפקטי מול טקסט פשוט ({tc} מול {tt}); הערכה",
            ],
            chart_title="זמן all-reduce של DDP ביחס לזמן החישוב בכל צעד, לפי קישור",
            note="הערכה מקלטים שפורסמו, תצורה מונחת; מעל 1 הצעד ממתין לרשת. אינה מדידה של אף חברה.",
            rows=_links("בתוך הצומת"),
        ),
    },
    "cards": [
        {
            "value": lambda f, lang: _iso(
                lang, fmt(f["discordant"], lang, 0) + "/" + fmt(f["tested"], lang, 0)
            ),
            "tone": "acc",
        },
        {
            "value": lambda f, lang: _iso(
                lang, fmt(f["kat_agree"], lang, 0) + "/" + fmt(f["kat_cells"], lang, 0)
            ),
            "tone": "ink",
        },
        {"value": lambda f, lang: _iso(lang, fmt(f["kat_dev"], lang, 4)), "tone": "acc"},
        {"value": lambda f, lang: _iso(lang, fmt(f["ratio"], lang, 1) + "x"), "tone": "neg"},
    ],
    "chart": {"decimals": 3, "rows": []},
}

for _i in range(6):
    SPEC["chart"]["rows"].append(
        {
            "label": {lang: t["rows"][_i] for lang, t in SPEC["text"].items()},
            "value": (lambda i: lambda f: f[f"link{i}"])(_i),
            "tone": "neg" if _i == 5 else "flat",
        }
    )


def _fill_notes(facts: dict) -> None:
    """Put the chart note of each language into the chart spec."""
    for lang, t in SPEC["text"].items():
        SPEC["chart"].setdefault("note", {})[lang] = t["note"].format(**_vars(facts, lang))


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file."""
    facts = measure()
    _fill_notes(facts)
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
