"""Short 080: 25 Jahre Euro-Bargeld – was seit 2002 teurer und billiger wurde (Ranking, echte Daten).
Daten: hicp_de_2002_2026.csv (HVPI Deutschland, Jan 2002 und Okt 2026, Eurostat via EZB Data Portal)."""
from pathlib import Path

from lib import rank
from lib.shortkit import SIZE, CX, scene
from lib.gfx import AMBER, BLUE, FG, GREEN, MUTED, RED, prog, text, text_pop

_rows = [l.split(";") for l in (Path(__file__).parent / "hicp_de_2002_2026.csv").read_text().splitlines()
         if l and not l.startswith(("#", "code;"))]
CHG = {c: 100 * (float(b) / float(a) - 1) for c, a, b, _ in _rows}

LABELS = [("023000", "Tabak"), ("045300", "Heizöl"), ("097200", "Zeitungen"), ("073300", "Flüge"),
          ("045100", "Strom"), ("111100", "Restaurants"), ("012200", "Kaffee"),
          ("011000", "Lebensmittel"), ("000000", "Alle Preise"), ("041000", "Mieten"),
          ("083300", "Internet"), ("083200", "Handytarife"), ("081300", "Computer"),
          ("081400", "Fernseher & Co.")]
ITEMS = sorted(((c, n, CHG[c]) for c, n in LABELS), key=lambda it: -it[2])
V = {c: v for c, _, v in ITEMS}

assert round(V["000000"]) == 69                                        # "neunundsechzig Prozent"
assert [c for c, _, _ in ITEMS[:2]] == ["023000", "045300"]
assert all(V[c] > 200 for c in ("023000", "045300"))                   # "mehr als dreimal so teuer"
assert all(V[c] > 100 for c in ("097200", "073300", "045100"))         # "mehr als doppelt so viel"
assert all(V[c] < 0 for c in ("083200", "083300"))                     # Handytarife, Internet billiger
assert all(V[c] < -70 for c in ("081300", "081400"))                   # "über siebzig Prozent weniger"


def color(key, v):
    return BLUE if key == "000000" else (RED if v > 0 else GREEN)


def draw_rank(img, d, t, S):
    a0 = prog(t, 0, 0.4)
    text(d, (CX, 270), "25 Jahre Euro", 64, FG, a0, "mm", "Black")
    text(d, (CX, 350), "Preise Jan 2002 → Okt 2026", 40, AMBER, a0, "mm", "Bold")
    rv = {"000000": S.c(1)}
    rv.update({"023000": S.c(2), "045300": S.c(2) + 0.8, "097200": S.c(3), "073300": S.c(3) + 0.6,
               "045100": S.c(3) + 1.2, "111100": S.c(3) + 1.8, "012200": S.c(3) + 2.1,
               "011000": S.c(3) + 2.4, "041000": S.c(3) + 2.7, "083200": S.c(4),
               "083300": S.c(4) + 0.6, "081300": S.c(5), "081400": S.c(5) + 0.6})
    rank.draw(d, t, ITEMS, rv, top=440, row=66, bh=48, zx=480, scale=1.35, color=color)


def draw_end(img, d, t, S):
    text_pop(d, (CX, 620), "Hättest du", t, S.c(0), 96, FG, "mm", "Black")
    text_pop(d, (CX, 740), "das gedacht?", t, S.c(0) + 0.3, 96, AMBER, "mm", "Black")
    text(d, (CX, 960), "HVPI, qualitätsbereinigt · Quelle: Eurostat / EZB", 28, MUTED,
         prog(t, 0.2, 0.5), "mm", "Medium")


def scenes():
    return [
        scene("rank", [
            ("Seit fünfundzwanzig Jahren zahlen wir mit Euro-Bargeld. Was ist seitdem teurer "
             "geworden?",
             "Seit 25 Jahren zahlen wir mit Euro-Bargeld. Was ist seitdem teurer geworden?"),
            ("Im Schnitt sind die Preise um neunundsechzig Prozent gestiegen.",
             "Im Schnitt sind die Preise um 69 % gestiegen."),
            ("Ganz vorne: Tabak und Heizöl, mehr als dreimal so teuer wie zweitausendzwei.",
             "Ganz vorne: Tabak und Heizöl, mehr als dreimal so teuer wie 2002."),
            "Auch Zeitungen, Flüge und Strom kosten mehr als doppelt so viel.",
            "Billiger geworden sind Handytarife und Internet.",
            ("Und Computer und Fernseher kosten laut Statistik über siebzig Prozent weniger, "
             "weil sie fürs gleiche Geld viel mehr können.",
             "Und Computer und Fernseher kosten laut Statistik über 70 % weniger, "
             "weil sie fürs gleiche Geld viel mehr können."),
        ], draw_rank, extra=0.6),
        scene("end", ["Hättest du das gedacht?"], draw_end, extra=0.8),
    ]
