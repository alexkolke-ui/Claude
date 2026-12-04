"""Short 075: Lotto 6 aus 49 – wie unwahrscheinlich ist der Jackpot? (Format: Zahl, die man nicht glaubt)"""
from math import comb

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, card, ease_in_out, fade, lerp, num, prog,
                     rrect, text, text_pop)

# ---------------------------------------------------------------- model
COMBOS = comb(49, 6) * 10                 # 6 Richtige + Superzahl (0–9)
DRAWS_PER_YEAR = 2 * 52                   # Mittwoch + Samstag
YEARS_WAIT = COMBOS / DRAWS_PER_YEAR      # Erwartungswert der Wartezeit (geometrisch: 1/p)
SEC_YEAR = 365.25 * 86_400
YEARS_ALL_TIPS = COMBOS / SEC_YEAR        # 1 Tipp pro Sekunde
HOMO_SAPIENS = 300_000                    # Jahre, gängige Schätzung (Funde von Jebel Irhoud)

assert COMBOS == 139_838_160 and 135e6 < COMBOS < 140e6     # "knapp hundertvierzig Millionen"
assert 4.3 < YEARS_ALL_TIPS < 4.5                           # "fast viereinhalb Jahre"
assert round(YEARS_WAIT / 1e6, 1) == 1.3                    # "rund eins Komma drei Millionen"
assert YEARS_WAIT > 4 * HOMO_SAPIENS


def draw_odds(img, d, t, S):
    text_pop(d, (CX, 330), "6 aus 49", t, S.c(0), 90, FG, "mm", "Black")
    text_pop(d, (CX, 430), "+ Superzahl", t, S.c(0) + 0.8, 56, MUTED, "mm", "Bold")
    a = prog(t, S.c(1), 0.4)
    rrect(d, (SAFE[0] + 20, 540, SAFE[2] - 20, 800), 26, fill=fade((44, 38, 20), a),
          outline=fade(AMBER, 0.7 * a), width=3)
    text(d, (CX, 610), "Chance auf den Jackpot", 38, MUTED, a, "mm", "Bold")
    text(d, (CX, 710), f"1 : {num(COMBOS)}", 84, AMBER, a, "mm", "Black")
    b = prog(t, S.c(1) + 1.5, 0.5)
    text(d, (CX, 880), "(49 über 6) × 10", 40, MUTED, b, "mm", "Bold")


def draw_tips(img, d, t, S):
    text(d, (CX, 330), "1 Tipp pro Sekunde", 56, FG, prog(t, S.c(0), 0.4), "mm", "Black")
    text(d, (CX, 400), "Tag und Nacht, ohne Pause", 36, MUTED, prog(t, S.c(0) + 0.5, 0.4), "mm",
         "Bold")
    p = prog(t, S.c(0) + 1.2, max(1.0, S.e(0) - S.c(0) - 1.4), ease_in_out)
    x0, x1, y = SAFE[0] + 40, SAFE[2] - 40, 620
    rrect(d, (x0, y, x1, y + 56), 28, fill=(30, 40, 62))
    if p > 0:
        rrect(d, (x0, y, x0 + max(56, (x1 - x0) * p), y + 56), 28, fill=BLUE)
    text(d, (CX, 760), f"{YEARS_ALL_TIPS * p:.1f} Jahre".replace(".", ","), 110, BLUE, 1, "mm",
         "Black")
    text(d, (CX, 880), "bis du jeden Tipp einmal hast", 38, MUTED, prog(t, S.e(0) - 0.5, 0.4),
         "mm", "Bold")


def draw_wait(img, d, t, S):
    text(d, (CX, 330), "2× pro Woche 1 Tipp", 52, FG, prog(t, 0, 0.4), "mm", "Black")
    text(d, (CX, 400), "Wartezeit im Schnitt", 36, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    bars = [(YEARS_WAIT, "Jackpot", AMBER, S.c(0) + 0.5,
             "≈ " + f"{YEARS_WAIT / 1e6:.1f}".replace(".", ",") + " Mio. Jahre"),
            (HOMO_SAPIENS, "Homo sapiens", GREEN, S.c(1), "≈ 300.000 Jahre")]
    x0, wmax = SAFE[0] + 40, SAFE[2] - SAFE[0] - 80
    for i, (v, label, col, st, val) in enumerate(bars):
        y = 540 + i * 260
        p = prog(t, st, 1.0, ease_in_out)
        a = prog(t, st, 0.3)
        text(d, (x0, y), label, 40, FG, a, "lm", "Bold")
        rrect(d, (x0, y + 40, x0 + max(10, wmax * v / YEARS_WAIT * p), y + 120), 14,
              fill=fade(col, a))
        text(d, (x0, y + 170), val, 44, col, a, "lm", "Black")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 600), "Viel Glück", t, S.c(0), 110, AMBER, "mm", "Black")
    text_pop(d, (CX, 730), "trotzdem!", t, S.c(0) + 0.4, 110, FG, "mm", "Black")
    text(d, (CX, 950), "Reine Wahrscheinlichkeitsrechnung", 30, MUTED, prog(t, 0.3, 0.5), "mm",
         "Medium")


def scenes():
    return [
        scene("odds", [
            ("Lotto: sechs aus neunundvierzig, mit Superzahl.",
             "Lotto: 6 aus 49, mit Superzahl."),
            ("Deine Chance auf den Jackpot: eins zu knapp hundertvierzig Millionen.",
             "Deine Chance auf den Jackpot: 1 zu knapp 140 Millionen."),
        ], draw_odds),
        scene("tips", [
            ("Wenn du jede Sekunde einen Tipp ausfüllst, Tag und Nacht, brauchst du fast "
             "viereinhalb Jahre für alle Kombinationen.",
             "Wenn du jede Sekunde einen Tipp ausfüllst, Tag und Nacht, brauchst du fast "
             "4,5 Jahre für alle Kombinationen."),
        ], draw_tips, extra=0.3),
        scene("wait", [
            ("Und wer zweimal pro Woche einen Tipp spielt, wartet im Schnitt rund eins Komma "
             "drei Millionen Jahre.",
             "Und wer zweimal pro Woche einen Tipp spielt, wartet im Schnitt rund "
             "1,3 Millionen Jahre."),
            ("Den modernen Menschen gibt es erst seit rund dreihunderttausend Jahren.",
             "Den modernen Menschen gibt es erst seit rund 300.000 Jahren."),
        ], draw_wait, extra=0.3),
        scene("end", ["Viel Glück trotzdem!"], draw_end, extra=0.8),
    ]
