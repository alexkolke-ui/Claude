"""Video 020: Erben und Schenken – wie viel ist steuerfrei? Freibeträge, Steuersätze, 10-Jahres-Regel, Inflation seit 2009.
Rechtsgrundlage: ErbStG §§ 14, 15, 16, 19 (Stand Dezember 2026; BVerfG-Verfahren 1 BvF 1/23 anhängig).
VPI: Bundesbank-Reihe BBDP1 (Destatis), Jahresdurchschnitt 2009 = 87,2; Oktober 2026 = 126,5 (2020 = 100)."""
from lib.engine import Scene
from lib.gfx import AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, card, ease_in_out, eur, fade, prog, rrect, text
from lib.longform import cards, fazit, footer, hook_two, numbered, outro, table, title

# ---------------------------------------------------------------- model (ErbStG)
FREIBETRAG = {"Ehepartner": 500_000, "Kind": 400_000, "Enkel": 200_000, "Eltern (Erbe)": 100_000,
              "Geschwister, Nichte": 20_000, "Lebensgefährte": 20_000}
STUFEN = [75_000, 300_000, 600_000, 6_000_000, 13_000_000, 26_000_000]
SAETZE = {1: [7, 11, 15, 19, 23, 27, 30], 2: [15, 20, 25, 30, 35, 40, 43], 3: [30, 30, 30, 30, 50, 50, 50]}


def steuer(erwerb, klasse):
    """§ 19 ErbStG inkl. Härteausgleich (§ 19 Abs. 3) auf den steuerpflichtigen Erwerb (auf volle 100 € abgerundet)."""
    x = erwerb // 100 * 100
    if x <= 0:
        return 0.0
    i = next((k for k, b in enumerate(STUFEN) if x <= b), len(STUFEN))
    s = x * SAETZE[klasse][i] / 100
    if i > 0:
        grenze = STUFEN[i - 1]
        vor = grenze * SAETZE[klasse][i - 1] / 100
        anteil = 0.5 if SAETZE[klasse][i] <= 30 else 0.75
        s = min(s, vor + anteil * (x - grenze))
    return s


VPI_2009, VPI_2026 = 87.2, 126.5
F = VPI_2026 / VPI_2009
KIND_HEUTE = FREIBETRAG["Kind"] * F
KIND_REAL = FREIBETRAG["Kind"] / F

BSP = [("Kind erbt 600.000 €", 600_000, "Kind", 1), ("Nichte erbt 70.000 €", 70_000, "Geschwister, Nichte", 2),
       ("Lebensgefährte erbt 300.000 €", 300_000, "Lebensgefährte", 3), ("Ehepartner erbt 300.000 €", 300_000,
                                                                        "Ehepartner", 1)]
ERG = [(lab, e, steuer(e - FREIBETRAG[w], k)) for lab, e, w, k in BSP]
ZEHN = 2 * FREIBETRAG["Kind"] * 3                 # beide Eltern, alle 10 Jahre, über 30 Jahre

# Every number spoken in the narration is checked here.
assert [s for _, _, s in ERG] == [22_000, 7_500, 84_000, 0]
assert steuer(1_000_000 - 400_000, 1) == 90_000
assert round(F, 2) == 1.45 and round(KIND_HEUTE, -4) == 580_000 and round(KIND_REAL, -3) == 276_000
assert ZEHN == 2_400_000 and 0.30 < 1 - 1 / F < 0.34                 # "rund ein Drittel entwertet"

SRC = "Erbschaftsteuer- und Schenkungsteuergesetz (§§ 14, 15, 16, 19 ErbStG), Stand Dezember 2026"


def k(v):
    return eur(v)


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    hook_two(d, t, S, "Erben: Wie viel ist steuerfrei?",
             (1, "Ehepartner erbt 300.000 €", "0 €", "Steuer", GREEN),
             (2, "Lebensgefährte erbt 300.000 €", eur(ERG[2][2]), "Steuer", RED),
             (3, "Freibeträge, Steuersätze und die 10-Jahres-Regel"), SRC)


def draw_freibetraege(img, d, t, S):
    title(d, t, "Die Freibeträge", S.c(0), "je Person, die etwas bekommt – beim Erben und beim Schenken")
    rows = [(S.c(1), [("Ehepartner, eingetr. Lebenspartner", FG), (k(FREIBETRAG["Ehepartner"]), GREEN)], GREEN),
            (S.c(2), [("Kinder, Stiefkinder", FG), (k(FREIBETRAG["Kind"]), GREEN)], GREEN),
            (S.c(3), [("Enkel", FG), (k(FREIBETRAG["Enkel"]), BLUE)], BLUE),
            (S.c(4), [("Eltern (nur beim Erben)", FG), (k(FREIBETRAG["Eltern (Erbe)"]), BLUE)], BLUE),
            (S.c(5), [("Geschwister, Lebensgefährten, andere", FG), (k(20_000), RED)], RED)]
    table(d, t, rows, [(290, "Wer bekommt etwas?", "lm"), (1450, "Freibetrag", "mm")], y0=290, row_h=115)
    footer(d, prog(t, S.c(1), 0.5), "§ 16 ErbStG · zusätzlich Versorgungsfreibeträge für Ehepartner und Kinder (§ 17)")


def draw_saetze(img, d, t, S):
    title(d, t, "Was darüber liegt, wird besteuert", S.c(0), "Steuersatz nach Steuerklasse und Höhe (Auszug)")
    rows = [(S.c(1), [("Steuerklasse I", FG), ("Ehepartner, Kinder, Enkel", MUTED), ("7 – 30 %", GREEN)], GREEN),
            (S.c(2), [("Steuerklasse II", FG), ("Geschwister, Nichten", MUTED), ("15 – 43 %", AMBER)],
             AMBER),
            (S.c(3), [("Steuerklasse III", FG), ("Lebensgefährten, alle anderen", MUTED), ("30 – 50 %", RED)], RED)]
    table(d, t, rows, [(290, "Klasse", "lm"), (980, "Wer (Beispiele)", "mm"), (1520, "Steuersatz", "mm")], y0=320, row_h=140)
    a = prog(t, S.c(4), 0.5)
    text(d, (290, 820), "bis 75.000 € steuerpflichtiger Erwerb: 7 % / 15 % / 30 %", 34, FG, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "§§ 15, 19 ErbStG")


def draw_beispiele(img, d, t, S):
    title(d, t, "Vier Beispiele", S.c(0), "Erbe minus Freibetrag, darauf der Steuersatz")
    rows = []
    for i, (lab, e, st) in enumerate(ERG):
        col = GREEN if st == 0 else AMBER if st < 30_000 else RED
        rows.append((S.c(1 + i), [(lab, FG), (eur(st), col)], col))
    table(d, t, rows, [(290, "Fall", "lm"), (1450, "Erbschaftsteuer", "mm")], y0=300, row_h=130)
    footer(d, prog(t, S.c(1), 0.5), "Rechnung nach § 19 ErbStG, ohne Versorgungsfreibetrag und Hausrat-Freibeträge")


def draw_zehn(img, d, t, S):
    title(d, t, "Die 10-Jahres-Regel", S.c(0), "Freibeträge gelten alle 10 Jahre neu (§ 14 ErbStG)")
    for i, (st, yr, lab) in enumerate(((S.c(2), "heute", "400.000 € je Elternteil"), (S.c(2) + 0.8, "in 10 Jahren",
                                                                                     "wieder 400.000 €"),
                                       (S.c(2) + 1.6, "in 20 Jahren", "wieder 400.000 €"))):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 490
        card(d, (x0, 260, x0 + 440, 470), a, GREEN)
        text(d, (x0 + 220, 320), yr, 32, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 220, 400), lab, 32, FG, a, "mm", "Black")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        rrect(d, (250, 560, 1670, 680), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 620), "Beide Eltern, über 30 Jahre: bis zu 2,4 Mio. € steuerfrei je Kind", 40, AMBER, a, "mm",
             "Black")
    a = prog(t, S.c(4), 0.5)
    text(d, (250, 780), "Achtung: Was innerhalb von 10 Jahren vor dem Erbfall verschenkt wurde, wird zusammengerechnet.",
         30, MUTED, a, "lm", "Medium")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_inflation(img, d, t, S):
    title(d, t, "Seit 2009 nicht erhöht", S.c(0), "Freibetrag für Kinder und Inflation")
    for i, (ci, lab, v, sub, col) in enumerate(((1, "Freibetrag heute", 400_000, "unverändert seit 2009", GRAY),
                                                (2, "nötig für Kaufkraft von 2009", KIND_HEUTE, "+45 % Preise", AMBER))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 270, x0 + 600, 570), a, col)
        text(d, (x0 + 300, 330), lab, 32, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 440), eur(round(v, -4)), 76, col, a, "mm", "Black")
        text(d, (x0 + 300, 520), sub, 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.5)
    text(d, (W / 2, 680), f"In Kaufkraft von 2009 sind 400.000 € heute nur noch rund {eur(round(KIND_REAL, -3))} wert.",
         36, FG, a, "mm", "Bold")
    a = prog(t, S.c(4), 0.5)
    text(d, (W / 2, 770), "Das Bundesverfassungsgericht prüft die Erbschaftsteuer – Urteil erwartet 2027.", 34, AMBER,
         a, "mm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "VPI Destatis (via Bundesbank): 2009 = 87,2 · Okt. 2026 = 126,5 · BVerfG 1 BvF 1/23")


def draw_haus(img, d, t, S):
    title(d, t, "Sonderfall Familienheim", S.c(0), "§ 13 ErbStG")
    cards(d, t, [(S.c(1), "Ehepartner erbt das selbst bewohnte Haus", "steuerfrei – wenn er oder sie 10 Jahre darin wohnen bleibt",
                  GREEN),
                 (S.c(2), "Kinder erben das Elternhaus", "steuerfrei bis 200 m² Wohnfläche – auch hier: 10 Jahre selbst bewohnen",
                  BLUE),
                 (S.c(3), "Wer vorher auszieht oder verkauft", "dem kann die Steuer nachträglich berechnet werden", RED)],
          y0=260, h=170, gap=30)
    footer(d, prog(t, S.c(1), 0.5), "§ 13 Abs. 1 Nr. 4b und 4c ErbStG · Ausnahmen bei zwingenden Gründen")


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Vereinfachte Beispiele", "Ohne Versorgungsfreibeträge, Hausrat, Betriebsvermögen und Bewertungsfragen."),
                       (2, "Reform möglich", "Urteil des Bundesverfassungsgerichts voraussichtlich 2027."),
                       (3, "Keine Beratung", "Bei größeren Summen lohnt sich steuerliche Beratung.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Erben und Schenken", [
        (1, GREEN, "Familie:", "Ehepartner 500.000 €, Kinder 400.000 € – alle 10 Jahre neu"),
        (2, RED, "Ohne Trauschein:", "nur 20.000 € Freibetrag und mindestens 30 % Steuer"),
        (3, AMBER, "Seit 2009 eingefroren:", "Inflation hat die Freibeträge um ein Drittel entwertet")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Weihnachtsgeld:", "Was netto bleibt", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Zwei Menschen erben jeweils dreihunderttausend Euro von ihrem Partner.",
            "Die Ehefrau zahlt darauf null Euro Steuern.",
            "Der Lebensgefährte, ohne Trauschein, zahlt vierundachtzigtausend Euro.",
            "Wir rechnen nach, wie viel beim Erben und Schenken steuerfrei ist, und warum die Freibeträge immer weniger wert sind.",
        ], draw_hook),
        Scene("freibetraege", [
            "Zuerst die Freibeträge. Sie gelten für jede Person, die etwas bekommt, beim Erben genauso wie beim Schenken.",
            "Ehepartner und eingetragene Lebenspartner: fünfhunderttausend Euro.",
            "Kinder und Stiefkinder: vierhunderttausend Euro, und zwar von jedem Elternteil.",
            "Enkel: zweihunderttausend Euro.",
            "Eltern, wenn sie von ihren Kindern erben: hunderttausend Euro.",
            "Und alle anderen, also Geschwister, Nichten, Neffen und auch Lebensgefährten ohne Trauschein: nur zwanzigtausend Euro.",
        ], draw_freibetraege),
        Scene("saetze", [
            "Was über dem Freibetrag liegt, wird besteuert. Wie hoch, hängt von der Steuerklasse und vom Betrag ab.",
            "Steuerklasse eins, also Ehepartner, Kinder und Enkel: sieben bis dreißig Prozent.",
            "Steuerklasse zwei, zum Beispiel Geschwister und Nichten: fünfzehn bis dreiundvierzig Prozent.",
            "Steuerklasse drei, dazu gehören auch Lebensgefährten: dreißig bis fünfzig Prozent.",
            "Bis fünfundsiebzigtausend Euro steuerpflichtigem Erbe sind es sieben, fünfzehn oder dreißig Prozent.",
        ], draw_saetze),
        Scene("beispiele", [
            "Vier Beispiele.",
            "Ein Kind erbt sechshunderttausend Euro. Nach dem Freibetrag bleiben zweihunderttausend steuerpflichtig, mit elf Prozent sind das zweiundzwanzigtausend Euro Steuer.",
            "Eine Nichte erbt siebzigtausend Euro. Nach zwanzigtausend Freibetrag zahlt sie fünfzehn Prozent auf fünfzigtausend, also siebentausendfünfhundert Euro.",
            "Ein Lebensgefährte erbt dreihunderttausend Euro. Nach zwanzigtausend Freibetrag dreißig Prozent auf zweihundertachtzigtausend: vierundachtzigtausend Euro.",
            "Die Ehefrau mit derselben Erbschaft zahlt null Euro.",
        ], draw_beispiele),
        Scene("zehn", [
            "Und beim Schenken gibt es einen wichtigen Hebel: die Zehn-Jahres-Regel.",
            "Die Freibeträge gelten nicht einmal im Leben, sondern alle zehn Jahre neu.",
            "Eltern können jedem Kind also alle zehn Jahre vierhunderttausend Euro steuerfrei schenken, und zwar jeder Elternteil.",
            "Über dreißig Jahre sind das bei beiden Eltern bis zu zwei Komma vier Millionen Euro pro Kind, ohne Steuer.",
            "Aber Achtung: Was innerhalb von zehn Jahren vor dem Erbfall verschenkt wurde, wird mit dem Erbe zusammengerechnet.",
        ], draw_zehn),
        Scene("inflation", [
            "Jetzt der Rechenweg-Teil: Die Freibeträge wurden seit zweitausendneun nicht mehr erhöht.",
            "Der Freibetrag für Kinder liegt seitdem bei vierhunderttausend Euro.",
            "Die Verbraucherpreise sind seitdem um fünfundvierzig Prozent gestiegen. Um die Kaufkraft von damals zu halten, müsste der Freibetrag heute bei rund fünfhundertachtzigtausend Euro liegen.",
            "Umgekehrt: In Kaufkraft von zweitausendneun sind vierhunderttausend Euro heute nur noch rund zweihundertsechsundsiebzigtausend wert.",
            "Das Bundesverfassungsgericht prüft die Erbschaftsteuer gerade. Ein Urteil wird für zweitausendsiebenundzwanzig erwartet.",
        ], draw_inflation),
        Scene("haus", [
            "Ein Sonderfall ist das Familienheim.",
            "Erbt der Ehepartner das selbst bewohnte Haus, ist es steuerfrei, wenn er oder sie zehn Jahre darin wohnen bleibt.",
            "Kinder können das Elternhaus bis zweihundert Quadratmeter Wohnfläche steuerfrei erben, wenn sie selbst einziehen und es zehn Jahre bewohnen.",
            "Wer vorher auszieht oder verkauft, dem kann die Steuer nachträglich berechnet werden.",
        ], draw_haus),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Unsere Beispiele sind vereinfacht. Versorgungsfreibeträge, Hausrat, Betriebsvermögen und die Bewertung von Immobilien haben wir weggelassen.",
            "Zweitens: Das Bundesverfassungsgericht entscheidet voraussichtlich zweitausendsiebenundzwanzig. Danach kann sich viel ändern.",
            "Drittens: Das hier ist keine Beratung. Bei größeren Summen lohnt sich eine steuerliche Beratung.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "In der Familie ist viel steuerfrei: fünfhunderttausend Euro für Ehepartner, vierhunderttausend für Kinder, und das alle zehn Jahre neu.",
            "Ohne Trauschein gibt es dagegen nur zwanzigtausend Euro Freibetrag und mindestens dreißig Prozent Steuer.",
            "Und weil die Freibeträge seit zweitausendneun eingefroren sind, hat die Inflation sie um rund ein Drittel entwertet.",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Regeln.",
            "Alle Werte und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Warum dir vom Weihnachtsgeld nur gut die Hälfte bleibt.",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
