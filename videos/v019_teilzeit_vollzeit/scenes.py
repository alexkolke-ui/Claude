"""Video 019: Teilzeit oder Vollzeit – was kostet dich jede Stunde weniger, heute und in der Rente?
Lohnsteuer: BMF-PAP 2026 (lib/lohn2026.py); Rente: Rentenwert 42,52 € (ab 1.7.2026), vorläufiges Durchschnittsentgelt
2026 51.944 € (wie v010). Rechte: §§ 8, 9a TzBfG."""
from lib.engine import Scene
from lib.gfx import AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, card, ease_in_out, eur, fade, prog, rrect, text
from lib.lohn2026 import netto_monat
from lib.longform import cards, fazit, footer, hook_two, numbered, outro, table, title

# ---------------------------------------------------------------- model
VZ_STD, VZ_BRUTTO = 40, 3500
RW, DE = 42.52, 51944
STUNDEN = [40, 32, 30, 24]
ROWS = []
for h in STUNDEN:
    b = round(VZ_BRUTTO * h / VZ_STD, 2)
    r = netto_monat(b)
    ROWS.append(dict(h=h, brutto=b, netto=r["Netto"], lst=r["LSt"], net_h=r["Netto"] / (h * 52 / 12),
                     rente_jahr=b * 12 / DE * RW))
R = {r["h"]: r for r in ROWS}
VZ_N = R[40]["netto"]
SHARE = {h: R[h]["netto"] / VZ_N for h in STUNDEN}
PRO_STD = (VZ_N - R[30]["netto"]) / 10                      # netto je Wochenstunde weniger (40 -> 30)
BRUTTO_PRO_STD = VZ_BRUTTO / VZ_STD
LST_DROP = 1 - R[30]["lst"] / R[40]["lst"]
RENTE_JAHR_MINUS = R[40]["rente_jahr"] - R[30]["rente_jahr"]
RENTE_10 = RENTE_JAHR_MINUS * 10
RENTE_10_SUMME = round(RENTE_10, 2) * 12 * 20               # 20 Jahre Rentenbezug (Annahme)
NETTO_10 = (VZ_N - R[30]["netto"]) * 120
FREI_10 = 10 * 52 * 10                                       # 10 h/Woche × 52 Wochen × 10 Jahre
PREIS_STUNDE = NETTO_10 / FREI_10

# Every number spoken in the narration is checked here.
assert VZ_N == 2333.25 and R[30]["netto"] == 1840.92 and R[32]["netto"] == 1941.00 and R[24]["netto"] == 1535.75
assert round(SHARE[30] * 100) == 79 and round(SHARE[32] * 100) == 83 and round(SHARE[24] * 100) == 66
assert R[24]["brutto"] > 2000                                 # oberhalb des Midijob-Übergangsbereichs
assert R[40]["lst"] == 405.50 and R[30]["lst"] == 213.16 and round(LST_DROP * 100) == 47
assert round(PRO_STD) == 49 and BRUTTO_PRO_STD == 87.5
assert round(R[40]["net_h"], 2) == 13.46 and round(R[30]["net_h"], 2) == 14.16 and round(R[24]["net_h"], 2) == 14.77
assert round(RENTE_JAHR_MINUS, 2) == 8.60 and round(RENTE_10) == 86 and round(RENTE_10_SUMME, -2) == 20600
assert round((1 - SHARE[30]) * 100) == 21 and 480 < VZ_N - R[30]["netto"] < 500
assert round(R[40]["rente_jahr"], 2) == 34.38 and round(R[30]["rente_jahr"], 2) == 25.79
assert round(NETTO_10, -1) == 59080 and FREI_10 == 5200 and round(PREIS_STUNDE, 2) == 11.36

SRC = "Vollzeit 40 h, 3.500 € brutto · Steuerklasse I, kinderlos, ohne Kirchensteuer · Lohnsteuer BMF-PAP 2026"


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    hook_two(d, t, S, "Von 40 auf 30 Stunden",
             (1, "weniger Arbeitszeit", "−25 %", "10 Stunden pro Woche", BLUE),
             (2, "weniger Netto", f"−{100 * (1 - SHARE[30]):.0f} %", f"{eur(VZ_N - R[30]['netto'])} im Monat", GREEN),
             (3, "Und was kostet es dich in der Rente?"), SRC)


def draw_tabelle(img, d, t, S):
    title(d, t, "Was netto bleibt", S.c(0), "3.500 € brutto bei 40 Stunden, anteilig gekürzt")
    rows = []
    starts = {40: S.c(1), 32: S.c(2), 30: S.c(3), 24: S.c(4)}
    for h in STUNDEN:
        r = R[h]
        col = BLUE if h == 40 else GREEN if h == 30 else GRAY
        rows.append((starts[h], [(f"{h} Stunden", FG), (eur(r["brutto"]), MUTED), (eur(r["netto"], 2), col),
                                 (f"{100 * SHARE[h]:.0f} %", col)], col))
    table(d, t, rows, [(290, "Arbeitszeit", "lm"), (820, "brutto", "mm"), (1170, "netto", "mm"),
                       (1500, "vom Vollzeit-Netto", "mm")], y0=300, row_h=125)
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_warum(img, d, t, S):
    title(d, t, "Warum das Netto langsamer sinkt", S.c(0), "Lohnsteuer pro Monat")
    for i, (ci, lab, v, col) in enumerate(((1, "40 Stunden", R[40]["lst"], RED), (2, "30 Stunden", R[30]["lst"], AMBER))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        y = 300 + i * 200
        text(d, (250, y + 40), lab, 40, FG, a, "lm", "Bold")
        w = 850 * v / R[40]["lst"] * prog(t, S.c(ci), 1.0, ease_in_out)
        rrect(d, (600, y, 600 + w, y + 80), 12, fill=fade(col, a))
        text(d, (600 + w + 20, y + 40), eur(v, 2), 44, col, a, "lm", "Black")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        rrect(d, (250, 760, 1670, 880), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 820), f"25 % weniger Gehalt – aber {100 * LST_DROP:.0f} % weniger Lohnsteuer", 40, AMBER, a,
             "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_stunde(img, d, t, S):
    title(d, t, "Was kostet eine Wochenstunde weniger?", S.c(0))
    for i, (ci, lab, val, sub, col) in enumerate(((1, "brutto", eur(BRUTTO_PRO_STD, 2), "pro Monat", GRAY),
                                                  (2, "netto", f"≈ {eur(round(PRO_STD))}", "pro Monat", GREEN))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 250, x0 + 600, 530), a, col)
        text(d, (x0 + 300, 310), lab, 34, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 410), val, 84, col, a, "mm", "Black")
        text(d, (x0 + 300, 490), sub, 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        text(d, (250, 640), "Netto pro Arbeitsstunde", 34, MUTED, a, "lm", "SemiBold")
        for j, h in enumerate((40, 30, 24)):
            text(d, (250 + j * 480, 720), f"{h} h: {eur(R[h]['net_h'], 2)}", 46, BLUE if h == 40 else GREEN, a, "lm",
                 "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_rente(img, d, t, S):
    title(d, t, "Und in der Rente?", S.c(0), "Gesetzliche Rente, heutige Werte, brutto")
    rows = [(S.c(1), "Ein Jahr mit 40 Stunden bringt", eur(R[40]["rente_jahr"], 2), BLUE),
            (S.c(1) + 1.2, "Ein Jahr mit 30 Stunden bringt", eur(R[30]["rente_jahr"], 2), GREEN),
            (S.c(2), "Minus je Teilzeitjahr", "−" + eur(RENTE_JAHR_MINUS, 2), RED),
            (S.c(3), "Nach 10 Jahren Teilzeit", "≈ −" + eur(round(RENTE_10)), RED)]
    for i, (st, lab, val, col) in enumerate(rows):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 280 + i * 120
        text(d, (300, y), lab, 38, FG, a, "lm", "SemiBold")
        text(d, (1620, y), val + " Rente/Monat", 44, col, a, "rm", "Black")
    a = prog(t, S.c(4), 0.5)
    if a > 0:
        rrect(d, (300, 800, 1620, 900), 20, fill=fade((26, 35, 56), a))
        text(d, (W / 2, 850), "Bei 20 Jahren Rentenbezug: rund 20.600 € weniger Rente", 38, AMBER, a, "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), "Rentenwert 42,52 € · vorläufiges Durchschnittsentgelt 2026: 51.944 € · ohne künftige Rentenanpassungen")


def draw_bilanz(img, d, t, S):
    title(d, t, "Die Bilanz nach 10 Jahren mit 30 Stunden", S.c(0))
    items = [(S.c(1), "Weniger Netto", "≈ " + eur(round(NETTO_10, -1)), RED),
             (S.c(2), "Mehr Freizeit", f"{FREI_10:,} Stunden".replace(",", "."), GREEN),
             (S.c(3), "Preis einer freien Stunde", eur(PREIS_STUNDE, 2), AMBER)]
    for i, (st, lab, val, col) in enumerate(items):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 490
        card(d, (x0, 280, x0 + 440, 560), a, col)
        text(d, (x0 + 220, 350), lab, 32, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 220, 460), val, 56, col, a, "mm", "Black")
    a = prog(t, S.c(4), 0.5)
    text(d, (250, 680), "Dazu: rund 86 € weniger Rente pro Monat.", 38, FG, a, "lm", "Bold")
    a = prog(t, S.c(5), 0.5)
    text(d, (250, 760), "Ob sich das lohnt, ist keine Rechen-, sondern eine Lebensfrage.", 38, AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_recht(img, d, t, S):
    title(d, t, "Deine Rechte", S.c(0), "Teilzeit- und Befristungsgesetz")
    cards(d, t, [(S.c(1), "Teilzeit (§ 8 TzBfG)", "mehr als 15 Beschäftigte, länger als 6 Monate im Betrieb, Antrag 3 Monate vorher", BLUE),
                 (S.c(2), "Brückenteilzeit (§ 9a TzBfG)", "befristet 1 bis 5 Jahre, mit Rückkehr zur alten Stundenzahl – ab mehr als 45 Beschäftigten", GREEN),
                 (S.c(3), "Die Teilzeitfalle", "Unbefristete Teilzeit: kein Anspruch, später wieder aufzustocken", RED)],
          y0=250, h=170, gap=30)
    footer(d, prog(t, S.c(1), 0.5), "Teilzeit- und Befristungsgesetz (TzBfG) · Arbeitgeber kann aus betrieblichen Gründen ablehnen")


def draw_fragen(img, d, t, S):
    title(d, t, "5 Fragen vor dem Antrag", S.c(0))
    cards(d, t, [(S.c(1), "1. Befristet oder unbefristet?", "Brückenteilzeit sichert den Weg zurück", BLUE),
                 (S.c(2), "2. Wie verteilen sich die Stunden?", "weniger Tage oder kürzere Tage – davon hängt z. B. der Urlaub ab", GREEN),
                 (S.c(3), "3. Was passiert mit Extras?", "Betriebsrente, Bonus, Dienstrad: oft anteilig", AMBER),
                 (S.c(4), "4. Wie werden Überstunden behandelt?", "Ab wann gibt es Zuschläge, wie wird Mehrarbeit ausgeglichen?", VIOLET),
                 (S.c(5), "5. Was bedeutet es für die Rente?", "Renteninformation der DRV prüfen", RED)],
          y0=220, h=125, gap=15)


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Ein Beispiel, kein Rechner", "Steuerklasse I, kinderlos, ohne Kirchensteuer – bei dir kann es anders aussehen."),
                       (2, "Unter 2.000 € brutto gilt mehr", "Im Midijob-Bereich sinken die Sozialabgaben – das ist hier nicht gerechnet."),
                       (3, "Rente in heutigen Werten", "Ohne künftige Rentenerhöhungen und ohne Kranken- und Pflegeversicherung im Alter.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Teilzeit oder Vollzeit?", [
        (1, GREEN, "Netto:", "30 Stunden: 79 % vom Vollzeit-Netto"),
        (2, AMBER, "Eine Wochenstunde weniger:", "rund 49 € netto im Monat"),
        (3, RED, "Rente:", "10 Teilzeitjahre: rund 86 € weniger pro Monat")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Wie viel bleibt dir", "von deinem Gehalt?", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Von vierzig auf dreißig Stunden pro Woche.",
            "Das sind fünfundzwanzig Prozent weniger Arbeitszeit.",
            "Aber nur einundzwanzig Prozent weniger Netto, knapp fünfhundert Euro im Monat.",
            "Wir rechnen nach, warum das so ist, was jede Stunde kostet und was Teilzeit für deine Rente bedeutet.",
        ], draw_hook),
        Scene("tabelle", [
            "Unser Beispiel: Vollzeit mit vierzig Stunden und dreitausendfünfhundert Euro brutto, Steuerklasse eins, keine Kinder.",
            "Netto bleiben zweitausenddreihundertdreiunddreißig Euro fünfundzwanzig.",
            "Mit zweiunddreißig Stunden, also einer Viertagewoche mit achtzig Prozent Gehalt, sind es eintausendneunhunderteinundvierzig Euro. Dreiundachtzig Prozent vom Vollzeit-Netto.",
            "Mit dreißig Stunden eintausendachthundertvierzig Euro zweiundneunzig. Neunundsiebzig Prozent.",
            "Und mit vierundzwanzig Stunden eintausendfünfhundertfünfunddreißig Euro fünfundsiebzig. Sechsundsechzig Prozent, bei sechzig Prozent der Arbeitszeit.",
        ], draw_tabelle),
        Scene("warum", [
            "Warum sinkt das Netto langsamer als die Arbeitszeit?",
            "Bei vierzig Stunden zahlst du vierhundertfünf Euro fünfzig Lohnsteuer im Monat.",
            "Bei dreißig Stunden nur noch zweihundertdreizehn Euro sechzehn.",
            "Fünfundzwanzig Prozent weniger Gehalt, aber siebenundvierzig Prozent weniger Lohnsteuer. Das ist die Steuerprogression: Wer weniger verdient, zahlt auch prozentual weniger Steuern.",
        ], draw_warum),
        Scene("stunde", [
            "Was kostet dich also eine Stunde weniger pro Woche?",
            "Brutto sind es siebenundachtzig Euro fünfzig im Monat.",
            "Netto nur rund neunundvierzig Euro.",
            "Pro Arbeitsstunde verdienst du in Teilzeit sogar mehr netto: dreizehn Euro sechsundvierzig bei Vollzeit, vierzehn Euro sechzehn bei dreißig Stunden und vierzehn Euro siebenundsiebzig bei vierundzwanzig Stunden.",
        ], draw_stunde),
        Scene("rente", [
            "Und was bedeutet Teilzeit für die Rente?",
            "Ein Jahr Vollzeit bringt in unserem Beispiel vierunddreißig Euro achtunddreißig Monatsrente, ein Jahr mit dreißig Stunden fünfundzwanzig Euro neunundsiebzig.",
            "Jedes Teilzeitjahr kostet also acht Euro sechzig Rente im Monat, ein Leben lang.",
            "Nach zehn Jahren Teilzeit sind es rund sechsundachtzig Euro weniger Rente pro Monat, in heutigen Werten.",
            "Wer zwanzig Jahre Rente bezieht, bekommt dadurch insgesamt rund zwanzigtausendsechshundert Euro weniger.",
        ], draw_rente),
        Scene("bilanz", [
            "Die Bilanz nach zehn Jahren mit dreißig statt vierzig Stunden.",
            "Du hast rund neunundfünfzigtausendachtzig Euro weniger netto verdient.",
            "Dafür hattest du fünftausendzweihundert Stunden mehr Freizeit.",
            "Jede freie Stunde hat dich also rund elf Euro sechsunddreißig netto gekostet.",
            "Dazu kommen rund sechsundachtzig Euro weniger Rente pro Monat.",
            "Ob sich das lohnt, ist keine Rechenfrage, sondern eine Lebensfrage. Aber jetzt weißt du, was sie kostet.",
        ], draw_bilanz),
        Scene("recht", [
            "Was sind deine Rechte?",
            "Einen Anspruch auf Teilzeit hast du, wenn dein Arbeitgeber mehr als fünfzehn Beschäftigte hat und du länger als sechs Monate dabei bist. Den Antrag stellst du spätestens drei Monate vorher.",
            "Bei mehr als fünfundvierzig Beschäftigten gibt es die Brückenteilzeit: befristet für ein bis fünf Jahre, danach kehrst du zu deiner alten Stundenzahl zurück.",
            "Und hier lauert die Teilzeitfalle: Bei unbefristeter Teilzeit hast du keinen Anspruch, später wieder aufzustocken.",
        ], draw_recht),
        Scene("fragen", [
            "Bevor du einen Antrag stellst, klär diese fünf Fragen.",
            "Erstens: befristet oder unbefristet? Nur die Brückenteilzeit sichert dir den Weg zurück.",
            "Zweitens: Wie verteilen sich die Stunden? Weniger Tage oder kürzere Tage, davon hängt zum Beispiel die Zahl deiner Urlaubstage ab.",
            "Drittens: Was passiert mit Extras wie Betriebsrente, Bonus oder Dienstrad? Oft werden sie anteilig gekürzt.",
            "Viertens: Wie werden Überstunden behandelt?",
            "Und fünftens: Was bedeutet es für deine Rente? Ein Blick in die Renteninformation der Rentenversicherung hilft.",
        ], draw_fragen),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Das ist ein Beispiel, kein Rechner. Mit anderer Steuerklasse oder mit Kindern sieht es anders aus.",
            "Zweitens: Unter zweitausend Euro brutto liegt man im sogenannten Übergangsbereich. Dort sinken die Sozialabgaben zusätzlich, das haben wir hier nicht gerechnet.",
            "Drittens: Die Rente ist in heutigen Werten gerechnet, ohne künftige Rentenerhöhungen und ohne Kranken- und Pflegeversicherung im Alter.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "Weniger Arbeitszeit heißt weniger Netto, aber weniger als gedacht: Mit dreißig Stunden bleiben neunundsiebzig Prozent.",
            "Eine Wochenstunde weniger kostet in unserem Beispiel rund neunundvierzig Euro netto im Monat.",
            "Dafür kostet jedes Teilzeitjahr dauerhaft Rente. Nach zehn Jahren rund sechsundachtzig Euro pro Monat.",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Regeln.",
            "Alle Werte, Annahmen und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Wie viel bleibt dir von deinem Gehalt? Brutto und netto nachgerechnet.",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
