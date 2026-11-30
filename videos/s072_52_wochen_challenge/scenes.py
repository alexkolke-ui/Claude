"""Short 072: Die 52-Wochen-Challenge nachgerechnet (Format: Zahl, die man nicht glaubt / Neujahr)."""
from lib.shortkit import SIZE, CX, SAFE, _word_times, scene
from lib.gfx import (AMBER, FG, GREEN, MUTED, clamp, ease_in_out, eur, fade, lerp, mix, num, prog, rrect,
                     text, text_pop)

# ---------------------------------------------------------------- model
WEEKS = 52
RATES = list(range(1, WEEKS + 1))            # Woche k: k Euro
TOTAL = sum(RATES)
LAST10 = sum(RATES[-10:])
SHARE_LAST10 = LAST10 / TOTAL
REVERSED = list(reversed(RATES))
PER_MONTH = TOTAL / 12

assert TOTAL == 1378 == WEEKS * (WEEKS + 1) // 2          # "tausenddreihundertachtundsiebzig"
assert LAST10 == 475 and SHARE_LAST10 > 1 / 3            # "vierhundertfünfundsiebzig", > ein Drittel
assert sum(REVERSED) == TOTAL and sum(REVERSED[-10:]) == 55   # umgedreht: letzte 10 Wochen 55 €
assert round(PER_MONTH) == 115

# chart geometry
X0, X1 = SAFE[0] + 20, SAFE[2] - 20
BASE = 1230
HMAX = 560
STEP = (X1 - X0) / WEEKS
BWID = STEP - 3


def bar(d, k, h_eur, col):
    x = X0 + k * STEP
    h = HMAX * h_eur / WEEKS
    if h > 0.5:
        d.rectangle((x, BASE - h, x + BWID, BASE), fill=col)


def axis(d, a):
    d.line((X0, BASE + 4, X1, BASE + 4), fill=fade((70, 82, 108), a), width=3)
    text(d, (X0, BASE + 40), "Januar", 30, MUTED, a, "lm", "Medium")
    text(d, (X1, BASE + 40), "Dezember", 30, MUTED, a, "rm", "Medium")


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    text_pop(d, (CX, 330), "Neujahrsvorsatz", t, 0.0, 44, MUTED, "mm", "Bold")
    text_pop(d, (CX, 420), "52-Wochen-Challenge", t, S.c(0) + 0.6, 76, AMBER, "mm", "Black")
    axis(d, prog(t, S.c(1), 0.4))
    # first three weeks appear with the narration, then the rest fills up
    words = S.captions[1].split()
    times = _word_times(words, S.c(1), S.e(1))          # same timing as the captions
    starts = [tt for w, tt in zip(words, times) if w == "Woche"]
    n = sum(t >= st for st in starts)
    if t >= S.c(2):
        n = max(n, int(3 + (WEEKS - 3) * prog(t, S.c(2), max(0.8, S.e(2) - S.c(2)), clamp)))
    for k in range(n):
        bar(d, k, RATES[k], GREEN)
    if n > 0:   # big counter while the weeks add up, replaced by the question
        q = 1 - prog(t, S.c(3), 0.3)
        text(d, (CX, 590), f"Woche {n}: {RATES[n - 1]} €", 80, GREEN, q, "mm", "Black")
    if n >= WEEKS:
        x = X0 + (WEEKS - 1) * STEP + BWID / 2
        text(d, (x, BASE - HMAX - 30), "52 €", 34, FG, prog(t, S.e(2) - 0.3, 0.3), "rm", "Black")
    a = prog(t, S.c(3) + 0.3, 0.4)
    text(d, (CX, 590), "Summe?", 100, FG, a, "mm", "Black")


def draw_result(img, d, t, S):
    axis(d, 1)
    for k in range(WEEKS):
        bar(d, k, RATES[k], GREEN)
    p = prog(t, S.c(0), max(0.8, S.e(0) - S.c(0)), ease_in_out)
    text(d, (CX, 360), "Am Jahresende", 44, MUTED, 1, "mm", "Bold")
    text(d, (CX, 470), eur(TOTAL * p), 130, AMBER, 1, "mm", "Black")
    a = prog(t, S.c(1), 0.5)
    rrect(d, (SAFE[0] + 80, 560, SAFE[2] - 80, 650), 18, fill=fade((26, 35, 56), a))
    text(d, (CX, 605), "52 × 53 ÷ 2 = 1.378", 50, FG, a, "mm", "Bold")


def draw_problem(img, d, t, S):
    axis(d, 1)
    a = prog(t, S.c(0), 0.5)
    rev = prog(t, S.c(2) + 0.4, 1.4, ease_in_out)
    for k in range(WEEKS):
        h = lerp(RATES[k], REVERSED[k], rev)
        col = mix(GREEN, AMBER, a * (1 - rev)) if k >= WEEKS - 10 else GREEN
        bar(d, k, h, col)
    if a > 0 and rev < 1:
        x0 = X0 + (WEEKS - 10) * STEP
        top = BASE - HMAX - 50
        d.line((x0, top, X1, top), fill=fade(AMBER, a * (1 - rev)), width=4)
        text(d, (X1, top - 40), "475 €", 50, AMBER, a * (1 - rev), "rm", "Black")
        text(d, (X1, top - 95), "letzte 10 Wochen", 30, AMBER, a * (1 - rev), "rm", "Bold")
    text(d, (CX, 380), "35 % der Summe", 64, FG,
         prog(t, S.c(1), 0.4) * (1 - prog(t, S.c(2), 0.3)), "mm", "Black")
    text(d, (CX, 455), "kurz vor Weihnachten", 44, MUTED,
         prog(t, S.c(1) + 0.5, 0.4) * (1 - prog(t, S.c(2), 0.3)), "mm", "Bold")
    b = prog(t, S.c(2) + 0.35, 0.4)
    text(d, (CX, 380), "Umgedreht:", 56, FG, b, "mm", "Black")
    text(d, (CX, 455), "52 € zuerst", 56, GREEN, b, "mm", "Black")


def draw_end(img, d, t, S):
    for k in range(WEEKS):
        bar(d, k, REVERSED[k], GREEN)
    axis(d, 1)
    text(d, (CX, 360), "Gleiche Summe: 1.378 €", 56, FG, prog(t, S.c(0), 0.4), "mm", "Black")
    text(d, (CX, 440), "Dezember: entspannt", 50, GREEN, prog(t, S.c(0) + 0.8, 0.4), "mm",
         "Black")
    text(d, (CX, 520), f"Ø {num(PER_MONTH)} € im Monat", 40, MUTED, prog(t, S.c(1), 0.4), "mm",
         "Bold")


def scenes():
    return [
        scene("hook", [
            ("Der Spar-Vorsatz fürs neue Jahr: die zweiundfünfzig-Wochen-Challenge.",
             "Der Spar-Vorsatz fürs neue Jahr: die 52-Wochen-Challenge."),
            ("Woche eins: ein Euro. Woche zwei: zwei Euro. Woche drei: drei Euro.",
             "Woche 1: 1 €. Woche 2: 2 €. Woche 3: 3 €."),
            ("Und so weiter, bis Woche zweiundfünfzig.", "Und so weiter, bis Woche 52."),
            "Wie viel hast du am Ende?",
        ], draw_hook),
        scene("result", [
            ("Tausenddreihundertachtundsiebzig Euro.", "1.378 €."),
            ("Der Trick: zweiundfünfzig mal dreiundfünfzig, geteilt durch zwei.",
             "Der Trick: 52 × 53 ÷ 2."),
        ], draw_result),
        scene("problem", [
            ("Aber: Die letzten zehn Wochen bringen allein vierhundertfünfundsiebzig Euro.",
             "Aber: Die letzten 10 Wochen bringen allein 475 €."),
            "Mehr als ein Drittel, und das ausgerechnet kurz vor Weihnachten.",
            ("Deshalb: Dreh sie um. Fang mit zweiundfünfzig Euro an, solange die Motivation "
             "noch groß ist.",
             "Deshalb: Dreh sie um. Fang mit 52 € an, solange die Motivation noch groß ist."),
        ], draw_problem, extra=0.3),
        scene("end", [
            "Gleiche Summe, aber der Dezember wird entspannt.",
            ("Im Schnitt sind das rund hundertfünfzehn Euro im Monat.",
             "Im Schnitt sind das rund 115 € im Monat."),
        ], draw_end, extra=0.8),
    ]
