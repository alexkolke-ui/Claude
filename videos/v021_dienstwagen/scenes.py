"""Video 021: Dienstwagen oder Gehaltserhöhung? Geldwerter Vorteil, Netto, Gehaltsumwandlung, E-Auto vs. Verbrenner.
Regeln: § 8 Abs. 2 Satz 2–5 EStG, § 6 Abs. 1 Nr. 4 EStG (1 % / 0,5 % / 0,25 %, 0,03 % bzw. 0,002 % je km).
Sozialversicherung: vorläufige Rechengrößen 2027; Lohnsteuer: BMF-PAP 2026 als Näherung (lib/lohn2026.py)."""
import lib.lohn2026 as L
from lib.engine import Scene
from lib.gfx import AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, card, ease_in_out, eur, fade, prog, rrect, text
from lib.longform import cards, fazit, footer, hook_two, numbered, outro, table, title

L.rechengroessen_2027()

# ---------------------------------------------------------------- model
B, BLP, KM = 5000, 50_000, 20
RAISE = 400


def netto(b):
    return L.netto_monat(b)["Netto"]


def gwv(blp_faktor, tage=None):
    basis = BLP * blp_faktor                        # E-Auto: ein Viertel des Listenpreises
    privat = basis * 0.01
    weg = basis * 0.0003 * KM if tage is None else basis * 0.00002 * KM * tage / 12
    return privat, weg


PV_V, WEG_V = gwv(1.0)
PV_E, WEG_E = gwv(0.25)
G_V, G_E = PV_V + WEG_V, PV_E + WEG_E
N0, N_RAISE = netto(B), netto(B + RAISE)


def mit_auto(g, verzicht=0.0):
    return round(netto(B - verzicht + g) - g, 2)


C_V, C_E = mit_auto(G_V), mit_auto(G_E)
KOST_V, KOST_E = round(N0 - C_V, 2), round(N0 - C_E, 2)
GAP_V, GAP_E = round(N_RAISE - C_V, 2), round(N_RAISE - C_E, 2)
U_V, U_E = round(N0 - mit_auto(G_V, RAISE), 2), round(N0 - mit_auto(G_E, RAISE), 2)
PV2, WEG2 = gwv(1.0, tage=90)
C_V90 = mit_auto(PV2 + WEG2)
SPAR90 = round(C_V90 - C_V, 2)

# Every number spoken in the narration is checked here.
assert (PV_V, round(WEG_V), G_V) == (500, 300, 800) and (PV_E, round(WEG_E), G_E) == (125, 75, 200)
assert N0 == 3130.09 and round(N_RAISE - N0, 2) == 202.50
assert KOST_V == 399.34 and KOST_E == 98.25 and round(GAP_V) == 602 and round(GAP_E) == 301
assert round(U_V) == 598 and round(U_E) == 303
assert round(WEG2) == 150 and round(SPAR90) == 76

SRC = "Beispiel: 5.000 € brutto, Listenpreis 50.000 €, 20 km Arbeitsweg · StKl I, kinderlos · SV 2027 vorläufig, LSt-Tarif 2026"


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    hook_two(d, t, S, "Dienstwagen oder Gehaltserhöhung?",
             (1, "400 € mehr Gehalt", f"+{eur(N_RAISE - N0, 2)}", "netto im Monat", BLUE),
             (2, "Dienstwagen (Verbrenner)", f"−{eur(KOST_V, 2)}", "Netto weniger im Monat", RED),
             (3, "Verbrenner, E-Auto oder Gehaltsumwandlung?"), SRC)


def draw_gwv(img, d, t, S):
    title(d, t, "Der geldwerte Vorteil", S.c(0), "monatlich, Bruttolistenpreis 50.000 €, 20 km einfache Strecke")
    rows = [(S.c(2), [("Privatnutzung", FG), ("1 % → 500 €", RED), ("0,25 % → 125 €", GREEN)], GRAY),
            (S.c(3), [("Arbeitsweg", FG), ("0,03 % × 20 km → 300 €", RED), ("0,03 % × 20 km → 75 €", GREEN)], GRAY),
            (S.c(4), [("Gesamt", FG), ("800 €", RED), ("200 €", GREEN)], AMBER)]
    table(d, t, rows, [(290, "", "lm"), (900, "Verbrenner", "mm"), (1420, "E-Auto (bis 100.000 €)", "mm")], y0=320,
          row_h=140)
    a = prog(t, S.c(5), 0.5)
    text(d, (290, 820), "Das ist kein Geld, das du bekommst – sondern ein Betrag, auf den du Abgaben zahlst.", 34,
         AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "§ 6 Abs. 1 Nr. 4, § 8 Abs. 2 EStG · Listenpreis inkl. Sonderausstattung")


def draw_netto(img, d, t, S):
    title(d, t, "Was netto auf dem Konto landet", S.c(0), "5.000 € brutto, Arbeitgeber trägt alle Autokosten")
    rows = [(S.c(1), [("Ohne Dienstwagen", FG), (eur(N0, 2), FG), ("–", MUTED)], GRAY),
            (S.c(2), [("Mit Verbrenner", FG), (eur(C_V, 2), RED), (f"−{eur(KOST_V, 2)}", RED)], RED),
            (S.c(3), [("Mit E-Auto", FG), (eur(C_E, 2), GREEN), (f"−{eur(KOST_E, 2)}", GREEN)], GREEN),
            (S.c(4), [("400 € mehr Gehalt", FG), (eur(N_RAISE, 2), BLUE), (f"+{eur(N_RAISE - N0, 2)}", BLUE)],
             BLUE)]
    table(d, t, rows, [(290, "Variante", "lm"), (1000, "netto", "mm"), (1450, "Unterschied", "mm")], y0=300,
          row_h=130)
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_schwelle(img, d, t, S):
    title(d, t, "Ab wann lohnt sich der Dienstwagen?", S.c(0), "gegenüber 400 € mehr Gehalt")
    for i, (ci, lab, v, col) in enumerate(((1, "Verbrenner", GAP_V, RED), (2, "E-Auto", GAP_E, GREEN))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 270, x0 + 600, 590), a, col)
        text(d, (x0 + 300, 330), lab, 36, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 440), f"≈ {eur(round(v))}", 80, col, a, "mm", "Black")
        text(d, (x0 + 300, 530), "weniger auf dem Konto pro Monat", 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        rrect(d, (300, 680, 1620, 800), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 740), "Lohnt sich, wenn dich ein eigenes Auto mehr kosten würde.", 38, AMBER, a, "mm", "Black")
    a = prog(t, S.c(4), 0.5)
    text(d, (W / 2, 880), "Neuwagen: Wertverlust, Versicherung, Werkstatt, Sprit – abbezahlter Gebrauchter: oft weniger.",
         30, MUTED, a, "mm", "Medium")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_umwandlung(img, d, t, S):
    title(d, t, "Variante Gehaltsumwandlung", S.c(0), "Barlohn sinkt um 400 €, dazu der geldwerte Vorteil")
    for i, (ci, lab, v, col) in enumerate(((2, "Verbrenner", U_V, RED), (3, "E-Auto", U_E, GREEN))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 270, x0 + 600, 550), a, col)
        text(d, (x0 + 300, 330), lab, 36, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 440), f"−{eur(v, 2)}", 72, col, a, "mm", "Black")
        text(d, (x0 + 300, 510), "netto pro Monat", 28, FG, a, "mm", "Medium")
    a = prog(t, S.c(4), 0.5)
    text(d, (W / 2, 660), "Der Gehaltsverzicht senkt den geldwerten Vorteil nicht.", 36, FG, a, "mm", "Bold")
    a = prog(t, S.c(5), 0.5)
    text(d, (W / 2, 740), "Ein separat gezahltes Nutzungsentgelt dagegen schon – bis auf null.", 36, AMBER, a, "mm",
         "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_einzel(img, d, t, S):
    title(d, t, "Selten im Büro? Die Einzelbewertung", S.c(0), "0,002 % je Kilometer und tatsächlichem Fahrtag, max. 180 Tage")
    rows = [(S.c(2), [("Pauschal (0,03 %)", FG), ("300 € im Monat", RED)], RED),
            (S.c(3), [("90 Bürotage im Jahr (0,002 %)", FG), ("150 € im Monat", GREEN)], GREEN)]
    table(d, t, rows, [(290, "Arbeitsweg, Verbrenner", "lm"), (1400, "geldwerter Vorteil", "mm")], y0=320,
          row_h=150)
    a = prog(t, S.c(4), 0.5)
    if a > 0:
        rrect(d, (300, 700, 1620, 810), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 755), f"≈ {eur(round(SPAR90))} mehr netto pro Monat – Fahrten müssen dokumentiert sein", 36,
             AMBER, a, "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), "§ 8 Abs. 2 Satz 4 EStG · Privatnutzung bleibt bei 1 % bzw. 0,25 %")


def draw_hybrid(img, d, t, S):
    title(d, t, "Welcher Satz gilt für welches Auto?", S.c(0), "Privatnutzung pro Monat, Anschaffung 2027")
    cards(d, t, [(S.c(1), "Verbrenner: 1 % des Listenpreises", "inkl. Sonderausstattung – nicht Kaufpreis oder Leasingrate", RED),
                 (S.c(2), "Plug-in-Hybrid: 0,5 %", "nur mit höchstens 50 g CO₂/km oder mindestens 80 km elektrischer Reichweite", AMBER),
                 (S.c(3), "Reines E-Auto: 0,25 %", "bis 100.000 € Listenpreis, darüber 0,5 % – nach heutigem Stand bis 2030", GREEN)],
          y0=250, h=170, gap=30)
    footer(d, prog(t, S.c(1), 0.5), "§ 6 Abs. 1 Nr. 4 Satz 2 EStG")


def draw_fragen(img, d, t, S):
    title(d, t, "5 Fragen an die Dienstwagenvereinbarung", S.c(0))
    cards(d, t, [(S.c(1), "1. Zusätzlich oder Gehaltsumwandlung?", "Wie viel Barlohn fällt weg?", BLUE),
                 (S.c(2), "2. Gibt es einen Eigenanteil oder ein Nutzungsentgelt?", "Ein anerkanntes Entgelt senkt den geldwerten Vorteil", GREEN),
                 (S.c(3), "3. Darf die Tank- oder Ladekarte privat genutzt werden?", "Das regelt die Vereinbarung, nicht die Steuer", AMBER),
                 (S.c(4), "4. Wird Laden zu Hause erstattet?", "Wie werden die geladenen kWh nachgewiesen?", VIOLET),
                 (S.c(5), "5. Was passiert bei Elternzeit, Krankheit, Kündigung?", "Rückgabe, Kosten, Restlaufzeit", RED)],
          y0=220, h=125, gap=15)


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Ein Rechenbeispiel", "5.000 € brutto und 50.000 € Listenpreis sind gewählt, kein Marktdurchschnitt."),
                       (2, "Steuer genähert", "Sozialversicherung 2027 vorläufig, Lohnsteuer mit dem Tarif 2026."),
                       (3, "Eigene Autokosten fehlen", "Was dich ein eigener Wagen kostet, hängt stark vom Auto ab.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Dienstwagen oder Gehalt?", [
        (1, RED, "Verbrenner:", "−400 € netto, lohnt ab ~600 € eigenen Autokosten"),
        (2, GREEN, "E-Auto:", "−100 € netto, lohnt ab ~300 € eigenen Autokosten"),
        (3, AMBER, "Entscheidend:", "zusätzlich oder Umwandlung – und deine Autokosten")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Wie viel Rente", "bringt dein Gehalt?", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Dein Arbeitgeber bietet dir einen Dienstwagen an. Oder vierhundert Euro mehr Gehalt.",
            "Die Gehaltserhöhung bringt dir zweihundertzwei Euro fünfzig mehr netto.",
            "Der Dienstwagen kostet dich dagegen erst einmal Geld: beim Verbrenner rund vierhundert Euro netto im Monat.",
            "Wann rechnet er sich trotzdem? Wir rechnen es nach, für Verbrenner, E-Auto und Gehaltsumwandlung.",
        ], draw_hook),
        Scene("gwv", [
            "Zuerst: Warum kostet ein Dienstwagen überhaupt etwas?",
            "Darfst du ihn privat nutzen, ist das ein geldwerter Vorteil, auf den du Steuern und Sozialabgaben zahlst.",
            "Für die Privatnutzung zählt beim Verbrenner jeden Monat ein Prozent des Bruttolistenpreises. Bei fünfzigtausend Euro sind das fünfhundert Euro.",
            "Dazu kommt der Arbeitsweg: null Komma null drei Prozent je Kilometer. Bei zwanzig Kilometern dreihundert Euro.",
            "Zusammen achthundert Euro im Monat. Beim reinen E-Auto zählt nur ein Viertel des Listenpreises, dort sind es zweihundert Euro.",
            "Wichtig: Das ist kein Geld, das du bekommst, sondern ein Betrag, auf den du Abgaben zahlst.",
        ], draw_gwv),
        Scene("netto", [
            "Was heißt das für dein Konto? Unser Beispiel: fünftausend Euro brutto, Steuerklasse eins, der Arbeitgeber trägt alle Kosten des Autos.",
            "Ohne Dienstwagen bleiben dreitausendeinhundertdreißig Euro neun netto.",
            "Mit Verbrenner sind es dreihundertneunundneunzig Euro vierunddreißig weniger.",
            "Mit E-Auto nur achtundneunzig Euro fünfundzwanzig weniger.",
            "Und mit vierhundert Euro mehr Gehalt statt Auto hättest du zweihundertzwei Euro fünfzig mehr.",
        ], draw_netto),
        Scene("schwelle", [
            "Ab wann lohnt sich also der Dienstwagen?",
            "Gegenüber der Gehaltserhöhung hast du mit dem Verbrenner rund sechshundertzwei Euro weniger auf dem Konto, jeden Monat.",
            "Mit dem E-Auto rund dreihundertein Euro weniger.",
            "Der Dienstwagen lohnt sich, wenn dich ein eigenes Auto mehr als diese Beträge kosten würde.",
            "Ein vergleichbarer Neuwagen mit Wertverlust, Versicherung, Werkstatt und Sprit kann das schnell übersteigen. Wer sonst einen abbezahlten Gebrauchten fährt, spart oft deutlich weniger.",
        ], draw_schwelle),
        Scene("umwandlung", [
            "Variante zwei: die Gehaltsumwandlung.",
            "Hier verzichtest du auf einen Teil deines Bruttogehalts, zum Beispiel vierhundert Euro, und bekommst dafür den Wagen. Der geldwerte Vorteil wird trotzdem voll versteuert.",
            "Beim Verbrenner sinkt dein Netto dadurch um rund fünfhundertachtundneunzig Euro im Monat.",
            "Beim E-Auto um rund dreihundertdrei Euro.",
            "Wichtig: Der Gehaltsverzicht senkt den geldwerten Vorteil nicht noch einmal.",
            "Ein separat gezahltes, steuerlich anerkanntes Nutzungsentgelt dagegen schon, im besten Fall bis auf null. Das gibt es zum Beispiel, wenn du für ein besseres Modell zuzahlst.",
        ], draw_umwandlung),
        Scene("einzel", [
            "Bist du selten im Büro? Dann kann sich die Einzelbewertung lohnen.",
            "Statt pauschal null Komma null drei Prozent zählt dann null Komma null null zwei Prozent je Kilometer und tatsächlichem Fahrtag, höchstens für hundertachtzig Tage im Jahr.",
            "Pauschal sind es in unserem Beispiel dreihundert Euro im Monat.",
            "Bei neunzig Bürotagen im Jahr nur hundertfünfzig Euro.",
            "Das bringt beim Verbrenner rund sechsundsiebzig Euro mehr netto im Monat. Die Fahrten müssen dafür dokumentiert sein.",
        ], draw_einzel),
        Scene("hybrid", [
            "Welcher Satz gilt für welches Auto?",
            "Verbrenner: ein Prozent des Bruttolistenpreises, inklusive Sonderausstattung. Nicht der Kaufpreis nach Rabatt und nicht die Leasingrate.",
            "Plug-in-Hybride: null Komma fünf Prozent, aber nur mit höchstens fünfzig Gramm CO2 pro Kilometer oder mindestens achtzig Kilometern elektrischer Reichweite.",
            "Reine E-Autos: null Komma zwei fünf Prozent bis hunderttausend Euro Listenpreis, darüber null Komma fünf Prozent. Nach heutigem Stand gilt das bis zweitausenddreißig.",
        ], draw_hybrid),
        Scene("fragen", [
            "Bevor du unterschreibst, klär diese fünf Fragen.",
            "Erstens: Bekommst du den Wagen zusätzlich, oder wird Gehalt umgewandelt? Und wie viel Barlohn fällt dann weg?",
            "Zweitens: Gibt es einen Eigenanteil oder ein Nutzungsentgelt?",
            "Drittens: Darfst du die Tank- oder Ladekarte auch privat nutzen? Das regelt die Dienstwagenvereinbarung, nicht die Steuer.",
            "Viertens: Wird das Laden zu Hause erstattet, und wie weist du die geladenen Kilowattstunden nach?",
            "Und fünftens: Was passiert mit dem Wagen bei Elternzeit, längerer Krankheit oder Kündigung?",
        ], draw_fragen),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Fünftausend Euro brutto und fünfzigtausend Euro Listenpreis sind ein gewähltes Beispiel, zum Beispiel für den Außendienst, kein Marktdurchschnitt.",
            "Zweitens: Die Sozialversicherung ist mit den vorläufigen Werten für zweitausendsiebenundzwanzig gerechnet, die Lohnsteuer mit dem Tarif zweitausendsechsundzwanzig.",
            "Drittens: Was dich ein eigenes Auto kosten würde, hängt stark vom Auto ab. Diese Rechnung musst du selbst machen.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "Ein Verbrenner als Dienstwagen kostet in unserem Beispiel rund vierhundert Euro netto im Monat und lohnt sich gegenüber der Gehaltserhöhung erst ab rund sechshundert Euro eigenen Autokosten.",
            "Beim E-Auto sind es nur rund hundert Euro, die Schwelle liegt bei rund dreihundert.",
            "Entscheidend sind zwei Fragen: Bekommst du den Wagen zusätzlich oder per Gehaltsumwandlung? Und was würdest du sonst für ein Auto bezahlen?",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Regeln.",
            "Alle Werte, Annahmen und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Wie viel Rente bringt dein Gehalt? Nachgerechnet.",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
