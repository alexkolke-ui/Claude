"""Short 083: Was bekommst du heute für 1 €? Wechselkurse seit 2002 (Ranking + Lira, echte Daten).
Daten: exr.csv (EZB-Referenzkurse, Monatsdurchschnitte Jan 2002 und Okt 2026)."""
from pathlib import Path

from lib import rank
from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, FG, GREEN, MUTED, RED, card, ease_in_out, fade, prog, rrect, text,
                     text_pop)

_rows = [l.split(";") for l in (Path(__file__).parent / "exr.csv").read_text().splitlines()
         if l and not l.startswith(("#", "currency;"))]
RATE = {c: (float(a), float(b)) for c, a, b in _rows}
CHG = {c: 100 * (b / a - 1) for c, (a, b) in RATE.items()}

NAMES = {"JPY": "Yen", "HUF": "Forint", "GBP": "Pfund", "NOK": "Norw. Krone", "USD": "Dollar",
         "PLN": "Złoty", "SEK": "Schw. Krone", "THB": "Baht", "CZK": "Tsch. Krone",
         "CHF": "Franken"}
ITEMS = sorted(((c, n, CHG[c]) for c, n in NAMES.items()), key=lambda it: -it[2])
TRY0, TRY1 = RATE["TRY"]

assert all(abs(CHG[c] - 50) < 2 for c in ("JPY", "HUF"))                 # "rund fünfzig Prozent"
assert round(CHG["GBP"]) == 37 and round(CHG["USD"]) == 27
assert round(CHG["CHF"]) == -37 and ITEMS[-1][0] == "CHF"                  # "siebenunddreißig verloren"
assert round(TRY0, 1) == 1.2 and TRY1 > 55                                 # "eins Komma zwei", "über 55"


def color(key, v):
    return GREEN if v > 0 else RED


def fmt(v):
    return f"+{v:.0f} %" if v >= 0 else f"−{abs(v):.0f} %"


def draw_rank(img, d, t, S):
    a0 = prog(t, 0, 0.4)
    text(d, (CX, 270), "Was gibt's für 1 €?", 62, FG, a0, "mm", "Black")
    text(d, (CX, 350), "Jan 2002 → Okt 2026", 40, AMBER, a0, "mm", "Bold")
    rv = {"JPY": S.c(1), "HUF": S.c(1) + 0.6, "GBP": S.c(2), "USD": S.c(2) + 0.8,
          "NOK": S.c(2) + 1.4, "PLN": S.c(2) + 1.8, "SEK": S.c(2) + 2.2, "THB": S.c(3),
          "CZK": S.c(3) + 0.5, "CHF": S.c(3) + 1.0}
    rank.draw(d, t, ITEMS, rv, top=470, row=86, bh=60, zx=500, scale=4.5, lx=310,
              color=color, fmt=fmt)
    text(d, (CX, 1370), "mehr Fremdwährung je Euro = grün", 26, MUTED, prog(t, S.c(1), 0.4),
         "mm", "Medium")


def draw_lira(img, d, t, S):
    text_pop(d, (CX, 330), "Türkische Lira", t, 0, 70, FG, "mm", "Black")
    a = prog(t, S.c(0) + 1.0, 0.4)
    card(d, (SAFE[0] + 30, 430, SAFE[2] - 30, 640), a, MUTED)
    text(d, (CX, 490), "2002", 40, MUTED, a, "mm", "Bold")
    text(d, (CX, 575), f"1 € = {TRY0:.2f} Lira".replace(".", ","), 70, FG, a, "mm", "Black")
    b = prog(t, S.c(0) + 2.6, 0.4)
    card(d, (SAFE[0] + 30, 690, SAFE[2] - 30, 900), b, AMBER)
    text(d, (CX, 750), "Okt 2026", 40, MUTED, b, "mm", "Bold")
    text(d, (CX, 835), f"1 € = {TRY1:.2f} Lira".replace(".", ","), 70, AMBER, b, "mm", "Black")
    c = prog(t, S.c(1), 0.4)
    rrect(d, (SAFE[0] + 30, 980, SAFE[2] - 30, 1200), 22, fill=fade((26, 35, 56), c))
    text(d, (CX, 1050), "Wechselkurs ≠ Urlaubskosten", 44, FG, c, "mm", "Black")
    text(d, (CX, 1130), "auch die Preise vor Ort ändern sich", 34, MUTED, c, "mm", "Bold")


def scenes():
    return [
        scene("rank", [
            ("Was bekommst du heute für einen Euro, verglichen mit zweitausendzwei?",
             "Was bekommst du heute für 1 €, verglichen mit 2002?"),
            ("Rund fünfzig Prozent mehr Yen und mehr Forint.",
             "Rund 50 % mehr Yen und mehr Forint."),
            ("Beim Pfund plus siebenunddreißig, beim Dollar plus siebenundzwanzig Prozent.",
             "Beim Pfund +37 %, beim Dollar +27 %."),
            ("Aber gegenüber dem Schweizer Franken hat der Euro siebenunddreißig Prozent "
             "verloren.",
             "Aber gegenüber dem Schweizer Franken hat der Euro 37 % verloren."),
        ], draw_rank, extra=0.5),
        scene("lira", [
            ("Und die Türkische Lira? Zweitausendzwei gab es eins Komma zwei Lira für einen "
             "Euro. Heute über fünfundfünfzig.",
             "Und die Türkische Lira? 2002 gab es 1,2 Lira für 1 €. Heute über 55."),
            ("Aber Vorsicht: Der Wechselkurs allein sagt nicht, wie teuer der Urlaub ist. "
             "Auch die Preise vor Ort ändern sich.",
             "Aber Vorsicht: Der Wechselkurs allein sagt nicht, wie teuer der Urlaub ist. "
             "Auch die Preise vor Ort ändern sich."),
        ], draw_lira, extra=0.8),
    ]
