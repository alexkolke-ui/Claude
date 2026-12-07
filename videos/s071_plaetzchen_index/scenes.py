"""Short 071: Der Plätzchen-Index – Backzutaten seit 2020 (Format: Race-Chart, echte Daten).
Daten: hicp_de.csv (HVPI-Unterindizes Deutschland, Eurostat via EZB Data Portal)."""
from pathlib import Path

import numpy as np

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GRID, MUTED, clamp, fade, lerp, prog, rrect,
                     text, text_pop)

# ---------------------------------------------------------------- data
NAMES = {"011480": "Eier", "011850": "Schokolade", "011120": "Mehl", "012200": "Kaffee",
         "011810": "Zucker", "011830": "Marmelade, Honig", "011940": "Gewürze",
         "011520": "Butter", "000000": "Alle Preise"}
_rows = [l.split(",") for l in (Path(__file__).parent / "hicp_de.csv").read_text().splitlines()
         if l and not l.startswith("#")]
CODES = _rows[0][1:]
MONTHS = [r[0] for r in _rows[1:]]
IDX = np.array([[float(v) for v in r[1:]] for r in _rows[1:]])
CUM = 100 * (IDX / IDX[0] - 1)                                   # % seit Jan 2020
C = {c: CUM[:, i] for i, c in enumerate(CODES)}
FINAL = {c: v[-1] for c, v in C.items()}
ORDER_FINAL = sorted(CODES, key=lambda c: -FINAL[c])
M_SUGAR = MONTHS.index("2024-08")
M_BUTTER = MONTHS.index("2025-01")

assert MONTHS[0] == "2020-01" and MONTHS[-1] == "2026-10"
assert int(np.argmax(C["011810"])) == M_SUGAR and round(C["011810"][M_SUGAR]) == 84
assert int(np.argmax(C["011520"])) == M_BUTTER and C["011520"][M_BUTTER] > 60
assert ORDER_FINAL[:2] == ["011480", "011850"]                         # Eier, Schokolade vorn
assert all(abs(FINAL[c] - 100 * 2 / 3) < 3 for c in ("011480", "011850"))  # "rund zwei Drittel"
assert round(FINAL["011520"]) == 13 and ORDER_FINAL[-1] == "011520"   # Butter: dreizehn, letzter
assert round(FINAL["000000"]) == 30                                   # alle Preise: dreißig

MON = "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez".split()


def month_label(m):
    y, mo = MONTHS[int(m)].split("-")
    return f"{MON[int(mo) - 1]} {y}"


def ranks(row):
    order = sorted(range(len(CODES)), key=lambda i: -row[i])
    r = np.empty(len(CODES))
    r[order] = np.arange(len(CODES))
    return r


TOP, ROW, BH = 470, 98, 70
LX, BX0, BW, VMAX = 330, 345, 470, 90.0


def color(code):
    return BLUE if code == "000000" else (88, 104, 134)


def draw_race(img, d, t, S):
    keys = [(S.c(0) + 0.4, 0), (S.c(2), M_SUGAR), (S.c(3), M_BUTTER),
            (S.c(4), len(MONTHS) - 1)]
    m = float(np.interp(t, [k[0] for k in keys], [k[1] for k in keys]))
    i0 = int(m)
    i1 = min(i0 + 1, len(MONTHS) - 1)
    f = m - i0
    vals = lerp(CUM[i0], CUM[i1], f)
    rk = lerp(ranks(CUM[i0]), ranks(CUM[i1]), f)

    text(d, (CX, 270), "Der Plätzchen-Index", 58, FG, prog(t, 0, 0.4), "mm", "Black")
    text(d, (CX, 355), f"seit Jan 2020  ·  {month_label(round(m))}", 44, AMBER,
         prog(t, 0, 0.4), "mm", "Bold")
    for g in (25, 50, 75):
        x = BX0 + BW * g / VMAX
        d.line((x, TOP - 15, x, TOP + ROW * len(CODES) - 20), fill=fade(GRID, 0.8), width=2)
        text(d, (x, TOP - 32), f"+{g} %", 24, MUTED, 1, "mm", "Medium")

    hl = {}
    for st, en, codes in ((S.c(2), S.c(3), ("011810",)), (S.c(3), S.c(4), ("011520",)),
                          (S.c(4), S.c(5), ("011480", "011850")),
                          (S.c(5), S.c(6), ("011520",)), (S.c(6), S.dur + 1, ("000000",))):
        p = prog(t, st, 0.3) * (1 - prog(t, en, 0.3))
        for c in codes:
            hl[c] = max(hl.get(c, 0), p)

    a = prog(t, 0.1, 0.5)
    for k, code in enumerate(CODES):
        y = TOP + rk[k] * ROW
        v = vals[k]
        h = hl.get(code, 0)
        col = AMBER if h > 0.5 else color(code)
        text(d, (LX, y + BH / 2), NAMES[code], 31, FG if (h > 0.5 or code == "000000") else MUTED,
             a, "rm", "Bold")
        w = BW * clamp(v / VMAX)
        rrect(d, (BX0, y, BX0 + max(8, w), y + BH), 10, fill=fade(col, a))
        sign = "+" if v >= 0 else "−"
        text(d, (BX0 + w + 12, y + BH / 2), f"{sign}{abs(v):.0f} %", 34, FG, a, "lm", "Black")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 520), "Frohe", t, S.c(0), 120, FG, "mm", "Black")
    text_pop(d, (CX, 660), "Weihnachten!", t, S.c(0) + 0.3, 120, AMBER, "mm", "Black")
    text(d, (CX, 900), "Preise Okt 2026 ggü. Jan 2020", 34, MUTED, prog(t, 0.2, 0.5), "mm",
         "Medium")
    text(d, (CX, 950), "HVPI · Quelle: Eurostat / EZB", 30, MUTED, prog(t, 0.2, 0.5), "mm",
         "Medium")


def scenes():
    return [
        scene("race", [
            ("Plätzchen backen ist seit zweitausendzwanzig deutlich teurer geworden.",
             "Plätzchen backen ist seit 2020 deutlich teurer geworden."),
            "Aber nicht jede Zutat gleich.",
            ("Zucker war im Sommer zweitausendvierundzwanzig zeitweise "
             "vierundachtzig Prozent teurer.",
             "Zucker war im Sommer 2024 zeitweise 84 % teurer."),
            ("Butter zwischenzeitlich über sechzig Prozent.",
             "Butter zwischenzeitlich über 60 %."),
            "Heute ganz vorne: Eier und Schokolade, rund zwei Drittel teurer.",
            ("Butter dagegen: nur noch plus dreizehn Prozent.",
             "Butter dagegen: nur noch plus 13 %."),
            ("Zum Vergleich: Alle Preise zusammen sind um dreißig Prozent gestiegen.",
             "Zum Vergleich: Alle Preise zusammen sind um 30 % gestiegen."),
        ], draw_race, extra=0.4),
        scene("end", ["Frohe Weihnachten und viel Spaß beim Backen!"], draw_end, extra=0.8),
    ]
