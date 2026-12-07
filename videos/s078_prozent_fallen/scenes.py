"""Short 078: Prozent-Fallen im Schlussverkauf (Format: Zahl, die man nicht glaubt / Alltagsmathe)."""
from lib.shortkit import SIZE, CX, SAFE, scene
from lib.gfx import (AMBER, BLUE, FG, GREEN, MUTED, RED, card, ease_in_out, eur, fade, prog,
                     rrect, text, text_pop)

# ---------------------------------------------------------------- model
P0 = 100.0
P1 = P0 * (1 - 0.50)
P2 = P1 * (1 - 0.20)
DISCOUNT = 1 - P2 / P0
UP = P0 * 1.5
DOWN = UP * 0.5

assert P1 == 50 and P2 == 40 and round(DISCOUNT, 2) == 0.60      # 60 %, nicht 70 %
assert UP == 150 and DOWN == 75                                   # +50 %, −50 % = 75 €


def price_steps(d, t, steps, y0=560):
    """steps: [(label, value, color, start)] drawn as a vertical chain of cards."""
    for i, (lab, val, col, st) in enumerate(steps):
        a = prog(t, st, 0.4)
        y = y0 + i * 230
        card(d, (SAFE[0] + 40, y, SAFE[2] - 40, y + 180), a, col)
        text(d, (SAFE[0] + 80, y + 90), lab, 40, MUTED, a, "lm", "Bold")
        text(d, (SAFE[2] - 80, y + 90), eur(val), 80, col, a, "rm", "Black")


def draw_sale(img, d, t, S):
    text_pop(d, (CX, 320), "−50 %", t, S.c(0), 110, RED, "mm", "Black")
    text_pop(d, (CX, 450), "+ nochmal −20 %", t, S.c(0) + 1.4, 70, RED, "mm", "Black")
    a = prog(t, S.c(1), 0.4)
    q = 1 - prog(t, S.c(2), 0.3)
    text(d, (CX, 640), "= −70 %?", 120, FG, a * q, "mm", "Black")
    if t >= S.c(2):
        price_steps(d, t, [("Preis", P0, FG, S.c(2)), ("−50 %", P1, AMBER, S.c(2) + 1.0),
                           ("−20 %", P2, GREEN, S.c(2) + 2.4)])
    b = prog(t, S.c(3), 0.4)
    if b > 0:
        rrect(d, (SAFE[0] + 40, 1250, SAFE[2] - 40, 1350), 20, fill=fade((44, 38, 20), b))
        text(d, (CX, 1300), "= 60 % Rabatt", 60, AMBER, b, "mm", "Black")


def draw_updown(img, d, t, S):
    text_pop(d, (CX, 320), "+50 %, dann −50 %", t, S.c(0), 76, FG, "mm", "Black")
    a = prog(t, S.c(1), 0.4)
    text(d, (CX, 430), "Zurück auf null?", 56, MUTED, a * (1 - prog(t, S.c(1) + 2.0, 0.3)),
         "mm", "Bold")
    price_steps(d, t, [("Preis", P0, FG, S.c(1) + 1.2), ("+50 %", UP, RED, S.c(1) + 2.4),
                       ("−50 %", DOWN, AMBER, S.c(1) + 3.6)])


def draw_end(img, d, t, S):
    text_pop(d, (CX, 520), "Prozente rechnen", t, S.c(0), 76, FG, "mm", "Black")
    text_pop(d, (CX, 620), "immer vom", t, S.c(0) + 0.4, 76, FG, "mm", "Black")
    text_pop(d, (CX, 740), "aktuellen Wert", t, S.c(0) + 0.8, 90, AMBER, "mm", "Black")


def scenes():
    return [
        scene("sale", [
            ("Schlussverkauf: fünfzig Prozent reduziert, und an der Kasse nochmal zwanzig "
             "Prozent.",
             "Schlussverkauf: 50 % reduziert, und an der Kasse nochmal 20 %."),
            ("Macht siebzig Prozent Rabatt? Leider nein.", "Macht 70 % Rabatt? Leider nein."),
            ("Hundert Euro minus fünfzig Prozent sind fünfzig Euro. Davon zwanzig Prozent weg: "
             "vierzig Euro.",
             "100 € minus 50 % sind 50 €. Davon 20 % weg: 40 €."),
            ("Also sechzig Prozent Rabatt, nicht siebzig.", "Also 60 % Rabatt, nicht 70."),
        ], draw_sale, extra=0.3),
        scene("updown", [
            ("Noch fieser: Ein Preis steigt um fünfzig Prozent und fällt dann um fünfzig "
             "Prozent.",
             "Noch fieser: Ein Preis steigt um 50 % und fällt dann um 50 %."),
            ("Zurück auf null? Nein: Aus hundert werden hundertfünfzig Euro, und dann "
             "fünfundsiebzig.",
             "Zurück auf null? Nein: Aus 100 werden 150 €, und dann 75."),
        ], draw_updown, extra=0.6),
        scene("end", [
            "Prozente rechnen immer vom aktuellen Wert, nicht vom ursprünglichen.",
        ], draw_end, extra=0.8),
    ]
