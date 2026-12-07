"""Short 081: Wie schnell Inflation dein Geld halbiert – die 70er-Regel (Alltagsmathe + echte Daten).
Daten für 2002→2026: ../s080_25_jahre_euro/hicp_de_2002_2026.csv (HVPI Deutschland)."""
from math import log
from pathlib import Path

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, RED, Chart, card, dot, ease_in_out, eur, fade,
                     prog, rrect, text, text_pop)

# ---------------------------------------------------------------- model


def half(i):
    return log(2) / log(1 + i)


H2, H3, H5 = half(0.02), half(0.03), half(0.05)
_rows = [l.split(";") for l in (Path(__file__).parent.parent / "s080_25_jahre_euro" /
                                "hicp_de_2002_2026.csv").read_text().splitlines()
         if l.startswith("000000;")]
P2002, P2026 = float(_rows[0][1]), float(_rows[0][2])
COST_NOW = 100 * P2026 / P2002
LOSS = 1 - P2002 / P2026

assert round(H2) == 35 and round(H3) == 23 and round(H5) == 14          # 35 / 23 / 14 Jahre
assert abs(70 / 2 - H2) < 1 and abs(70 / 3 - H3) < 1 and abs(70 / 5 - H5) < 1   # Faustregel trägt
assert round(COST_NOW) == 169                                             # "rund hundertneunundsechzig"
assert 0.40 < LOSS < 0.42                                                 # "gut vierzig Prozent"

X = np.linspace(0, 50, 201)
CH = Chart((190, 560, 850, 1180), (0, 50), (0, 100))
CURVES = [(0.02, BLUE, "2 %"), (0.03, AMBER, "3 %"), (0.05, RED, "5 %")]


def draw_rule(img, d, t, S):
    text(d, (CX, 290), "100 € Kaufkraft", 56, FG, prog(t, 0, 0.4), "mm", "Black")
    CH.axes(d, prog(t, 0.2, 0.5), [0, 10, 20, 30, 40, 50], [0, 50, 100], str,
            lambda v: f"{v} €", "Jahre")
    _, y50 = CH.px(0, 50)
    d.line((CH.x0, y50, CH.x1, y50), fill=fade(MUTED, prog(t, S.c(1), 0.4)), width=2)
    starts = [S.c(0) + 0.5, S.c(2), S.c(2) + 1.6]
    for (i, col, lab), st in zip(CURVES, starts):
        p = prog(t, st, 1.4, ease_in_out)
        if p <= 0:
            continue
        ys = 100 / (1 + i) ** X
        CH.line(d, X, ys, col, 7, 50 * p)
        if p >= 1:
            hx = half(i)
            pt = CH.px(hx, 50)
            dot(d, pt, 11, col)
            text(d, (pt[0], pt[1] + 34), f"{hx:.0f} J.", 30, col, 1, "mm", "Black")
            end = CH.px(50, 100 / (1 + i) ** 50)
            text(d, (end[0] + 10, end[1]), lab, 28, col, 1, "lm", "Black")
    a = prog(t, S.c(1), 0.4)
    rrect(d, (SAFE[0] + 120, 360, SAFE[2] - 120, 450), 20, fill=fade((44, 38, 20), a))
    text(d, (CX, 405), "70 ÷ Inflation = Jahre", 46, AMBER, a, "mm", "Black")


def draw_real(img, d, t, S):
    text(d, (CX, 300), "Echte Zahlen", 44, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    a = prog(t, S.c(0), 0.4)
    card(d, (SAFE[0] + 30, 380, SAFE[2] - 30, 640), a, BLUE)
    text(d, (CX, 450), "Jan 2002 → Okt 2026", 40, MUTED, a, "mm", "Bold")
    p = prog(t, S.c(0) + 1.0, 1.4, ease_in_out)
    text(d, (CX, 560), f"100 € → {eur(100 + (COST_NOW - 100) * p)}", 80, FG, a, "mm", "Black")
    b = prog(t, S.c(1), 0.4)
    card(d, (SAFE[0] + 30, 700, SAFE[2] - 30, 960), b, RED)
    text(d, (CX, 770), "Kaufkraft verloren", 40, MUTED, b, "mm", "Bold")
    text(d, (CX, 880), f"−{100 * LOSS:.0f} %", 110, RED, b, "mm", "Black")
    c = prog(t, S.c(2), 0.4)
    text(d, (CX, 1100), "2 % klingen harmlos.", 52, FG, c, "mm", "Black")
    text(d, (CX, 1180), "Über Jahrzehnte nicht.", 52, AMBER, prog(t, S.c(2) + 1.2, 0.4), "mm",
         "Black")


def scenes():
    return [
        scene("rule", [
            ("Zwei Prozent Inflation, das Ziel der EZB. Klingt wenig. Aber nach fünfunddreißig "
             "Jahren ist dein Geld nur noch die Hälfte wert.",
             "2 % Inflation, das Ziel der EZB. Klingt wenig. Aber nach 35 Jahren ist dein Geld "
             "nur noch die Hälfte wert."),
            ("Die Faustregel: siebzig geteilt durch die Inflationsrate.",
             "Die Faustregel: 70 geteilt durch die Inflationsrate."),
            ("Drei Prozent: dreiundzwanzig Jahre. Fünf Prozent: nur vierzehn.",
             "3 %: 23 Jahre. 5 %: nur 14."),
        ], draw_rule, extra=0.4),
        scene("real", [
            ("Und echt: Was zweitausendzwei hundert Euro gekostet hat, kostet heute rund "
             "hundertneunundsechzig.",
             "Und echt: Was 2002 100 € gekostet hat, kostet heute rund 169 €."),
            ("Dein Hunderter von damals hat also gut vierzig Prozent seiner Kaufkraft verloren.",
             "Dein Hunderter von damals hat also gut 40 % seiner Kaufkraft verloren."),
            "Zwei Prozent klingen harmlos. Über Jahrzehnte sind sie es nicht.",
        ], draw_real, extra=0.8),
    ]
