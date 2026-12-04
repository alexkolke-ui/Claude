"""Short 079: 1,6 Billionen Euro Bargeld – wie viel ist eine Billion? (Format: Zahl, die man nicht glaubt)
Daten: bargeld.csv (Euro-Banknotenumlauf, EZB Data Portal)."""
from pathlib import Path

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, Chart, dot, ease_in_out, fade, num, prog,
                     rrect, text, text_pop)

# ---------------------------------------------------------------- data & model
_rows = [l.split(",") for l in (Path(__file__).parent / "bargeld.csv").read_text().splitlines()
         if l and not l.startswith(("#", "month"))]
MONTHS = [m for m, _ in _rows]
MRD = np.array([float(v) for _, v in _rows])
NOW = MRD[-1]
END_2002 = MRD[MONTHS.index("2002-12")]
INCOME = 100_000
BIO = 1e12
YEARS_INCOME = BIO / INCOME
YEARS_SEC = BIO / (365.25 * 86_400)
LASCAUX = 19_000                       # Höhlenmalereien von Lascaux: ca. 17.000–19.000 Jahre alt

assert MONTHS[-1] == "2026-10" and round(NOW / 1000, 1) == 1.6        # "rund 1,6 Billionen"
assert NOW / END_2002 > 4                                              # "mehr als vervierfacht"
assert YEARS_INCOME == 10_000_000                                      # "zehn Millionen Jahre"
assert 31_500 < YEARS_SEC < 31_800 and round(YEARS_SEC, -2) == 31_700  # "31.700 Jahre"
assert YEARS_SEC > LASCAUX

XS = np.array([int(m[:4]) + (int(m[5:]) - 1) / 12 for m in MONTHS])
CH = Chart((190, 560, 880, 1200), (2002, 2027), (0, 1800))


def draw_cash(img, d, t, S):
    text(d, (CX, 300), "Euro-Bargeld im Umlauf", 50, FG, prog(t, 0, 0.4), "mm", "Black")
    p = prog(t, S.c(0) + 0.4, max(1.0, S.e(0) - S.c(0) - 0.4), ease_in_out)
    x = 2002 + (XS[-1] - 2002) * p
    v = float(np.interp(x, XS, MRD))
    text(d, (CX, 420), f"{v / 1000:.2f} Billionen €".replace(".", ","), 84, AMBER, 1, "mm",
         "Black")
    CH.axes(d, prog(t, 0.2, 0.5), [2002, 2010, 2018, 2026], [0, 500, 1000, 1500], str,
            lambda y: f"{y} Mrd." if y else "0")
    if p > 0:
        end = CH.line(d, XS, MRD, AMBER, 7, x)
        dot(d, end, 11, AMBER)
    a = prog(t, S.c(1), 0.4)
    text(d, (CX, 500), "Seit Ende 2002: mehr als ×4", 36, MUTED, a, "mm", "Bold")


def draw_scale(img, d, t, S):
    text_pop(d, (CX, 330), "1 Billion", t, 0, 96, FG, "mm", "Black")
    text_pop(d, (CX, 440), "= 1.000 Milliarden", t, S.c(0), 60, AMBER, "mm", "Black")
    rows = [("1 Million", "10 Jahre", S.c(1) + 0.3), ("1 Milliarde", "10.000 Jahre", S.c(1) + 1.2),
            ("1 Billion", "10.000.000 Jahre", S.c(1) + 2.2)]
    a0 = prog(t, S.c(1), 0.4)
    text(d, (CX, 590), "bei 100.000 € pro Jahr", 36, MUTED, a0, "mm", "Bold")
    for i, (lab, val, st) in enumerate(rows):
        a = prog(t, st, 0.4)
        y = 680 + i * 150
        rrect(d, (SAFE[0] + 30, y, SAFE[2] - 30, y + 120), 20, fill=fade((26, 35, 56), a))
        text(d, (SAFE[0] + 70, y + 60), lab, 44, FG, a, "lm", "Bold")
        text(d, (SAFE[2] - 70, y + 60), val, 48, AMBER if i == 2 else GREEN, a, "rm", "Black")


def draw_seconds(img, d, t, S):
    text_pop(d, (CX, 380), "1 Billion Sekunden", t, S.c(0), 72, FG, "mm", "Black")
    text_pop(d, (CX, 520), f"≈ {num(round(YEARS_SEC, -2))} Jahre", t, S.c(0) + 1.5, 96, AMBER,
             "mm", "Black")
    a = prog(t, S.c(1), 0.4)
    rrect(d, (SAFE[0] + 30, 700, SAFE[2] - 30, 900), 24, fill=fade((26, 35, 56), a))
    text(d, (CX, 760), "Höhlenmalereien von Lascaux:", 40, MUTED, a, "mm", "Bold")
    text(d, (CX, 840), "ca. 17.000–19.000 Jahre", 52, BLUE, a, "mm", "Black")


def scenes():
    return [
        scene("cash", [
            ("Im Euroraum sind gerade rund eins Komma sechs Billionen Euro Bargeld im Umlauf.",
             "Im Euroraum sind gerade rund 1,6 Billionen Euro Bargeld im Umlauf."),
            ("Seit Ende zweitausendzwei hat sich die Menge mehr als vervierfacht.",
             "Seit Ende 2002 hat sich die Menge mehr als vervierfacht."),
            "Aber wie viel ist eigentlich eine Billion?",
        ], draw_cash, extra=0.3),
        scene("scale", [
            ("Eine Billion sind tausend Milliarden.", "Eine Billion sind 1.000 Milliarden."),
            ("Mit hunderttausend Euro im Jahr bräuchtest du für eine Billion zehn Millionen "
             "Jahre.",
             "Mit 100.000 € im Jahr bräuchtest du für eine Billion 10 Millionen Jahre."),
        ], draw_scale, extra=0.5),
        scene("seconds", [
            ("Und eine Billion Sekunden sind rund einunddreißigtausendsiebenhundert Jahre.",
             "Und eine Billion Sekunden sind rund 31.700 Jahre."),
            "Damals gab es nicht einmal die Höhlenmalereien von Lascaux.",
        ], draw_seconds, extra=0.8),
    ]
