"""Short 074: 1 Million sofort oder 1 Cent, der sich 30 Tage verdoppelt? (Format: Zahl, die man nicht glaubt)"""
from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, FG, GREEN, MUTED, RED, Chart, card, dot, ease_in_out, eur, fade, prog,
                     text, text_pop)

# ---------------------------------------------------------------- model
DAYS = 30


def day(n):                      # Betrag an Tag n (Tag 1 = 1 Cent)
    return 0.01 * 2 ** (n - 1)


MIO = 1_000_000
FIRST_MIO = next(n for n in range(1, DAYS + 1) if day(n) >= MIO)

assert round(day(10), 2) == 5.12                         # "fünf Euro zwölf"
assert 5150 < day(20) < 5250                             # "rund fünftausendzweihundert"
assert FIRST_MIO == 28 and day(27) < MIO                 # "an Tag achtundzwanzig"
assert 5_000_000 < day(30) < 5_500_000                   # "über fünf Millionen"

CH = Chart((150, 640, 880, 1240), (1, 30), (0, 5_600_000))


def mio(v):
    return "0" if v == 0 else f"{v / 1e6:.0f} Mio."


def draw_choice(img, d, t, S):
    a = prog(t, S.c(0), 0.4)
    card(d, (SAFE[0] + 20, 330, SAFE[2] - 20, 640), a, GREEN)
    text(d, (CX, 420), "A", 44, MUTED, a, "mm", "Bold")
    text(d, (CX, 530), "1.000.000 €", 100, GREEN, a, "mm", "Black")
    text(d, (CX, 600), "sofort", 36, MUTED, a, "mm", "Bold")
    b = prog(t, S.c(1), 0.4)
    card(d, (SAFE[0] + 20, 700, SAFE[2] - 20, 1110), b, AMBER)
    text(d, (CX, 790), "B", 44, MUTED, b, "mm", "Bold")
    text(d, (CX, 910), "0,01 €", 110, AMBER, b, "mm", "Black")
    text(d, (CX, 1010), "verdoppelt sich jeden Tag", 38, FG, b, "mm", "Bold")
    text(d, (CX, 1060), "30 Tage lang", 34, MUTED, b, "mm", "Bold")


def draw_growth(img, d, t, S):
    keys = [(S.c(0), 1), (S.e(0), 10), (S.c(1), 10), (S.e(1), 20), (S.c(3), 20),
            (S.e(3) - 0.3, 28), (S.c(4), 28), (S.e(4) - 0.3, 30)]
    import numpy as np
    n = float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))
    val = 0.01 * 2 ** (n - 1)
    text(d, (CX, 290), f"Tag {int(n)}", 56, MUTED, 1, "mm", "Black")
    text(d, (CX, 410), eur(val, 2 if val < 10_000 else 0), 110, AMBER if val >= MIO else FG, 1,
         "mm", "Black")
    CH.axes(d, 1, [1, 10, 20, 30], [0, 1_000_000, 5_000_000], str, mio, "Tag")
    _, y = CH.px(1, MIO)
    d.line((CH.x0, y, CH.x1, y), fill=fade(GREEN, 0.9), width=3)
    text(d, (CH.x0 + 8, y - 22), "1 Mio. sofort", 28, GREEN, 1, "lm", "Bold")
    xs = [1 + k * 0.05 for k in range(int((n - 1) / 0.05) + 1)]
    ys = [0.01 * 2 ** (x - 1) for x in xs]
    end = CH.line(d, xs, ys, AMBER, 7, n)
    if end:
        dot(d, end, 12, AMBER)
    a = prog(t, S.c(2), 0.4) * (1 - prog(t, S.c(3), 0.3))
    text(d, (CX, 540), "Falsche Wahl?", 60, RED, a, "mm", "Black")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 500), "exponentiell", t, S.c(0), 100, AMBER, "mm", "Black")
    text(d, (CX, 680), "erst langweilig,", 60, MUTED, prog(t, S.c(1), 0.4), "mm", "Bold")
    text(d, (CX, 770), "dann explosiv", 70, FG, prog(t, S.c(1) + 0.8, 0.4), "mm", "Black")


def scenes():
    return [
        scene("choice", [
            "Du hast die Wahl: eine Million Euro, sofort.",
            ("Oder einen Cent, der sich jeden Tag verdoppelt. Dreißig Tage lang.",
             "Oder 1 Cent, der sich jeden Tag verdoppelt. 30 Tage lang."),
            "Was nimmst du?",
        ], draw_choice),
        scene("growth", [
            ("Nach zehn Tagen: fünf Euro zwölf.", "Nach 10 Tagen: 5,12 €."),
            ("Nach zwanzig Tagen: rund fünftausendzweihundert Euro.",
             "Nach 20 Tagen: rund 5.200 €."),
            "Sieht nach der falschen Wahl aus.",
            ("Aber an Tag achtundzwanzig knackst du die Million.",
             "Aber an Tag 28 knackst du die Million."),
            ("Und an Tag dreißig sind es über fünf Millionen Euro.",
             "Und an Tag 30 sind es über 5 Millionen Euro."),
        ], draw_growth, extra=0.3),
        scene("end", [
            "Das ist exponentielles Wachstum.",
            "Erst langweilig, dann explosiv.",
        ], draw_end, extra=0.8),
    ]
