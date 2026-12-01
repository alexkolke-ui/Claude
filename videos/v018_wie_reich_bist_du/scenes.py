"""Video 018: Wie reich bist du im Vergleich? Das Vermögen der deutschen Haushalte nach Zehnteln.
Daten: dwa_de.csv (EZB Distributional Wealth Accounts, experimentelle Statistik, Stand 2. Quartal 2026);
Inflation: ../s070_mindestlohn_2027/vpi.csv (VPI Destatis via Bundesbank)."""
from pathlib import Path

import numpy as np

from lib.engine import Scene
from lib.gfx import (AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, Chart, card, dot, ease_in_out, eur, fade,
                     prog, rrect, text, text_pop)
from lib.longform import fazit, footer, numbered, outro, title

# ---------------------------------------------------------------- data
_here = Path(__file__).parent
D = {}
for line in (_here / "dwa_de.csv").read_text().splitlines():
    if line and not line.startswith(("#", "period;")):
        p, g, u, v = line.split(";")
        D[(p, g, u)] = float(v)
P = "2026-Q2"
QS = sorted({k[0] for k in D})


def nh(g, p=P):                      # € je Haushalt (Gruppendurchschnitt)
    return D[(p, g, "EUR_R_NH")] * 1000


def thr(g, p=P):                     # Untergrenze der Gruppe, € je Haushalt
    return D[(p, g, "EUR_T")] * 1000


def share(g, p=P):
    return D[(p, g, "EUR")] / D[(p, "_Z", "EUR")]


MEDIAN, AVG = thr("D6"), nh("_Z")
LADDER = [(20, thr("Q2")), (40, thr("Q3")), (50, thr("D6")), (60, thr("D7")), (70, thr("D8")), (80, thr("D9")),
          (90, thr("D10"))]
TOP10, B50 = share("D10"), share("B50")
Q1 = nh("Q1")
OWN, TEN = nh("HSO"), nh("HST")
STATUS = [("Selbstständige", nh("WSS"), VIOLET), ("Rentner", nh("WSR"), BLUE), ("Angestellte", nh("WSE"), GREEN),
          ("Arbeitslose", nh("WSU"), RED)]
MED15 = thr("D6", "2015-Q2")
GROWTH = MEDIAN / MED15 - 1

_v = {}
for l in (_here.parent / "s070_mindestlohn_2027" / "vpi.csv").read_text().splitlines():
    if l[:2] == "20":
        m, x, _ = l.split(",", 2)
        _v[m] = float(x)
PRICES = np.mean([_v[f"2026-0{m}"] for m in (4, 5, 6)]) / np.mean([_v[f"2015-0{m}"] for m in (4, 5, 6)]) - 1
REAL = (1 + GROWTH) / (1 + PRICES) - 1

# Beispiele
LENA = 25_000                                    # Mieterin, Erspartes, keine Schulden
KRUEGER = 450_000 - 200_000 + 30_000             # Haus − Kredit + Erspartes
HAUS = 450_000                                   # abbezahltes Haus


def rank(x):
    """(untere Grenze %, obere Grenze %) der Gruppe, in die x fällt."""
    lo = 0
    for pct, t in LADDER:
        if x >= t:
            lo = pct
    hi = next((pct for pct, t in LADDER if x < t), 100)
    return lo, hi


# Zusammensetzung je Haushalt (Tsd. €) und Länder-Mediane
C = {}
for line in (_here / "dwa_zusammensetzung.csv").read_text().splitlines():
    if line and not line.startswith(("#", "group;")):
        g, side, ins, v = line.split(";")
        C[(g, ins)] = float(v)


def comp(g):
    return {"Immobilien": C[(g, "NUN")], "Bankguthaben": C[(g, "F2M")],
            "Aktien & Fonds": C[(g, "F51M")] + C[(g, "F52")] + C[(g, "F3")],
            "Versicherungen": C[(g, "F61")] + C[(g, "F62")], "Betriebe": C[(g, "NUB")],
            "Schulden": C[(g, "F4B")] + C[(g, "F4X")]}


CB50, CD6, CD10 = comp("B50"), comp("D6"), comp("D10")
LAND = {l.split(";")[0]: float(l.split(";")[1]) * 1000
        for l in (_here / "dwa_median_laender.csv").read_text().splitlines()
        if l and not l.startswith(("#", "country;"))}
LAND_NAMES = {"BE": "Belgien", "NL": "Niederlande", "ES": "Spanien", "IT": "Italien", "FR": "Frankreich",
              "AT": "Österreich", "DE": "Deutschland"}

# Sparen bis zum Median: 200 €/Monat, 0 % bzw. 2 % Zins (Annahme, monatlich)
import math
SPAR = 200
Y0 = MEDIAN / (12 * SPAR)
Y2 = math.log(1 + MEDIAN * (0.02 / 12) / SPAR) / math.log(1 + 0.02 / 12) / 12

# Every number spoken in the narration is checked here.
assert P == QS[-1] and QS[0] == "2015-Q1"
assert round(MEDIAN, -3) == 131_000 and round(AVG, -3) == 488_000
assert round(thr("Q2"), -3) == 4_000 and round(thr("Q3"), -3) == 53_000 and round(thr("D7"), -3) == 253_000
assert round(thr("D8"), -3) == 433_000 and round(thr("D9"), -3) == 633_000 and 1.0e6 < thr("D10") < 1.1e6
assert 0.59 < TOP10 < 0.60 and 0.02 < B50 < 0.025 and round(Q1, -3) == -13_000
assert 0.98e6 < OWN < 1.0e6 and round(TEN, -3) == 126_000 and 7.5 < OWN / TEN < 8
assert round(nh("WSS"), -4) == 1_260_000 and round(nh("WSR"), -3) == 457_000
assert round(nh("WSE"), -3) == 333_000 and round(nh("WSU"), -3) == 29_000
assert round(MED15, -3) == 67_000 and 0.9 < GROWTH < 1.0 and round(PRICES * 100) == 32 and round(REAL * 100) == 49
assert rank(LENA) == (20, 40) and KRUEGER == 280_000 and rank(KRUEGER) == (60, 70) and rank(HAUS) == (70, 80)

assert round(CB50["Bankguthaben"]) == 18 and round(CB50["Immobilien"]) == 15
assert round(CD6["Immobilien"]) == 165 and CD6["Immobilien"] > sum(v for k_, v in CD6.items() if k_ not in ("Immobilien", "Schulden"))
assert round(CD10["Aktien & Fonds"]) == 729 and round(CD10["Immobilien"] / 1000, 1) == 1.5
assert sorted(LAND, key=LAND.get, reverse=True) == ["BE", "NL", "ES", "IT", "FR", "AT", "DE"]
assert round(LAND["ES"], -3) == 239_000 and round(LAND["IT"], -3) == 182_000 and round(LAND["FR"], -3) == 178_000
assert round(LAND["BE"], -3) == 301_000 and round(LAND["AT"], -3) == 141_000
assert 54 < Y0 < 55 and 36.5 < Y2 < 37

SRC = "EZB Distributional Wealth Accounts (experimentelle Statistik), Deutschland, 2. Quartal 2026 · je Haushalt"


def k(v):
    return f"{v / 1e6:.2f}".replace(".", ",") + " Mio. €" if abs(v) >= 1e6 else eur(v)


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    text_pop(d, (W / 2, 170), "Wie reich bist du im Vergleich?", t, S.c(0), 64, FG, "mm", "Black")
    for i, (ci, lab, val, sub, col) in enumerate(((1, "reichere Hälfte ab", k(MEDIAN), "Nettovermögen je Haushalt", BLUE),
                                                  (2, "obere 10 % ab", k(thr("D10")), "Nettovermögen je Haushalt",
                                                   AMBER))):
        a = prog(t, S.c(ci), 0.6)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 290, x0 + 600, 610), a, col)
        text(d, (x0 + 300, 350), lab, 36, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 460), val, 76, col, a, "mm", "Black")
        text(d, (x0 + 300, 550), sub, 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.6)
    if a > 0:
        rrect(d, (300, 700, 1620, 800), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 750), "Mit offiziellen Daten der EZB nachgerechnet", 38, AMBER, a, "mm", "Black")
    footer(d, prog(t, S.c(1), 0.6), SRC)


def draw_was(img, d, t, S):
    title(d, t, "Was zählt als Vermögen?", S.c(0), "Nettovermögen = alles, was du besitzt, minus Schulden")
    plus = [("Immobilien (auch selbst bewohnt)", S.c(1)), ("Konten, Wertpapiere, Fonds", S.c(1) + 0.8),
            ("Lebensversicherungen, Betriebsrenten", S.c(1) + 1.6), ("Betriebsvermögen", S.c(1) + 2.4)]
    for i, (s, st) in enumerate(plus):
        a = prog(t, st, 0.4)
        card(d, (250, 240 + i * 120, 1000, 340 + i * 120), a, GREEN)
        text(d, (290, 290 + i * 120), "+  " + s, 34, FG, a, "lm", "Bold")
    a = prog(t, S.c(2), 0.4)
    card(d, (1080, 240, 1670, 340), a, RED)
    text(d, (1120, 290), "−  Kredite und andere Schulden", 34, FG, a, "lm", "Bold")
    a = prog(t, S.c(3), 0.4)
    card(d, (1080, 380, 1670, 580), a, GRAY)
    text(d, (1120, 440), "nicht enthalten:", 30, MUTED, a, "lm", "SemiBold")
    text(d, (1120, 500), "Ansprüche an die", 34, FG, a, "lm", "Bold")
    text(d, (1120, 545), "gesetzliche Rente", 34, FG, a, "lm", "Bold")
    a = prog(t, S.c(4), 0.4)
    text(d, (250, 800), "Gezählt wird je Haushalt – nicht je Person.", 38, AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_schnitt(img, d, t, S):
    title(d, t, "Der Durchschnitt täuscht", S.c(0), "Nettovermögen je Haushalt")
    for i, (ci, lab, v, col, sub) in enumerate(((1, "Durchschnitt", AVG, GRAY, "von sehr Reichen hochgezogen"),
                                                (2, "Median", MEDIAN, BLUE, "der Wert in der Mitte"))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        y = 280 + i * 230
        p = prog(t, S.c(ci) + 0.2, 1.0, ease_in_out)
        text(d, (250, y), lab, 40, FG, a, "lm", "Black")
        text(d, (250, y + 50), sub, 28, MUTED, a, "lm", "Medium")
        rrect(d, (760, y - 30, 760 + 820 * v / AVG * p, y + 60), 12, fill=fade(col, a))
        text(d, (760 + 820 * v / AVG * p + 20, y + 15), k(v), 44, col, a, "lm", "Black")
    a = prog(t, S.c(3), 0.5)
    text(d, (250, 820), "Für den Vergleich zählt der Median.", 40, AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_leiter(img, d, t, S):
    title(d, t, "Die Vermögensleiter: Ab wann gehörst du dazu?", S.c(0), "Untergrenze je Haushalt, Nettovermögen")
    x0, x1, y0, row = 520, 1580, 250, 90
    vmax = thr("D10")
    starts = [S.c(1), S.c(1) + 1.2, S.c(2), S.c(3), S.c(3) + 1.5, S.c(4), S.c(5)]
    for i, ((pct, v), st) in enumerate(zip(LADDER, starts)):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = y0 + i * row
        col = AMBER if pct in (50, 90) else BLUE
        text(d, (480, y + 30), f"reicher als {pct} %", 32, FG, a, "rm", "Bold")
        w = (x1 - x0) * v / vmax * prog(t, st, 0.8, ease_in_out)
        rrect(d, (x0, y + 5, x0 + max(8, w), y + 55), 10, fill=fade(col, a))
        text(d, (x0 + w + 16, y + 30), "ab " + k(v), 32, col, a, "lm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_verteilung(img, d, t, S):
    title(d, t, "Wem gehört das Vermögen?", S.c(0), "Anteil am gesamten Nettovermögen der Haushalte")
    x0, x1, y = 250, 1670, 330
    rest = 1 - TOP10 - B50
    parts = [(B50, BLUE, "untere 50 %", S.c(1)), (rest, GRAY, "nächste 40 %", S.c(1)), (TOP10, AMBER, "obere 10 %", S.c(2))]
    x = x0
    for v, col, lab, st in parts:
        a = prog(t, st, 0.5)
        w = (x1 - x0) * v
        if a > 0:
            d.rectangle((x, y, x + w, y + 120), fill=fade(col, a))
            if w > 200:
                text(d, (x + w / 2, y + 170), f"{lab}: {100 * v:.0f} %", 32, col, a, "mm", "Black")
            else:
                text(d, (x, y - 40), f"{lab}: {100 * v:.1f} %".replace(".", ","), 32, col, a, "lm", "Black")
        x += w
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        card(d, (250, 600, 1670, 780), a, RED)
        text(d, (300, 660), "Die ärmsten 20 % haben im Schnitt", 34, FG, a, "lm", "Bold")
        text(d, (300, 720), "mehr Schulden als Vermögen:", 34, FG, a, "lm", "Bold")
        text(d, (1620, 690), k(Q1), 64, RED, a, "rm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_wohnen(img, d, t, S):
    title(d, t, "Eigentümer gegen Mieter", S.c(0), "Ø Nettovermögen je Haushalt")
    for i, (ci, lab, v, col) in enumerate(((1, "Eigentümer", OWN, GREEN), (2, "Mieter", TEN, BLUE))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 400 + i * 600
        h = 520 * v / OWN * prog(t, S.c(ci), 1.0, ease_in_out)
        d.rectangle((x0, 860 - h, x0 + 360, 860), fill=col)
        text(d, (x0 + 180, 860 - h - 40), k(v), 48, FG, a, "mm", "Black")
        text(d, (x0 + 180, 905), lab, 36, MUTED, a, "mm", "Bold")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        card(d, (1350, 300, 1820, 560), a, AMBER)
        text(d, (1585, 380), "Faktor", 32, MUTED, a, "mm", "SemiBold")
        text(d, (1585, 470), f"≈ {OWN / TEN:.1f}×".replace(".", ","), 84, AMBER, a, "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_status(img, d, t, S):
    title(d, t, "Nach Erwerbsstatus", S.c(0), "Ø Nettovermögen je Haushalt (Haupteinkommensbezieher)")
    vmax = STATUS[0][1]
    for i, (lab, v, col) in enumerate(STATUS):
        a = prog(t, S.c(1 + i), 0.5)
        if a <= 0:
            continue
        y = 270 + i * 140
        text(d, (560, y + 40), lab, 40, FG, a, "rm", "Bold")
        w = 950 * v / vmax * prog(t, S.c(1 + i), 1.0, ease_in_out)
        rrect(d, (600, y, 600 + max(10, w), y + 80), 12, fill=fade(col, a))
        text(d, (600 + w + 20, y + 40), k(v), 42, col, a, "lm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


CH = Chart((280, 260, 1180, 860), (2015, 2026.5), (0, 520))


def draw_trend(img, d, t, S):
    title(d, t, "Seit 2015: fast verdoppelt", S.c(0), "Tsd. € je Haushalt, nominal")
    ax = prog(t, S.c(0) + 0.3, 0.6)
    CH.axes(d, ax, [2015, 2018, 2021, 2024, 2026], [0, 100, 200, 300, 400, 500], str, lambda v: f"{v}")
    xs = np.array([int(q[:4]) + (int(q[-1]) - 1) / 4 for q in QS])
    med = np.array([D[(q, "D6", "EUR_T")] for q in QS])
    avg = np.array([D[(q, "_Z", "EUR_R_NH")] for q in QS])
    up = 2015 + (xs[-1] - 2015) * prog(t, S.c(1), max(1.0, S.e(1) - S.c(1)), ease_in_out)
    if up > 2015:
        CH.line(d, xs, avg, GRAY, 6, up)
        e = CH.line(d, xs, med, BLUE, 8, up)
        dot(d, e, 10, BLUE)
    a = prog(t, S.e(1), 0.5)
    text(d, (1200, CH.px(2026.25, avg[-1])[1]), "Durchschnitt", 28, GRAY, a, "lm", "Bold")
    text(d, (1200, CH.px(2026.25, med[-1])[1]), "Median", 28, BLUE, a, "lm", "Bold")
    rows = [(S.c(1), "Median 2015 → 2026", f"{k(MED15)} → {k(MEDIAN)}", FG),
            (S.c(2), "Preise im selben Zeitraum", f"+{100 * PRICES:.0f} %", RED),
            (S.c(3), "real, nach Inflation", f"+{100 * REAL:.0f} %", GREEN)]
    for i, (st, lab, val, col) in enumerate(rows):
        a = prog(t, st, 0.5)
        if a > 0:
            card(d, (1400, 280 + i * 200, 1880, 450 + i * 200), a, col if col != FG else BLUE)
            text(d, (1430, 330 + i * 200), lab, 26, MUTED, a, "lm", "SemiBold")
            text(d, (1430, 400 + i * 200), val, 34 if i == 0 else 56, col, a, "lm", "Black")
    footer(d, ax, SRC + " · VPI: Destatis")


def draw_europa(img, d, t, S):
    title(d, t, "Deutschland im Vergleich", S.c(0), "Median des Nettovermögens je Haushalt")
    order = sorted(LAND, key=LAND.get, reverse=True)
    vmax = LAND[order[0]]
    for i, c in enumerate(order):
        st = S.c(1) + 0.3 * i if c != "DE" else S.c(2)
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 250 + i * 90
        col = AMBER if c == "DE" else BLUE
        text(d, (560, y + 30), LAND_NAMES[c], 34, FG, a, "rm", "Bold")
        w = 950 * LAND[c] / vmax * prog(t, st, 0.8, ease_in_out)
        rrect(d, (600, y + 5, 600 + max(8, w), y + 55), 10, fill=fade(col, a))
        text(d, (600 + w + 16, y + 30), k(LAND[c]), 32, col, a, "lm", "Black")
    a = prog(t, S.c(3), 0.5)
    text(d, (250, 920), "Ein Grund: In Deutschland wohnen viel mehr Haushalte zur Miete.", 34, AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "EZB Distributional Wealth Accounts, 2. Quartal 2026")


def draw_bestand(img, d, t, S):
    title(d, t, "Woraus das Vermögen besteht", S.c(0), "Ø je Haushalt in Tsd. €")
    cols = [("Immobilien", GREEN), ("Bankguthaben", BLUE), ("Aktien & Fonds", VIOLET), ("Versicherungen", GRAY),
            ("Betriebe", AMBER), ("Schulden", RED)]
    groups = [(S.c(1), "Ärmere Hälfte", CB50), (S.c(2), "Mitte (50–60 %)", CD6), (S.c(4), "Obere 10 %", CD10)]
    for j, (lab, col) in enumerate(cols):
        text(d, (700 + j * 200, 270), lab, 22, col, prog(t, S.c(1), 0.4), "mm", "Bold")
    for i, (st, name, cmp) in enumerate(groups):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 330 + i * 170
        card(d, (250, y, 1880, y + 130), a, None)
        text(d, (290, y + 65), name, 36, FG, a, "lm", "Black")
        for j, (lab, col) in enumerate(cols):
            v = cmp[lab]
            s_ = f"{v:,.0f}".replace(",", ".") if v >= 0 else f"−{abs(v):,.0f}".replace(",", ".")
            text(d, (700 + j * 200, y + 65), s_, 38, col, a, "mm", "Black")
    a = prog(t, S.c(5), 0.5)
    text(d, (250, 880), "Für die Mitte ist die Immobilie das Vermögen – Aktien und Betriebe zählen erst ganz oben.", 32,
         AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_sparen(img, d, t, S):
    title(d, t, "Wie lange bis zur Mitte?", S.c(0), "200 € im Monat sparen, bis 131.000 € erreicht sind")
    for i, (ci, lab, v, sub, col) in enumerate(((1, "ohne Zinsen", Y0, "200 € × 12 × Jahre", GRAY),
                                                (2, "mit 2 % Zinsen (Annahme)", Y2, "monatlich verzinst", GREEN))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 280, x0 + 600, 600), a, col)
        text(d, (x0 + 300, 340), lab, 34, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 450), f"{v:.1f} Jahre".replace(".", ","), 80, col, a, "mm", "Black")
        text(d, (x0 + 300, 540), sub, 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.5)
    text(d, (W / 2, 720), "Darum macht Eigentum – mit Kredit und Wertsteigerung – so einen großen Unterschied.", 32,
         AMBER, a, "mm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "Modellrechnung ohne Steuern und Inflation · keine Anlageberatung")


def draw_du(img, d, t, S):
    title(d, t, "Wo stehst du?", S.c(0), "Alles zusammenzählen, Schulden abziehen, mit der Leiter vergleichen")
    ex = [(S.c(1), "Lena, 30, Mieterin", "25.000 € Erspartes, keine Schulden", "zwischen 20 % und 40 %", BLUE),
          (S.c(3), "Familie Krüger", "Haus 450.000 € − Kredit 200.000 € + 30.000 €", "reicher als 60 %", GREEN),
          (S.c(5), "Abbezahltes Haus", "450.000 €, sonst nichts", "reicher als 70 %", AMBER)]
    for i, (st, head, line, res, col) in enumerate(ex):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 240 + i * 200
        card(d, (250, y, 1670, y + 170), a, col)
        text(d, (290, y + 60), head, 40, FG, a, "lm", "Black")
        text(d, (290, y + 120), line, 30, MUTED, a, "lm", "Medium")
        text(d, (1630, y + 85), res, 44, col, prog(t, st + 1.0, 0.5), "rm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Haushalte, nicht Personen", "Ein Paar mit zwei Kindern zählt wie ein Single-Haushalt."),
                       (2, "Kein Alter in dieser Statistik", "Mit 25 hat man meist weniger als mit 65 – das ist normal."),
                       (3, "Schätzung", "Experimentelle EZB-Statistik; Rentenansprüche fehlen, sehr Reiche sind schwer erfasst.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Wie reich bist du?", [
        (1, BLUE, "Reichere Hälfte:", f"ab rund {k(round(MEDIAN, -3))} Nettovermögen je Haushalt"),
        (2, AMBER, "Obere 10 %:", "ab etwas über 1 Million €"),
        (3, GREEN, "Größter Unterschied:", "Eigentum – Eigentümer haben fast 8× so viel wie Mieter")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Mieten oder kaufen:", "Was ist günstiger?", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Wie reich bist du eigentlich im Vergleich?",
            "Ab rund hunderteinunddreißigtausend Euro Vermögen gehört ein Haushalt in Deutschland zur reicheren Hälfte.",
            "Für die oberen zehn Prozent braucht es etwas über eine Million.",
            "Wir rechnen mit den offiziellen Daten der Europäischen Zentralbank nach, wo du stehst.",
        ], draw_hook),
        Scene("was", [
            "Zuerst: Was zählt überhaupt als Vermögen?",
            "Alles, was ein Haushalt besitzt: Immobilien, auch die eigene Wohnung, Konten und Wertpapiere, Lebensversicherungen, Betriebsrenten und Betriebsvermögen.",
            "Davon werden alle Schulden abgezogen, also zum Beispiel Baukredite und Konsumkredite.",
            "Nicht enthalten sind Ansprüche an die gesetzliche Rente.",
            "Und wichtig: Gezählt wird je Haushalt, nicht je Person.",
        ], draw_was),
        Scene("schnitt", [
            "Erste Überraschung: Der Durchschnitt täuscht.",
            "Im Durchschnitt besitzt ein Haushalt in Deutschland rund vierhundertachtundachtzigtausend Euro.",
            "Der Median, also der Wert genau in der Mitte, liegt aber nur bei rund hunderteinunddreißigtausend Euro.",
            "Der Durchschnitt wird von wenigen sehr reichen Haushalten nach oben gezogen. Für den Vergleich zählt deshalb der Median.",
        ], draw_schnitt),
        Scene("leiter", [
            "Jetzt die Vermögensleiter. Ab welchem Betrag bist du reicher als wie viele Haushalte?",
            "Reicher als zwanzig Prozent bist du schon ab rund viertausend Euro. Reicher als vierzig Prozent ab rund dreiundfünfzigtausend.",
            "Die Mitte liegt bei rund hunderteinunddreißigtausend Euro.",
            "Reicher als sechzig Prozent bist du ab rund zweihundertdreiundfünfzigtausend Euro, reicher als siebzig Prozent ab rund vierhundertdreiunddreißigtausend.",
            "Für die oberen zwanzig Prozent braucht es rund sechshundertdreiunddreißigtausend Euro.",
            "Und für die oberen zehn Prozent etwas über eine Million.",
        ], draw_leiter),
        Scene("verteilung", [
            "Wie ungleich ist das verteilt?",
            "Die ärmere Hälfte der Haushalte besitzt zusammen nur gut zwei Prozent des gesamten Vermögens.",
            "Die reichsten zehn Prozent besitzen knapp sechzig Prozent.",
            "Und die ärmsten zwanzig Prozent haben im Schnitt sogar mehr Schulden als Vermögen, rund dreizehntausend Euro im Minus.",
        ], draw_verteilung),
        Scene("wohnen", [
            "Der größte Unterschied hat mit Wohnen zu tun.",
            "Haushalte mit eigener Immobilie besitzen im Schnitt knapp eine Million Euro.",
            "Mieterhaushalte rund hundertsechsundzwanzigtausend.",
            "Das ist fast achtmal so viel. Ein großer Teil davon ist die Immobilie selbst.",
        ], draw_wohnen),
        Scene("status", [
            "Und nach Erwerbsstatus?",
            "Selbstständige kommen im Schnitt auf rund eins Komma zwei sechs Millionen Euro, auch weil ihr Betrieb mitzählt.",
            "Rentnerhaushalte auf rund vierhundertsiebenundfünfzigtausend.",
            "Angestellte auf rund dreihundertdreiunddreißigtausend.",
            "Und Haushalte von Arbeitslosen auf rund neunundzwanzigtausend Euro.",
        ], draw_status),
        Scene("trend", [
            "Wie hat sich das entwickelt?",
            "Seit zweitausendfünfzehn ist der Median fast doppelt so hoch, von rund siebenundsechzigtausend auf rund hunderteinunddreißigtausend Euro.",
            "Ein Teil davon ist Inflation: Die Preise sind im selben Zeitraum um zweiunddreißig Prozent gestiegen.",
            "Real bleibt ein Plus von rund neunundvierzig Prozent, vor allem wegen gestiegener Immobilienpreise.",
        ], draw_trend),
        Scene("europa", [
            "Und im Vergleich mit unseren Nachbarn?",
            "Belgien, die Niederlande, Spanien, Italien, Frankreich und Österreich: Überall liegt der Median höher.",
            "Deutschland liegt in diesem Vergleich ganz hinten. Ein spanischer Haushalt in der Mitte besitzt rund zweihundertneununddreißigtausend Euro, ein italienischer rund hundertzweiundachtzigtausend.",
            "Ein wichtiger Grund: In Deutschland wohnen deutlich mehr Haushalte zur Miete, und Immobilien sind für die meisten das größte Vermögen.",
        ], draw_europa),
        Scene("bestand", [
            "Woraus besteht das Vermögen eigentlich?",
            "Bei der ärmeren Hälfte sind es vor allem Bankguthaben, im Schnitt rund achtzehntausend Euro, und ein kleiner Anteil Immobilien.",
            "In der Mitte dominiert die Immobilie: im Schnitt rund hundertfünfundsechzigtausend Euro.",
            "Das ist mehr als alles andere zusammen, also Bankguthaben, Wertpapiere, Versicherungen und Betriebe.",
            "Bei den oberen zehn Prozent sieht es anders aus: Neben Immobilien von rund eins Komma fünf Millionen Euro halten sie im Schnitt rund siebenhundertneunundzwanzigtausend Euro in Aktien, Fonds und Anleihen.",
            "Für die Mitte ist die Immobilie also das Vermögen. Aktien und Betriebe spielen erst ganz oben eine große Rolle.",
        ], draw_bestand),
        Scene("sparen", [
            "Wie lange dauert es, allein durch Sparen in die Mitte zu kommen?",
            "Wer zweihundert Euro im Monat zurücklegt, braucht ohne Zinsen gut vierundfünfzig Jahre bis hunderteinunddreißigtausend Euro.",
            "Mit zwei Prozent Zinsen, als Annahme, sind es knapp siebenunddreißig Jahre.",
            "Deshalb macht Eigentum so einen großen Unterschied: Mit einem Kredit und steigenden Immobilienpreisen wächst das Vermögen schneller, aber natürlich auch mit Risiko.",
        ], draw_sparen),
        Scene("du", [
            "Und wo stehst du? Zähl alles zusammen, zieh deine Schulden ab und vergleich mit der Leiter.",
            "Lena ist dreißig, wohnt zur Miete und hat fünfundzwanzigtausend Euro gespart, ohne Schulden.",
            "Damit liegt sie zwischen den unteren zwanzig und vierzig Prozent.",
            "Familie Krüger hat ein Haus für vierhundertfünfzigtausend Euro, noch zweihunderttausend Euro Kredit und dreißigtausend Euro Erspartes. Macht zweihundertachtzigtausend Euro.",
            "Damit sind sie reicher als sechzig Prozent der Haushalte.",
            "Und wer ein abbezahltes Haus für vierhundertfünfzigtausend Euro besitzt, ist allein dadurch reicher als siebzig Prozent.",
        ], draw_du),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Die Zahlen gelten je Haushalt, nicht je Person. Eine Familie mit zwei Kindern zählt genauso wie ein Single.",
            "Zweitens: Diese Statistik unterscheidet nicht nach Alter. Mit fünfundzwanzig hat man meist weniger als mit fünfundsechzig. Das ist normal.",
            "Drittens: Es ist eine experimentelle Schätzung der Europäischen Zentralbank. Ansprüche an die gesetzliche Rente fehlen, und sehr reiche Haushalte sind schwer zu erfassen.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "Zur reicheren Hälfte gehört ein Haushalt ab rund hunderteinunddreißigtausend Euro Nettovermögen.",
            "Zu den oberen zehn Prozent ab etwas über einer Million.",
            "Und der größte Unterschied ist Eigentum: Eigentümer haben im Schnitt fast achtmal so viel wie Mieter.",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Zahlen.",
            "Alle Werte und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Mieten oder kaufen? Was ist zweitausendsechsundzwanzig wirklich günstiger?",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
