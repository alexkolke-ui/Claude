"""Short 068: 100.000 € im Jahr – wie lange dauert eine Milliarde? (Format: Zahl, die man nicht glaubt)"""
from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, RED, card, clamp, ease_in_out, eur, fade, font,
                     lerp, num, prog, rrect, text, text_pop)

# ---------------------------------------------------------------- model
INCOME = 100_000                    # € pro Jahr, keine Ausgaben, keine Steuern
MIO, MRD = 1_000_000, 1_000_000_000
Y_MIO = MIO / INCOME
Y_MRD = MRD / INCOME
NOW = 2026
START = NOW - Y_MRD                 # Startjahr (astronomisch, negativ = v. Chr.)
ICE_AGE_END = -9700                 # Beginn des Holozäns, ca. 11.700 Jahre vor 2000
PYRAMIDS = -2560                    # Cheops-Pyramide, ca. 2560 v. Chr.
SEC_MIO_DAYS = MIO / 86_400
SEC_MRD_YEARS = MRD / (365.25 * 86_400)

assert Y_MIO == 10 and Y_MRD == 10_000 and MRD / MIO == 1000
assert -8000 < START < -7900                       # "vor zehntausend Jahren", ≈ 8000 v. Chr.
assert ICE_AGE_END < START < PYRAMIDS              # nach der Eiszeit, lange vor den Pyramiden
assert 11.5 < SEC_MIO_DAYS < 12                    # "knapp zwölf Tage"
assert 31.5 < SEC_MRD_YEARS < 32                   # "fast zweiunddreißig Jahre"

COLS, ROWS = 40, 25
assert COLS * ROWS == MRD / MIO
CELL = 21
GX0 = CX - COLS * CELL / 2
GY0 = 640


def bc(year):
    return f"{-year:,.0f} v. Chr.".replace(",", ".") if year < 0 else str(year)


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    text_pop(d, (CX, 430), "100.000 €", t, S.c(0), 150, GREEN, "mm", "Black")
    text_pop(d, (CX, 540), "pro Jahr", t, S.c(0) + 0.3, 56, MUTED, "mm", "Bold")
    items = ["Steuern", "Miete", "Essen"]
    for i, it in enumerate(items):
        st = S.c(1) + 0.35 * i
        a = prog(t, st, 0.4)
        y = 680 + i * 80
        text(d, (CX, y), it, 50, MUTED, a, "mm", "Bold")
        s = prog(t, st + 0.25, 0.3)
        if s > 0:
            w = font(50, "Bold").getlength(it) / 2 + 20
            d.line((CX - w, y, CX - w + 2 * w * s, y), fill=RED, width=7)
    a = prog(t, S.c(2), 0.5)
    if a > 0:
        rrect(d, (SAFE[0] + 20, 960, SAFE[2] - 20, 1260), 28, fill=fade((44, 38, 20), a),
              outline=fade(AMBER, a * 0.7), width=3)
        text(d, (CX, 1050), "1.000.000.000 €", 84, AMBER, a, "mm", "Black")
        text(d, (CX, 1170), "Wie lange?", 60, FG, prog(t, S.c(2) + 0.6, 0.4), "mm", "Bold")


def draw_million(img, d, t, S):
    p = prog(t, S.c(0), max(0.8, S.e(0) - S.c(0)), ease_in_out)
    text(d, (CX, 380), "1 Million", 80, FG, prog(t, 0, 0.4), "mm", "Black")
    yrs = Y_MIO * p
    text(d, (CX, 520), f"{yrs:.0f} Jahre",
         120, GREEN, prog(t, 0, 0.4), "mm", "Black")
    # bar
    x0, x1, y = SAFE[0] + 60, SAFE[2] - 60, 700
    rrect(d, (x0, y, x1, y + 50), 25, fill=(30, 40, 62))
    if p > 0:
        rrect(d, (x0, y, x0 + max(50, (x1 - x0) * p), y + 50), 25, fill=GREEN)
    text(d, (x0, y + 90), "0 €", 34, MUTED, 1, "lm", "Medium")
    text(d, (x1, y + 90), eur(MIO * p), 34, FG, 1, "rm", "Bold")
    # the block that will become one cell of the billion grid
    a = prog(t, S.c(1), 0.5)
    if a > 0:
        s = 150
        rrect(d, (CX - s / 2, 900, CX + s / 2, 900 + s), 14, fill=fade(GREEN, a))
        text(d, (CX, 1110), "= 1 Block", 44, MUTED, a, "mm", "Bold")


def draw_billion(img, d, t, S):
    text(d, (CX, 380), "1 Milliarde", 80, FG, 1, "mm", "Black")
    # shrink the single block into the first grid cell
    z = prog(t, 0.0, 0.7, ease_in_out)
    fill_p = prog(t, 0.6, max(1.0, S.e(0) - 0.4), lambda x: clamp(x) ** 1.6)
    n = 1 + int((COLS * ROWS - 1) * fill_p)
    yrs = n * Y_MIO
    text(d, (CX, 520), num(yrs) + " Jahre", 120, AMBER if n == COLS * ROWS else GREEN, 1,
         "mm", "Black")
    for k in range(1, n):
        r, c = divmod(k, COLS)
        x, y = GX0 + c * CELL, GY0 + r * CELL
        d.rectangle((x, y, x + CELL - 4, y + CELL - 4), fill=GREEN if k < n - 1 else FG)
    s = lerp(150, CELL - 4, z)
    x, y = lerp(CX - 75, GX0, z), lerp(900, GY0, z)
    d.rectangle((x, y, x + s, y + s), fill=AMBER)
    a = prog(t, S.c(1), 0.5)
    text(d, (CX, GY0 + ROWS * CELL + 60), "1.000 Blöcke à 10 Jahre", 44, MUTED, a, "mm", "Bold")


def draw_timeline(img, d, t, S):
    x = SAFE[0] + 240
    ys, ye = 330, 1260
    span = (START - 1800, NOW)

    def ty(year):
        return lerp(ys, ye, (year - span[0]) / (span[1] - span[0]))

    d.line((x, ys, x, ye), fill=(48, 60, 86), width=6)
    run = prog(t, S.c(0), S.e(3) - S.c(0), ease_in_out)
    cur = lerp(START, NOW, run)
    d.line((x, ty(START), x, ty(cur)), fill=GREEN, width=10)
    marks = [(ICE_AGE_END, "Ende der Eiszeit", BLUE, S.c(1)),
             (START, "Start: 1. Euro", GREEN, S.c(0)),
             (PYRAMIDS, "Pyramiden von Gizeh", AMBER, S.c(2)),
             (0, "Jahr 0", MUTED, S.c(2) + 0.8),
             (NOW, "Heute: 1 Milliarde", FG, S.c(3))]
    for yr, label, col, st in marks:
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = ty(yr)
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=fade(col, a))
        text(d, (x - 34, y), bc(yr) if yr != NOW else str(NOW), 30, MUTED, a, "rm", "Medium")
        text(d, (x + 40, y), label, 44, col, a, "lm", "Bold")
    if 0 < run < 1:
        y = ty(cur)
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=GREEN)
        text(d, (x + 40, y + 52), eur(INCOME * (cur - START)), 34, GREEN, 1, "lm", "Bold")


def draw_seconds(img, d, t, S):
    text(d, (CX, 330), "Noch ein Vergleich", 44, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    boxes = [(420, "1 Million Sekunden", f"≈ {SEC_MIO_DAYS:.1f} Tage".replace(".", ","), BLUE,
              S.c(0)),
             (790, "1 Milliarde Sekunden", f"≈ {SEC_MRD_YEARS:.1f} Jahre".replace(".", ","),
              AMBER, S.c(1))]
    for y, label, val, col, st in boxes:
        a = prog(t, st, 0.5)
        card(d, (SAFE[0] + 20, y + (1 - a) * 30, SAFE[2] - 20, y + 300 + (1 - a) * 30), a, col)
        text(d, (CX, y + 95 + (1 - a) * 30), label, 46, FG, a, "mm", "Bold")
        text(d, (CX, y + 200 + (1 - a) * 30), val, 96, col, prog(t, st + 0.5, 0.5), "mm", "Black")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 480), "Million", t, S.c(0), 90, FG, "mm", "Black")
    text_pop(d, (CX, 600), "Milliarde", t, S.c(0) + 0.4, 90, FG, "mm", "Black")
    text_pop(d, (CX, 860), "× 1.000", t, S.c(1) + 0.3, 170, AMBER, "mm", "Black")
    text(d, (CX, 1150), "Brutto, ohne Ausgaben · reine Rechnung", 30, MUTED,
         prog(t, S.c(1) + 1.0, 0.5), "mm", "Medium")


def scenes():
    return [
        scene("hook", [
            ("Du verdienst hunderttausend Euro im Jahr.", "Du verdienst 100.000 € im Jahr."),
            "Keine Steuern, keine Miete, du gibst keinen Cent aus.",
            "Wie lange brauchst du für eine Milliarde?",
        ], draw_hook),
        scene("million", [
            ("Für die erste Million: zehn Jahre.", "Für die erste Million: 10 Jahre."),
            "Klingt machbar.",
        ], draw_million),
        scene("billion", [
            ("Für eine Milliarde: zehntausend Jahre.", "Für eine Milliarde: 10.000 Jahre."),
            ("Denn eine Milliarde sind tausend Millionen.",
             "Denn eine Milliarde sind 1.000 Millionen."),
        ], draw_billion),
        scene("timeline", [
            ("Du hättest also vor zehntausend Jahren anfangen müssen.",
             "Du hättest also vor 10.000 Jahren anfangen müssen."),
            "Nicht lange nach dem Ende der letzten Eiszeit.",
            "Die Pyramiden? Gab es da noch lange nicht.",
            "Und du wärst erst heute fertig.",
        ], draw_timeline, extra=0.4),
        scene("seconds", [
            ("Noch krasser: Eine Million Sekunden sind knapp zwölf Tage.",
             "Noch krasser: 1 Million Sekunden sind knapp 12 Tage."),
            ("Eine Milliarde Sekunden sind fast zweiunddreißig Jahre.",
             "1 Milliarde Sekunden sind fast 32 Jahre."),
        ], draw_seconds),
        scene("end", [
            "Million und Milliarde klingen fast gleich.",
            ("Der Unterschied ist Faktor tausend.", "Der Unterschied ist Faktor 1.000."),
        ], draw_end, extra=0.6),
    ]
