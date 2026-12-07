"""Short 070: Mindestlohn 14,60 € ab 1.1.2027 – ist das viel? (Format: aktuelle Zahl erklärt)
Quellen: MiLoV5 (BGBl. 2025 I Nr. 268) und frühere Mindestlohnverordnungen; VPI: vpi.csv."""
from pathlib import Path

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, RED, Chart, card, ease_in_out, fade, font,
                     prog, rrect, text, text_pop, thick_line)

# ---------------------------------------------------------------- data
# gesetzlicher Mindestlohn brutto je Zeitstunde (gültig ab)
MINDESTLOHN = [("2015-01", 8.50), ("2017-01", 8.84), ("2019-01", 9.19), ("2020-01", 9.35),
               ("2021-01", 9.50), ("2021-07", 9.60), ("2022-01", 9.82), ("2022-07", 10.45),
               ("2022-10", 12.00), ("2024-01", 12.41), ("2025-01", 12.82), ("2026-01", 13.90),
               ("2027-01", 14.60)]
_v = [l.split(",") for l in (Path(__file__).parent / "vpi.csv").read_text().splitlines()
      if l and not l.startswith(("#", "month"))]
VPI = {m: float(v) for m, v, _ in _v}
LAST = "2026-10"                      # letzter endgültiger Wert (Nov. ist eine Schätzung)
VPI_2015 = np.mean([VPI[f"2015-{k:02}"] for k in range(1, 13)])

NOW_ML, NEW_ML, ML_2015 = 13.90, 14.60, 8.50
HOURS_MONTH = 40 * 52 / 12            # Vollzeit, 40 Std./Woche
PLUS_H = NEW_ML - NOW_ML
PLUS_MONTH = PLUS_H * HOURS_MONTH
ML_GROWTH = NOW_ML / ML_2015 - 1
PRICE_GROWTH = VPI[LAST] / VPI_2015 - 1
REAL = (1 + ML_GROWTH) / (1 + PRICE_GROWTH) - 1

assert dict(MINDESTLOHN)["2026-01"] == NOW_ML and dict(MINDESTLOHN)["2027-01"] == NEW_ML
assert round(PLUS_H, 2) == 0.70                              # "siebzig Cent"
assert 115 <= PLUS_MONTH < 125                               # "rund hundertzwanzig Euro"
assert round(100 * ML_GROWTH) == 64                          # "rund vierundsechzig Prozent"
assert round(100 * PRICE_GROWTH) == 34                       # "vierunddreißig Prozent"
assert round(100 * REAL) == 22                               # "rund zweiundzwanzig Prozent"


def mx(m):
    y, mo = m.split("-")
    return int(y) + (int(mo) - 1) / 12


# index series, 2015 = 100
VX = np.array([mx(m) for m in sorted(VPI) if m <= LAST])
VY = np.array([100 * VPI[m] / VPI_2015 for m in sorted(VPI) if m <= LAST])
END = mx(LAST) + 1 / 12
SX, SY = [], []
for (m, v), nxt in zip(MINDESTLOHN, MINDESTLOHN[1:] + [(None, None)]):
    x0 = mx(m)
    x1 = mx(nxt[0]) if nxt[0] and mx(nxt[0]) <= END else END
    if x0 >= END:
        break
    SX += [x0, x1]
    SY += [100 * v / ML_2015] * 2
SX, SY = np.array(SX), np.array(SY)


def de(v, dec=2):
    return f"{v:.{dec}f}".replace(".", ",")


# ---------------------------------------------------------------- scenes
def draw_news(img, d, t, S):
    text(d, (CX, 300), "Ab 1. Januar 2027", 46, MUTED, prog(t, 0, 0.4), "mm", "Bold")
    text(d, (CX, 380), "Mindestlohn", 60, FG, prog(t, 0, 0.4), "mm", "Black")
    a = prog(t, S.c(0) + 0.3, 0.4)
    y_old = 520
    text(d, (CX, y_old), f"{de(NOW_ML)} €", 70, MUTED, a, "mm", "Bold")
    s = prog(t, S.c(0) + 1.2, 0.3)
    if s > 0:
        w = font(70, "Bold").getlength(f"{de(NOW_ML)} €") / 2 + 16
        d.line((CX - w, y_old, CX - w + 2 * w * s, y_old), fill=RED, width=8)
    text_pop(d, (CX, 680), f"{de(NEW_ML)} €", t, S.c(0) + 1.5, 170, AMBER, "mm", "Black")
    a = prog(t, S.c(1), 0.5)
    card(d, (SAFE[0] + 30, 860, SAFE[2] - 30, 1260), a, GREEN)
    text(d, (CX, 950), f"+{de(PLUS_H)} € pro Stunde", 54, GREEN, a, "mm", "Black")
    a2 = prog(t, S.c(2), 0.5)
    text(d, (CX, 1080), f"≈ +{PLUS_MONTH:.0f} € im Monat", 62, FG, a2, "mm", "Black")
    text(d, (CX, 1170), "brutto · Vollzeit 40 Std./Woche", 32, MUTED, a2, "mm", "Medium")


CH = Chart((190, 470, 800, 1180), (2015, 2027), (90, 175))


def draw_chart(img, d, t, S):
    text(d, (CX, 290), "Seit 2015", 60, FG, prog(t, 0, 0.4), "mm", "Black")
    text(d, (CX, 360), "Index, 2015 = 100", 32, MUTED, prog(t, 0, 0.4), "mm", "Medium")
    CH.axes(d, prog(t, 0, 0.6), [2015, 2019, 2023, 2027], [100, 125, 150, 175], str,
            lambda v: str(v))
    # 2015 start marker
    a = prog(t, S.c(0) + 1.0, 0.4)
    p0 = CH.px(2015, 100)
    if a > 0:
        d.ellipse((p0[0] - 12, p0[1] - 12, p0[0] + 12, p0[1] + 12), fill=fade(AMBER, a))
        text(d, (p0[0] + 20, p0[1] + 40), f"{de(ML_2015)} €", 38, AMBER, a, "lm", "Black")
    up = 2015 + (END - 2015) * prog(t, S.c(1), max(1.0, S.e(1) - S.c(1)), ease_in_out)
    if up > 2015:
        end = CH.line(d, SX, SY, AMBER, 8, up)
        if up >= END - 1e-6:
            text(d, (end[0] - 10, end[1] - 40), f"+{100 * ML_GROWTH:.0f} %", 46, AMBER, 1,
                 "rm", "Black")
            text(d, (end[0] - 10, end[1] - 92), "Mindestlohn", 30, AMBER, 1, "rm", "Bold")
    up2 = 2015 + (END - 2015) * prog(t, S.c(2), max(1.0, S.e(2) - S.c(2)), ease_in_out)
    if up2 > 2015:
        CH.line(d, VX, VY, BLUE, 8, up2)
        if up2 >= END - 1e-6:
            lx, ly = CH.px(END, 112)
            text(d, (lx, ly - 30), "Preise", 30, BLUE, 1, "rm", "Bold")
            text(d, (lx, ly + 20), f"+{100 * PRICE_GROWTH:.0f} %", 46, BLUE, 1, "rm", "Black")


def draw_real(img, d, t, S):
    text(d, (CX, 330), "Kaufkraft Mindestlohn", 50, FG, prog(t, 0, 0.4), "mm", "Black")
    text(d, (CX, 400), "2015 → Okt. 2026", 34, MUTED, prog(t, 0, 0.4), "mm", "Medium")
    a = prog(t, S.c(0), 0.5)
    text(d, (CX, 560), f"{de(1 + ML_GROWTH, 3)} ÷ {de(1 + PRICE_GROWTH, 3)}", 64, MUTED, a,
         "mm", "Bold")
    text_pop(d, (CX, 740), f"+{100 * REAL:.0f} %", t, S.c(0) + 0.8, 180, GREEN, "mm", "Black")
    a = prog(t, S.c(1), 0.5)
    rrect(d, (SAFE[0] + 30, 950, SAFE[2] - 30, 1210), 24, fill=fade((26, 35, 56), a))
    text(d, (CX, 1030), "mehr als die Inflation", 48, FG, a, "mm", "Bold")
    text(d, (CX, 1120), "weniger als +64 % klingen", 48, MUTED, prog(t, S.c(1) + 1.2, 0.5), "mm",
         "Bold")


def scenes():
    return [
        scene("news", [
            ("Ab dem ersten Januar steigt der Mindestlohn auf vierzehn Euro sechzig.",
             "Ab dem 1. Januar steigt der Mindestlohn auf 14,60 €."),
            ("Siebzig Cent mehr pro Stunde.", "70 Cent mehr pro Stunde."),
            ("In Vollzeit sind das rund hundertzwanzig Euro brutto mehr im Monat.",
             "In Vollzeit sind das rund 120 € brutto mehr im Monat."),
        ], draw_news),
        scene("chart", [
            ("Aber ist das viel? Zweitausendfünfzehn lag er bei acht Euro fünfzig.",
             "Aber ist das viel? 2015 lag er bei 8,50 €."),
            ("Seitdem ist der Mindestlohn um rund vierundsechzig Prozent gestiegen.",
             "Seitdem ist der Mindestlohn um rund 64 % gestiegen."),
            ("Die Preise im selben Zeitraum: plus vierunddreißig Prozent.",
             "Die Preise im selben Zeitraum: plus 34 %."),
        ], draw_chart, extra=0.3),
        scene("real", [
            ("Unterm Strich bleiben rund zweiundzwanzig Prozent mehr Kaufkraft.",
             "Unterm Strich bleiben rund 22 % mehr Kaufkraft."),
            "Mehr als die Inflation. Aber weniger, als die Zahl klingt.",
        ], draw_real, extra=0.8),
    ]
