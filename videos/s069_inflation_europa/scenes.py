"""Short 069: Preise seit Januar 2020 – Europa im Balkenrennen (Format: Race-Chart, echte Daten).
Daten: hicp.csv (HVPI, Eurostat via EZB Data Portal)."""
from pathlib import Path

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GRID, MUTED, clamp, fade, lerp, prog, rrect, text,
                     text_pop)

# ---------------------------------------------------------------- data
NAMES = dict(RO="Rumänien", HU="Ungarn", EE="Estland", PL="Polen", LT="Litauen",
             CZ="Tschechien", NL="Niederlande", AT="Österreich", DE="Deutschland",
             ES="Spanien", IT="Italien", U2="Euroraum", FR="Frankreich", DK="Dänemark",
             FI="Finnland")
_rows = [l.split(",") for l in (Path(__file__).parent / "hicp.csv").read_text().splitlines()
         if l and not l.startswith("#")]
CODES = _rows[0][1:]
MONTHS = [r[0] for r in _rows[1:]]
IDX = np.array([[float(v) for v in r[1:]] for r in _rows[1:]])       # months x countries
CUM = 100 * (IDX / IDX[0] - 1)                                       # % seit Jan 2020
FINAL = dict(zip(CODES, CUM[-1]))
ORDER_FINAL = sorted(CODES, key=lambda c: -FINAL[c])
M2022 = MONTHS.index("2022-01")

assert MONTHS[0] == "2020-01" and MONTHS[-1] == "2026-10"
assert ORDER_FINAL[:2] == ["RO", "HU"] and all(57.5 <= FINAL[c] < 62.5 for c in ("RO", "HU"))
assert round(FINAL["DE"]) == 30 and round(100 + FINAL["DE"]) == 130
assert set(ORDER_FINAL[-2:]) == {"FI", "DK"} and all(round(FINAL[c]) == 22 for c in ("FI", "DK"))

MON = "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()


def month_label(m):
    y, mo = MONTHS[int(m)].split("-")
    return f"{MON[int(mo) - 1]} {y}"


def ranks(row):
    order = sorted(range(len(CODES)), key=lambda i: -row[i])
    r = np.empty(len(CODES))
    r[order] = np.arange(len(CODES))
    return r


# ---------------------------------------------------------------- layout
TOP, ROW = 450, 59
LX, BX0 = 290, 305
VMAX = 65.0
BW = 525


def bar_color(code):
    return AMBER if code == "DE" else BLUE if code == "U2" else (88, 104, 134)


def draw_race(img, d, t, S):
    keys = [(S.c(0) + 0.4, 0), (S.c(2), M2022), (S.c(3) + 0.3, len(MONTHS) - 1)]
    m = float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))
    i0 = int(m)
    i1 = min(i0 + 1, len(MONTHS) - 1)
    f = m - i0
    vals = lerp(CUM[i0], CUM[i1], f)
    rk = lerp(ranks(CUM[i0]), ranks(CUM[i1]), f)

    text(d, (CX, 270), "Preise seit Januar 2020", 50, FG, prog(t, 0, 0.4), "mm", "Black")
    text(d, (CX, 355), month_label(round(m)), 70, AMBER if i0 >= M2022 else MUTED,
         prog(t, 0, 0.4), "mm", "Black")

    # grid lines at 0/20/40/60 %
    for g in (20, 40, 60):
        x = BX0 + BW * g / VMAX
        d.line((x, TOP - 20, x, TOP + ROW * len(CODES) - 10), fill=fade(GRID, 0.8), width=2)
        text(d, (x, TOP - 38), f"+{g} %", 24, MUTED, 1, "mm", "Medium")

    a = prog(t, 0.1, 0.5)
    for k, code in enumerate(CODES):
        y = TOP + rk[k] * ROW
        v = max(0.0, vals[k])
        col = bar_color(code)
        hl = code in ("DE", "U2")
        text(d, (LX, y + 22), NAMES[code], 30, FG if hl else MUTED, a, "rm",
             "Bold" if hl else "Medium")
        w = BW * clamp(v / VMAX)
        rrect(d, (BX0, y, BX0 + max(8, w), y + 44), 8, fill=fade(col, a))
        text(d, (BX0 + w + 12, y + 22), f"+{v:.0f} %".replace(".", ","), 28,
             FG if hl else MUTED, a, "lm", "Bold")

    # highlight boxes for the narration
    for st, en, codes in ((S.c(3), S.c(4), ("RO", "HU")), (S.c(4), S.c(5), ("DE",)),
                          (S.c(5), S.dur + 1, ("FI", "DK"))):
        p = prog(t, st, 0.4) * (1 - prog(t, en, 0.3))
        if p > 0:
            ys = [TOP + rk[CODES.index(c)] * ROW for c in codes]
            d.rounded_rectangle((SAFE[0], min(ys) - 8, SAFE[2], max(ys) + 52), 12,
                                outline=fade(AMBER, p), width=4)


def draw_end(img, d, t, S):
    de = FINAL["DE"]
    text(d, (CX, 330), "Deutschland", 50, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    text(d, (CX, 410), "Jan 2020  →  Okt 2026", 36, MUTED, prog(t, 0, 0.4), "mm", "Medium")
    p = prog(t, S.c(0) + 0.6, 1.4)
    text(d, (CX - 220, 600), "100 €", 110, FG, prog(t, S.c(0), 0.5), "mm", "Black")
    text(d, (CX, 600), "→", 90, MUTED, prog(t, S.c(0) + 0.4, 0.4), "mm", "Black")
    if p > 0:
        text(d, (CX + 230, 600), f"{100 + de * p:.0f} €", 110, AMBER, 1, "mm", "Black")
    text_pop(d, (CX, 880), "Und dein Gehalt?", t, S.c(1), 80, FG, "mm", "Black")
    text(d, (CX, 1150), "HVPI · Quelle: Eurostat / EZB", 30, MUTED, prog(t, S.c(1) + 0.8, 0.5),
         "mm", "Medium")


def scenes():
    return [
        scene("race", [
            ("Wie stark sind die Preise seit Januar zweitausendzwanzig gestiegen?",
             "Wie stark sind die Preise seit Januar 2020 gestiegen?"),
            "Europa im Vergleich.",
            ("Zweitausendzweiundzwanzig: Die Energiepreise explodieren.",
             "2022: Die Energiepreise explodieren."),
            ("Ganz vorne: Rumänien und Ungarn, mit rund sechzig Prozent.",
             "Ganz vorne: Rumänien und Ungarn, mit rund 60 %."),
            ("Deutschland: plus dreißig Prozent.", "Deutschland: plus 30 %."),
            ("Am wenigsten: Finnland und Dänemark, mit rund zweiundzwanzig Prozent.",
             "Am wenigsten: Finnland und Dänemark, mit rund 22 %."),
        ], draw_race, extra=0.3),
        scene("end", [
            ("Heißt: Was Anfang zweitausendzwanzig hundert Euro gekostet hat, kostet heute rund "
             "hundertdreißig.",
             "Heißt: Was Anfang 2020 100 € gekostet hat, kostet heute rund 130 €."),
            "Ist dein Gehalt genauso stark gestiegen?",
        ], draw_end, extra=0.8),
    ]
