"""Short 077: Was in einem Jahr teurer und billiger wurde (Okt 2026 ggü. Okt 2025) – Ranking, echte Daten.
Daten: hicp_de_anr.csv (HVPI-Jahresraten Deutschland, Eurostat via EZB Data Portal). Auswahl bekannter
Produktgruppen, kein vollständiges Ranking."""
from pathlib import Path

from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import AMBER, FG, GREEN, MUTED, RED, fade, prog, rrect, text, text_pop

_rows = [l.split(";") for l in (Path(__file__).parent / "hicp_de_anr.csv").read_text().splitlines()
         if l and not l.startswith(("#", "code;"))]
RATE = {c: float(r) for c, r, _ in _rows}

ITEMS = [("045300", "Heizöl"), ("072210", "Diesel"), ("072220", "Benzin"),
         ("081310", "Laptops, Tablets"), ("011480", "Eier"), ("081200", "Handys"),
         ("045100", "Strom"), ("083920", "Streaming"), ("011410", "Milch"),
         ("092110", "Spielkonsolen"), ("011520", "Butter")]
ITEMS.sort(key=lambda it: -RATE[it[0]])
V = {c: RATE[c] for c, _ in ITEMS}

assert [c for c, _ in ITEMS[:3]] == ["045300", "072210", "072220"]
assert round(V["045300"]) == 48 and round(V["072210"]) == 40 and round(V["072220"]) == 26
assert all(V[c] > 10 for c in ("081310", "011480", "081200"))         # "deutlich mehr"
assert all(V[c] < 0 for c in ("045100", "083920", "011410"))          # billiger
assert round(V["011520"]) == -18 and round(V["092110"]) == -17
assert [c for c, _ in ITEMS[-2:]] == ["092110", "011520"]

TOP, ROW, BH = 470, 82, 58
ZX = 520                       # zero axis
SCALE = 6.0                    # px per %
LX = 300


def draw_rank(img, d, t, S):
    a0 = prog(t, 0, 0.4)
    text(d, (CX, 270), "Teurer oder billiger?", 58, FG, a0, "mm", "Black")
    text(d, (CX, 345), "Okt 2026 ggü. Okt 2025", 40, AMBER, a0, "mm", "Bold")
    # reveal groups with the narration
    reveal = {"045300": S.c(1), "072210": S.c(2), "072220": S.c(2) + 1.2,
              "081310": S.c(3), "011480": S.c(3) + 0.6, "081200": S.c(3) + 1.2,
              "045100": S.c(4), "083920": S.c(4) + 0.6, "011410": S.c(4) + 1.2,
              "011520": S.c(5), "092110": S.c(5) + 1.6}
    ax = prog(t, 0.2, 0.4)
    d.line((ZX, TOP - 20, ZX, TOP + ROW * len(ITEMS) - 10), fill=fade((70, 82, 108), ax),
           width=3)
    for i, (code, name) in enumerate(ITEMS):
        v = V[code]
        p = prog(t, reveal[code], 0.5)
        if p <= 0:
            continue
        y = TOP + i * ROW
        col = RED if v > 0 else GREEN
        w = abs(v) * SCALE * p
        text(d, (LX, y + BH / 2), name, 32, FG, p, "rm", "Bold")
        if v > 0:
            rrect(d, (ZX, y, ZX + max(6, w), y + BH), 10, fill=fade(col, p))
            text(d, (ZX + w + 12, y + BH / 2), f"+{v:.0f} %", 36, col, p, "lm", "Black")
        else:
            rrect(d, (ZX - max(6, w), y, ZX, y + BH), 10, fill=fade(col, p))
            text(d, (ZX + 14, y + BH / 2), f"−{abs(v):.0f} %", 36, col, p, "lm", "Black")


def draw_end(img, d, t, S):
    text_pop(d, (CX, 600), "Was hat dich", t, S.c(0), 80, FG, "mm", "Black")
    text_pop(d, (CX, 700), "am meisten überrascht?", t, S.c(0) + 0.3, 64, AMBER, "mm", "Black")
    text(d, (CX, 960), "HVPI · Quelle: Eurostat / EZB · Auswahl", 28, MUTED, prog(t, 0.2, 0.5),
         "mm", "Medium")


def scenes():
    return [
        scene("rank", [
            "Was ist in Deutschland innerhalb eines Jahres teurer geworden, und was billiger?",
            ("Ganz oben: Heizöl, plus achtundvierzig Prozent.",
             "Ganz oben: Heizöl, plus 48 %."),
            ("Dahinter Diesel mit plus vierzig und Benzin mit plus sechsundzwanzig Prozent.",
             "Dahinter Diesel mit +40 % und Benzin mit +26 %."),
            "Auch Laptops, Eier und Handys kosten deutlich mehr.",
            "Billiger geworden sind dagegen Strom, Streaming und Milch.",
            ("Und ganz unten: Butter mit minus achtzehn und Spielkonsolen mit minus siebzehn "
             "Prozent.",
             "Und ganz unten: Butter mit −18 % und Spielkonsolen mit −17 %."),
        ], draw_rank, extra=0.6),
        scene("end", ["Was hat dich am meisten überrascht?"], draw_end, extra=0.8),
    ]
