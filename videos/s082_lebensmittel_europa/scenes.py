"""Short 082: Lebensmittelpreise in Europa seit 2020 (Format: Race-Chart, echte Daten).
Daten: hicp_food.csv (HVPI Nahrungsmittel 011000, Eurostat via EZB Data Portal)."""
from pathlib import Path

from lib.race import Race, spans
from lib.shortkit import SIZE, CX, scene
from lib.gfx import AMBER, BLUE, FG, MUTED, prog, text, text_pop

NAMES = dict(HU="Ungarn", RO="Rumänien", BG="Bulgarien", EE="Estland", PL="Polen",
             ES="Spanien", DE="Deutschland", U2="Euroraum", IT="Italien", NL="Niederlande",
             DK="Dänemark", FR="Frankreich", FI="Finnland")
R = Race.from_csv(Path(__file__).parent / "hicp_food.csv", NAMES)
F = R.final
ORDER = R.ranking()
M2022 = R.m("2022-01")

assert R.months[0] == "2020-01" and R.months[-1] == "2026-10"
assert ORDER[0] == "HU" and round(F["HU"]) == 65                         # "plus fünfundsechzig"
assert round(F["DE"]) == 39 and round(F["U2"]) == 34 and F["DE"] > F["U2"]
assert ORDER[-1] == "FI" and round(F["FI"]) == 24                         # "plus vierundzwanzig"
assert max(R.series["DE"][:M2022]) < 10                                   # bis 2022 noch moderat


def color(code):
    return AMBER if code == "DE" else BLUE if code == "U2" else (88, 104, 134)


def draw_race(img, d, t, S):
    keys = [(S.c(0) + 0.4, 0), (S.c(2), M2022), (S.c(3), len(R.months) - 1)]
    hl = spans(t, [(S.c(3), S.c(4), ("HU",)), (S.c(4), S.c(5), ("DE", "U2")),
                   (S.c(5), S.dur + 1, ("FI",))])
    a = prog(t, 0, 0.4)
    text(d, (CX, 270), "Lebensmittelpreise", 58, FG, a, "mm", "Black")
    m = R.month_at(t, keys)
    text(d, (CX, 355), f"seit Jan 2020  ·  {R.label(round(m))}", 44, AMBER, a, "mm", "Bold")
    R.draw(d, t, keys, hl, color, top=470, row=70, bh=50, vmax=75, ticks=(20, 40, 60),
           name_size=30, alpha=prog(t, 0.1, 0.5))


def draw_end(img, d, t, S):
    text_pop(d, (CX, 600), "Merkst du das", t, S.c(0), 90, FG, "mm", "Black")
    text_pop(d, (CX, 710), "beim Einkaufen?", t, S.c(0) + 0.3, 90, AMBER, "mm", "Black")
    text(d, (CX, 960), "HVPI Nahrungsmittel · Quelle: Eurostat / EZB", 28, MUTED,
         prog(t, 0.2, 0.5), "mm", "Medium")


def scenes():
    return [
        scene("race", [
            ("Lebensmittel: Wo sind sie seit zweitausendzwanzig am stärksten teurer geworden?",
             "Lebensmittel: Wo sind sie seit 2020 am stärksten teurer geworden?"),
            "Europa im Vergleich, Monat für Monat.",
            ("Ab zweitausendzweiundzwanzig ziehen die Preise überall kräftig an.",
             "Ab 2022 ziehen die Preise überall kräftig an."),
            ("Spitzenreiter: Ungarn, plus fünfundsechzig Prozent.",
             "Spitzenreiter: Ungarn, plus 65 %."),
            ("Deutschland: plus neununddreißig. Mehr als der Euroraum mit vierunddreißig.",
             "Deutschland: +39 %. Mehr als der Euroraum mit +34 %."),
            ("Am wenigsten: Finnland, plus vierundzwanzig Prozent.",
             "Am wenigsten: Finnland, +24 %."),
        ], draw_race, extra=0.4),
        scene("end", ["Merkst du das beim Einkaufen?"], draw_end, extra=0.8),
    ]
