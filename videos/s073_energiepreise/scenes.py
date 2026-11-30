"""Short 073: Heizen & Tanken – Energiepreise seit 2020 (Format: Race-Chart, echte Daten).
Daten: hicp_de.csv (HVPI-Unterindizes Deutschland, Eurostat via EZB Data Portal)."""
from pathlib import Path

import numpy as np

from lib.race import Race, spans
from lib.shortkit import SIZE, CX, scene
from lib.gfx import AMBER, BLUE, FG, MUTED, prog, text, text_pop

NAMES = {"045300": "Heizöl", "045210": "Erdgas", "045500": "Fernwärme", "072210": "Diesel",
         "045420": "Holz, Pellets", "072220": "Benzin", "045100": "Strom",
         "000000": "Alle Preise"}
R = Race.from_csv(Path(__file__).parent / "hicp_de.csv", NAMES)
S_ = R.series
M_PELLET, M_STROM, M_Y25 = R.m("2022-10"), R.m("2023-02"), R.m("2025-10")
YOY = {c: 100 * (R.idx[-1, i] / R.idx[M_Y25, i] - 1) for i, c in enumerate(R.codes)}
TOP2 = R.ranking()[:2]

assert R.months[0] == "2020-01" and R.months[-1] == "2026-10"
assert int(np.argmax(S_["045420"])) == M_PELLET and S_["045420"][M_PELLET] > 100   # doppelt
assert int(np.argmax(S_["045100"])) == M_STROM and round(S_["045100"][M_STROM]) == 40
assert round(YOY["045300"]) == 48 and round(YOY["072210"]) == 40                  # 1 Jahr
assert TOP2 == ["045300", "045210"] and all(78 <= R.final[c] < 83 for c in TOP2)  # rund 80
assert round(R.final["045100"]) == 19 and round(R.final["000000"]) == 30
assert all(S_[c][M_Y25] < S_[c].max() - 10 for c in ("045300", "045100", "045420"))  # billiger


def color(code):
    return BLUE if code == "000000" else (88, 104, 134)


def draw_race(img, d, t, S):
    keys = [(S.c(0) + 0.4, 0), (S.c(1), M_PELLET), (S.c(2), M_STROM), (S.c(3) + 0.3, M_Y25),
            (S.c(4) + 0.4, M_Y25), (S.c(5), len(R.months) - 1)]
    hl = spans(t, [(S.c(1), S.c(2), ("045420",)), (S.c(2), S.c(3), ("045100",)),
                   (S.c(4), S.c(5), ("045300", "072210")), (S.c(5), S.c(6), TOP2),
                   (S.c(6), S.dur + 1, ("045100", "000000"))])
    a = prog(t, 0, 0.4)
    text(d, (CX, 270), "Heizen & Tanken", 58, FG, a, "mm", "Black")
    m = R.month_at(t, keys)
    text(d, (CX, 355), f"seit Jan 2020  ·  {R.label(round(m))}", 44, AMBER, a, "mm", "Bold")
    R.draw(d, t, keys, hl, color, top=480, row=104, bh=74, vmax=110, ticks=(25, 50, 75, 100),
           alpha=prog(t, 0.1, 0.5))


def draw_end(img, d, t, S):
    text_pop(d, (CX, 600), "Wie heizt du?", t, S.c(0), 100, FG, "mm", "Black")
    text(d, (CX, 760), "Schreib's in die Kommentare", 40, MUTED, prog(t, S.c(0) + 0.6, 0.4),
         "mm", "Bold")
    text(d, (CX, 960), "HVPI · Quelle: Eurostat / EZB · Okt 2026 ggü. Jan 2020", 28, MUTED,
         prog(t, 0.2, 0.5), "mm", "Medium")


def scenes():
    return [
        scene("race", [
            ("Heizen und Tanken: So stark sind die Energiepreise seit zweitausendzwanzig "
             "gestiegen.",
             "Heizen und Tanken: So stark sind die Energiepreise seit 2020 gestiegen."),
            ("Herbst zweitausendzweiundzwanzig: Holzpellets kosten zeitweise doppelt so viel.",
             "Herbst 2022: Holzpellets kosten zeitweise doppelt so viel."),
            ("Strom liegt Anfang zweitausenddreiundzwanzig bei plus vierzig Prozent.",
             "Strom liegt Anfang 2023 bei plus 40 %."),
            "Danach wird vieles wieder billiger.",
            ("Doch dann zieht Öl wieder an: Heizöl plus achtundvierzig, Diesel plus vierzig "
             "Prozent, in nur einem Jahr.",
             "Doch dann zieht Öl wieder an: Heizöl +48 %, Diesel +40 %, in nur einem Jahr."),
            ("Heute vorne: Heizöl und Gas, rund achtzig Prozent teurer als zweitausendzwanzig.",
             "Heute vorne: Heizöl und Gas, rund 80 % teurer als 2020."),
            ("Strom dagegen: plus neunzehn Prozent. Weniger als alle Preise zusammen.",
             "Strom dagegen: +19 %. Weniger als alle Preise zusammen."),
        ], draw_race, extra=0.4),
        scene("end", ["Und wie heizt du?"], draw_end, extra=0.8),
    ]
