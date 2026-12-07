"""Short 076: Jeden Tag 1 % besser – was nach einem Jahr passiert (Format: Zahl, die man nicht glaubt / Neujahr)."""
from math import log

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, RED, Chart, dot, ease_in_out, eur, fade, prog,
                     rrect, text, text_pop)

# ---------------------------------------------------------------- model
UP = 1.01 ** 365
DOWN = 0.99 ** 365
R = 0.07                                   # Annahme: 7 % Zinsen pro Jahr
DOUBLE_YEARS = log(2) / log(1 + R)

assert 37.5 < UP < 38                      # "fast achtunddreißigmal"
assert DOWN < 0.03                         # "nicht mal drei Prozent"
assert 10 < DOUBLE_YEARS < 10.5            # "in gut zehn Jahren"

X = np.arange(0, 366)
CH = Chart((150, 560, 880, 1240), (0, 365), (0, 40))


def draw_curves(img, d, t, S):
    text(d, (CX, 300), "Jeden Tag", 48, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    text(d, (CX, 380), "1 % besser", 90, GREEN, prog(t, S.c(0), 0.4), "mm", "Black")
    text(d, (CX, 470), "1 % schlechter", 60, RED, prog(t, S.c(2), 0.4), "mm", "Black")
    CH.axes(d, prog(t, 0.2, 0.5), [0, 100, 200, 300, 365], [0, 10, 20, 30, 40], str,
            lambda v: f"{v}×", "Tage")
    up = 365 * prog(t, S.c(1) - 0.3, max(1.0, S.e(1) - S.c(1)), ease_in_out)
    if up > 0:
        end = CH.line(d, X, 1.01 ** X, GREEN, 8, up)
        dot(d, end, 12, GREEN)
        if up >= 365:
            text(d, (end[0] - 16, end[1] + 10), f"{UP:.1f}×".replace(".", ","), 56, GREEN, 1,
                 "rt", "Black")
    dn = 365 * prog(t, S.c(2) + 0.6, max(1.0, S.e(2) - S.c(2) - 0.6), ease_in_out)
    if dn > 0:
        end = CH.line(d, X, 0.99 ** X, RED, 8, dn)
        dot(d, end, 12, RED)
        if dn >= 365:
            text(d, (end[0] - 16, end[1] - 20), f"{DOWN:.2f}×".replace(".", ","), 48, RED, 1,
                 "rb", "Black")


def draw_money(img, d, t, S):
    text_pop(d, (CX, 320), "Beim Geld:", t, S.c(0), 56, MUTED, "mm", "Bold")
    text_pop(d, (CX, 410), "Zinseszins", t, S.c(0) + 0.3, 90, AMBER, "mm", "Black")
    a = prog(t, S.c(1), 0.4)
    x0, x1 = SAFE[0] + 60, SAFE[2] - 60
    base = 1150
    for i, (lab, v) in enumerate((("heute", 1.0), (f"in {DOUBLE_YEARS:.0f} Jahren", 2.0))):
        p = 1.0 if i == 0 else prog(t, S.c(1) + 0.8, 1.2, ease_in_out)
        w = (x1 - x0 - 60) / 2
        bx = x0 + i * (w + 60)
        h = 220 * (1 + (v - 1) * p)
        rrect(d, (bx, base - h, bx + w, base), 16, fill=fade(GREEN if i else BLUE, a))
        text(d, (bx + w / 2, base - h - 40), f"{1 + (v - 1) * p:.1f}×".replace(".", ","), 52,
             FG, a, "mm", "Black")
        text(d, (bx + w / 2, base + 40), lab, 36, MUTED, a, "mm", "Bold")
    text(d, (CX, 600), "7 % pro Jahr (Annahme)", 36, MUTED, a, "mm", "Bold")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 520), "Klein anfangen.", t, S.c(0), 80, FG, "mm", "Black")
    text_pop(d, (CX, 640), "Dranbleiben.", t, S.c(0) + 0.8, 80, GREEN, "mm", "Black")
    text_pop(d, (CX, 860), "Frohes neues Jahr!", t, S.c(1), 70, AMBER, "mm", "Black")


def scenes():
    return [
        scene("curves", [
            ("Jeden Tag ein Prozent besser. Klingt nach wenig.",
             "Jeden Tag 1 % besser. Klingt nach wenig."),
            ("Nach einem Jahr bist du fast achtunddreißigmal so gut.",
             "Nach einem Jahr bist du fast 38-mal so gut."),
            ("Jeden Tag ein Prozent schlechter? Dann bleiben nicht mal drei Prozent übrig.",
             "Jeden Tag 1 % schlechter? Dann bleiben nicht mal 3 % übrig."),
            "Der Grund: Jeder Tag baut auf dem vorherigen auf.",
        ], draw_curves, extra=0.3),
        scene("money", [
            "Beim Geld heißt das Zinseszins.",
            ("Bei sieben Prozent pro Jahr verdoppelt sich Geld in gut zehn Jahren.",
             "Bei 7 % pro Jahr verdoppelt sich Geld in gut 10 Jahren."),
        ], draw_money, extra=0.3),
        scene("end", [
            "Klein anfangen, aber dranbleiben.",
            "Frohes neues Jahr!",
        ], draw_end, extra=0.8),
    ]
