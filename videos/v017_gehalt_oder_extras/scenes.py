"""Video 017: 50 € mehr Gehalt oder 50 € Gutschein? Gehaltserhöhung vs. Extras vom Arbeitgeber, netto nachgerechnet.

Roter Faden: Mehr Netto auf dem Konto ist nicht dasselbe wie weniger Ausgaben. Ein Extra bringt nur dann mehr,
wenn es zu den eigenen Ausgaben passt.
Rechtsgrundlagen: § 8 Abs. 2 Satz 11 EStG (50-€-Sachbezugsfreigrenze, BMF-Schreiben 15.03.2022, § 2 Abs. 1 Nr. 10 ZAG),
§ 3 Nr. 15 EStG (Jobticket), § 3 Nr. 37 EStG / BMF 09.01.2020 (Dienstrad, 0,25 %), § 3 Nr. 63 EStG und § 1a Abs. 1a
BetrAVG (bAV, 15 % Zuschuss). Lohnsteuer: BMF-PAP 2026 als Näherung (Tarif 2027 bei Erstellung Entwurf).
"""
from lib.engine import Scene
from lib.gfx import (AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, card, ease_in_out, eur, fade, prog,
                     rrect, text, text_pop)
from lib.lohn2026 import netto_monat
from lib.longform import cards, fazit, footer, hook_two, numbered, outro, table, title

# ---------------------------------------------------------------- model
B = 3500                                    # Beispielperson: brutto/Monat, StKl I, kinderlos, ohne KiSt
N0 = netto_monat(B)
BASE = N0["Netto"]


def mehr_netto(extra_brutto):
    return round(netto_monat(B + extra_brutto)["Netto"] - BASE, 2)


def brutto_fuer(netto_ziel):
    """Kleinste Bruttoerhöhung in vollen Euro, die mindestens netto_ziel mehr netto bringt."""
    g = 1
    while mehr_netto(g) < netto_ziel:
        g += 1
    return g


N50 = netto_monat(B + 50)
LST50 = round(N50["LSt"] - N0["LSt"], 2)
SV50 = round(sum(N50[k] - N0[k] for k in ("RV", "AV", "KV", "PV")), 2)
PLUS50 = mehr_netto(50)
G_FOR_50 = brutto_fuer(50)

# 51-€-Gutschein: Freigrenze überschritten -> voller Betrag steuer-/beitragspflichtig (Arbeitnehmerseite)
N51 = netto_monat(B + 51)
ABG51 = round((B + 51 - N51["Netto"]) - (B - BASE), 2)
REST51 = round(51 - ABG51, 2)

# Jobticket / Deutschlandticket 2027
DT = 66.80                                   # Deutschlandticket ab 01.01.2027
DT_JOB = round(DT * 0.95, 2)                 # 5 % Rabatt, wenn AG mindestens 25 % übernimmt
ZUSCHUSS_MIN = round(DT * 0.25, 2)
EIGEN_MIN = round(DT_JOB - ZUSCHUSS_MIN, 2)
SPAR_MIN = round(DT - EIGEN_MIN, 2)
G_FOR_SPAR_MIN = brutto_fuer(SPAR_MIN)
G_FOR_DT = brutto_fuer(DT)

# Dienstrad, Gehaltsumwandlung (Annahmen: Listenpreis 3.000 €, Leasingrate 90 €/Monat, 36 Monate)
UVP, RATE, MONATE = 3000, 90, 36
GWV = 0.0025 * (UVP // 100 * 100)            # 0,25 % der auf volle 100 € abgerundeten UVP
RAD_NETTO = round(BASE - (netto_monat(B - RATE + GWV)["Netto"] - GWV), 2)
RAD_SUMME = round(RAD_NETTO * MONATE, 2)

# bAV-Entgeltumwandlung 100 € (innerhalb 4 % BBG: steuer- und SV-frei) + 15 % Pflichtzuschuss
BAV = 100
BAV_NETTO = round(BASE - netto_monat(B - BAV)["Netto"], 2)
BAV_VERTRAG = round(BAV * 1.15, 2)
BBG_RV_2027_MONAT = 8850                     # vorläufig (Bundesregierung)

# Paketvergleich: 150 € mehr Gehalt vs. 50 € Gutschein + voll bezahltes Jobticket
RAISE = 150
RAISE_NETTO = mehr_netto(RAISE)
PAKET_SPAR = round(50 + DT, 2)
G_FOR_PAKET = brutto_fuer(PAKET_SPAR)
AG_SV = 0.093 + 0.013 + 0.073 + 0.029 / 2 + 0.018      # Arbeitgeberanteile RV, AV, KV (+½ Ø-Zusatzbeitrag), PV
AG_RAISE = round(RAISE * (1 + AG_SV), 2)                # ohne Umlagen
AG_PAKET = round(50 + DT_JOB, 2)

# Every number spoken in the narration is checked here.
assert BASE == 2333.25
assert LST50 == 11.58 and SV50 == 10.87 and PLUS50 == 27.55 and 0.5 < PLUS50 / 50 < 0.6
assert G_FOR_50 == 91
assert round(ABG51) == 23 and 28 < REST51 < 28.5
assert DT_JOB == 63.46 and ZUSCHUSS_MIN == 16.70 and EIGEN_MIN == 46.76 and SPAR_MIN == 20.04
assert G_FOR_SPAR_MIN == 37 and G_FOR_DT == 122
assert GWV == 7.5 and RAD_NETTO == 53.04 and round(RAD_SUMME, -2) == 1900
assert RAISE_NETTO == 82.38 and PAKET_SPAR == 116.80 and G_FOR_PAKET == 213
assert round(AG_RAISE) == 182 and round(AG_PAKET) == 113
assert BAV_NETTO == 55.25 and BAV_VERTRAG == 115 and BAV <= 0.04 * BBG_RV_2027_MONAT

SRC = "Beispiel: 3.500 € brutto, Steuerklasse I, kinderlos, ohne Kirchensteuer · Lohnsteuer BMF-PAP 2026 als Näherung"


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    hook_two(d, t, S, "50 € mehr Gehalt – oder 50 € Gutschein?",
             (1, "Gehaltserhöhung", "+50 €", "brutto im Monat", BLUE),
             (2, "Gutschein", "50 €", "zusätzlich, jeden Monat", GREEN),
             (3, "Was bringt dir mehr? Plus Jobticket, Dienstrad, Betriebsrente."), SRC)


def draw_faden(img, d, t, S):
    title(d, t, "Das Wichtigste vorweg", S.c(0))
    for i, (ci, head, line, col) in enumerate(((1, "Mehr Netto", "Geld, das auf deinem Konto landet", BLUE),
                                               (2, "Weniger Ausgaben", "nur, wenn das Extra zu deinen Ausgaben passt",
                                                GREEN))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 730
        card(d, (x0, 240, x0 + 690, 520), a, col)
        text(d, (x0 + 345, 330), head, 54, col, a, "mm", "Black")
        text(d, (x0 + 345, 430), line, 28, FG, a, "mm", "Medium")
    text(d, (W / 2, 590), "≠", 80, AMBER, prog(t, S.c(1) + 0.8, 0.4), "mm", "Black")
    a = prog(t, S.c(4), 0.5)
    if a > 0:
        rrect(d, (250, 680, 1670, 820), 20, fill=fade((26, 35, 56), a), outline=fade(MUTED, a * 0.5), width=2)
        text(d, (300, 730), "Beispielperson", 30, MUTED, a, "lm", "SemiBold")
        text(d, (300, 780), "3.500 € brutto · Steuerklasse I · keine Kinder · ohne Kirchensteuer", 38, FG, a,
             "lm", "Bold")


def draw_gehalt(img, d, t, S):
    title(d, t, "50 € mehr brutto – was davon ankommt", S.c(0), "Steuerklasse I, kinderlos, Ø-Zusatzbeitrag 2,9 %")
    x0, y0, scale = 300, 760, 9.0               # px per Euro
    steps = [(S.c(1), "Brutto", 50.0, 0.0, BLUE), (S.c(2), "Lohnsteuer", LST50, 50 - LST50, RED),
             (S.c(3), "Sozialversicherung", SV50, PLUS50, VIOLET), (S.c(4), "mehr netto", PLUS50, 0.0, GREEN)]
    for i, (st, lab, h, base, col) in enumerate(steps):
        p = prog(t, st, 0.6, ease_in_out)
        if p <= 0:
            continue
        x = x0 + i * 250
        top = y0 - (base + h) * scale
        bot = y0 - base * scale
        d.rectangle((x, bot - (bot - top) * p, x + 170, bot), fill=col)
        sign = "−" if col in (RED, VIOLET) else ""
        text(d, (x + 85, top - 30), f"{sign}{eur(h, 2)}", 34, FG, p, "mm", "Black")
        text(d, (x + 85, y0 + 40), lab, 28, MUTED, p, "mm", "SemiBold")
    d.line((x0 - 20, y0, x0 + 4 * 250, y0), fill=(70, 82, 108), width=3)
    a = prog(t, S.c(6), 0.5)
    if a > 0:
        card(d, (1350, 300, 1820, 640), a, AMBER)
        text(d, (1585, 370), "für 50 € mehr netto", 30, MUTED, a, "mm", "SemiBold")
        text(d, (1585, 470), f"+{G_FOR_50} €", 90, AMBER, a, "mm", "Black")
        text(d, (1585, 570), "brutto nötig", 32, FG, a, "mm", "Medium")
    footer(d, prog(t, S.c(1), 0.5), "Berechnung nach BMF-Programmablaufplan 2026 (Tarif 2027 bei Erstellung Entwurf)")


def draw_gutschein(img, d, t, S):
    title(d, t, "Gutschein: bis 50 € im Monat steuer- und beitragsfrei", S.c(0), "Sachbezug, § 8 Abs. 2 Satz 11 EStG")
    cards(d, t, [(S.c(3), "1. Zusätzlich zum Gehalt", "Wird dafür Gehalt umgewandelt, gilt die Steuerfreiheit nicht.", BLUE),
                 (S.c(4), "2. Nur für Waren oder Dienstleistungen", "kein Bargeld-Ersatz – gesetzliche Kriterien (ZAG)",
                  GREEN),
                 (S.c(5), "3. Eine Grenze, kein Anspruch", "Ob es das gibt, entscheidet dein Arbeitgeber.", AMBER)],
          y0=250, h=170, gap=30)
    footer(d, prog(t, S.c(1), 0.5), "BMF-Schreiben vom 15.03.2022 · § 2 Abs. 1 Nr. 10 Zahlungsdiensteaufsichtsgesetz")


def draw_freigrenze(img, d, t, S):
    title(d, t, "Die Falle: Freigrenze, kein Freibetrag", S.c(0))
    rows = [(S.c(1), "Gutschein 50 €", "steuer- und beitragsfrei", "50,00 €", GREEN, 0.0),
            (S.c(2), "Gutschein 51 €", "alles steuer- und beitragspflichtig", eur(REST51, 2), RED, ABG51)]
    for i, (st, head, sub, val, col, abg) in enumerate(rows):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 260 + i * 260
        card(d, (250, y, 1670, y + 210), a, col)
        text(d, (300, y + 75), head, 44, FG, a, "lm", "Black")
        text(d, (300, y + 140), sub, 30, MUTED, a, "lm", "Medium")
        text(d, (1620, y + 75), "Wert für dich", 26, MUTED, a, "rm", "SemiBold")
        text(d, (1620, y + 140), val, 56, col, a, "rm", "Black")
        if abg:
            text(d, (1150, y + 140), f"−{eur(abg, 2)} Abgaben", 34, RED, prog(t, S.c(3), 0.5), "mm", "Bold")
    a = prog(t, S.c(5), 0.5)
    if a > 0:
        rrect(d, (250, 820, 1670, 920), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 870), "1 € mehr kann dich über 20 € kosten.", 40, AMBER, a, "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_wert(img, d, t, S):
    title(d, t, "Was ist der Gutschein wert?", S.c(0))
    table(d, t, [(S.c(1), [("Aufs Konto", FG), ("+0 €", MUTED), ("Gehalt: +27,55 €", BLUE)], GRAY),
                 (S.c(2), [("Geplanter Einkauf", FG), ("−50 € Ausgaben", GREEN), (f"wie +{G_FOR_50} € brutto", GREEN)],
                  GREEN),
                 (S.c(4), [("Spontankauf", FG), ("keine Ersparnis", RED), ("–", MUTED)], RED),
                 (S.c(5), [("Guthaben verfällt", FG), ("0 € wert", RED), ("Übertrag? Gültigkeit?", AMBER)], AMBER)],
          [(290, "Wofür du ihn nutzt", "lm"), (1020, "Für dich", "mm"), (1420, "Vergleich", "mm")], y0=300, row_h=130)
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_ticket(img, d, t, S):
    title(d, t, "Jobticket: steuerfrei, wenn zusätzlich gezahlt", S.c(0), "§ 3 Nr. 15 EStG · Deutschlandticket ab 2027")
    table(d, t, [(S.c(2), [("Deutschlandticket selbst gekauft", FG), (eur(DT, 2), FG), ("–", MUTED)], GRAY),
                 (S.c(4), [("Jobticket, Arbeitgeber zahlt 25 %", FG), (eur(EIGEN_MIN, 2), BLUE),
                           (f"−{eur(SPAR_MIN, 2)} ≈ +{G_FOR_SPAR_MIN} € brutto", GREEN)], BLUE),
                 (S.c(6), [("Jobticket, Arbeitgeber zahlt alles", FG), ("0,00 €", GREEN),
                           (f"−{eur(DT, 2)} ≈ +{G_FOR_DT} € brutto", GREEN)], GREEN)],
          [(290, "Variante", "lm"), (1080, "Du zahlst", "mm"), (1450, "Ersparnis pro Monat", "mm")], y0=320,
          row_h=150)
    a = prog(t, S.c(3), 0.5)
    text(d, (290, 820), f"Jobticket-Preis {eur(DT_JOB, 2)}: 5 % Rabatt, wenn der Arbeitgeber mindestens 25 % zahlt",
         30, MUTED, a, "lm", "Medium")
    a = prog(t, S.c(7), 0.5)
    text(d, (290, 880), "Nur ein Gewinn, wenn du Bus und Bahn wirklich nutzt.", 36, AMBER, a, "lm", "Bold")
    footer(d, prog(t, S.c(2), 0.5), "Deutschlandticket ab 01.01.2027: 66,80 € · Jobticket-Rabatt 5 % ab 25 % Arbeitgeberanteil")


def draw_rad(img, d, t, S):
    title(d, t, "Dienstrad: zusätzlich oder Gehaltsumwandlung?", S.c(0), "§ 3 Nr. 37 EStG (bis 2030) · 0,25-%-Regel")
    for i, (st, head, l1, l2, col) in enumerate(((S.c(2), "Arbeitgeber zahlt zusätzlich", "steuerfrei bis Ende 2030",
                                                  "du zahlst: 0 €", GREEN),
                                                 (S.c(3), "Gehaltsumwandlung", "Brutto sinkt um die Rate,",
                                                  "0,25 % des Listenpreises versteuern", AMBER))):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 730
        card(d, (x0, 240, x0 + 690, 470), a, col)
        text(d, (x0 + 40, 300), head, 40, FG, a, "lm", "Black")
        text(d, (x0 + 40, 370), l1, 30, MUTED, a, "lm", "Medium")
        text(d, (x0 + 40, 420), l2, 30, col, a, "lm", "Bold")
    rows = [(S.c(4), "Rad: Listenpreis 3.000 €, Leasingrate 90 € (Annahme)", "", FG),
            (S.c(5), "Dein Netto sinkt pro Monat um", eur(RAD_NETTO, 2), AMBER),
            (S.c(6), "über 36 Monate netto", "≈ " + eur(round(RAD_SUMME, -2)), FG)]
    for i, (st, lab, val, col) in enumerate(rows):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        y = 560 + i * 90
        text(d, (300, y), lab, 34, FG if i else MUTED, a, "lm", "SemiBold")
        if val:
            text(d, (1620, y), val, 46, col, a, "rm", "Black")
    a = prog(t, S.c(7), 0.5)
    text(d, (300, 860), "Günstiger als Kaufen? Hängt von Übernahmepreis, Inhalt der Rate und Nutzung ab.", 30, AMBER,
         a, "lm", "Bold")
    footer(d, prog(t, S.c(4), 0.5), f"geldwerter Vorteil {eur(GWV, 2)} pro Monat (0,25 % von 3.000 €) · Rate und Laufzeit sind Annahmen")


def draw_bav(img, d, t, S):
    title(d, t, "Betriebliche Altersvorsorge: Vorsorge statt Geld heute", S.c(0), "Entgeltumwandlung, § 1a BetrAVG")
    flow = [(S.c(4) - 0.3, "Du wandelst um", "100 € brutto", BLUE), (S.c(4), "Dein Netto sinkt um",
                                                                       eur(BAV_NETTO, 2), AMBER),
            (S.c(5), "In den Vertrag fließen", f"{BAV_VERTRAG:.0f} €", GREEN)]
    for i, (st, lab, val, col) in enumerate(flow):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 490
        card(d, (x0, 260, x0 + 440, 520), a, col)
        text(d, (x0 + 220, 330), lab, 30, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 220, 430), val, 64, col, a, "mm", "Black")
    a = prog(t, S.c(3), 0.5)
    text(d, (250, 600), "+15 % Pflichtzuschuss, wenn der Arbeitgeber Sozialabgaben spart", 34, FG, a, "lm", "Bold")
    a = prog(t, S.c(6), 0.5)
    if a > 0:
        rrect(d, (250, 680, 1670, 880), 20, fill=fade((26, 35, 56), a), outline=fade(RED, a * 0.5), width=2)
        text(d, (300, 735), "Der Haken", 32, RED, a, "lm", "Black")
        text(d, (300, 790), "Betriebsrente später versteuert, meist Kranken- und Pflegeversicherung fällig;", 30, FG,
             a, "lm", "Medium")
        text(d, (300, 835), "heute weniger Beiträge zur gesetzlichen Rente. Ergebnis hängt von Vertrag & Kosten ab.",
             30, FG, a, "lm", "Medium")
    footer(d, prog(t, S.c(2), 0.5), "steuerfrei bis 8 %, beitragsfrei bis 4 % der Beitragsbemessungsgrenze der Rentenversicherung")


def draw_uebersicht(img, d, t, S):
    title(d, t, "Alles auf einen Blick", S.c(0), "Beispielperson 3.500 € brutto")
    table(d, t, [(S.c(1), [("50 € mehr Gehalt", FG), ("+27,55 € aufs Konto", BLUE)], BLUE),
                 (S.c(2), [("50 € Gutschein", FG), (f"wie +{G_FOR_50} € brutto – bei geplanten Einkäufen", GREEN)],
                  GREEN),
                 (S.c(3), [("Jobticket voll bezahlt", FG), (f"wie +{G_FOR_DT} € brutto – wenn du Bahn fährst", GREEN)],
                  GREEN),
                 (S.c(4), [("Dienstrad", FG), ("zusätzlich: echtes Extra · Umwandlung: Kauf auf Raten", AMBER)], AMBER),
                 (S.c(5), [("Betriebsrente", FG), ("Vorsorge mit Zuschuss – kein Geld für heute", VIOLET)], VIOLET)],
          [(290, "Extra", "lm"), (1150, "Was es dir bringt", "mm")], y0=280, row_h=125)


def draw_paket(img, d, t, S):
    title(d, t, "Im Gehaltsgespräch: Paket statt Erhöhung?", S.c(0), "wenn du beide Extras wirklich nutzt")
    for i, (st, head, l1, val, col) in enumerate(((S.c(1), "A: 150 € mehr Gehalt", "mehr netto", eur(RAISE_NETTO, 2), BLUE),
                                                  (S.c(2), "B: 50 € Gutschein + Jobticket", "weniger Ausgaben",
                                                   eur(PAKET_SPAR, 2), GREEN))):
        a = prog(t, st, 0.5)
        if a <= 0:
            continue
        x0 = 250 + i * 730
        card(d, (x0, 240, x0 + 690, 540), a, col)
        text(d, (x0 + 40, 300), head, 40, FG, a, "lm", "Black")
        text(d, (x0 + 40, 380), l1, 30, MUTED, a, "lm", "Medium")
        text(d, (x0 + 40, 470), val, 72, col, a, "lm", "Black")
    a = prog(t, S.c(3), 0.5)
    text(d, (980 + 345, 590), f"wie +{G_FOR_PAKET} € brutto", 34, GREEN, a, "mm", "Bold")
    a = prog(t, S.c(4), 0.5)
    if a > 0:
        rrect(d, (250, 660, 1670, 820), 20, fill=fade((26, 35, 56), a), outline=fade(AMBER, a * 0.5), width=2)
        text(d, (300, 710), "Kosten für den Arbeitgeber pro Monat", 30, MUTED, a, "lm", "SemiBold")
        text(d, (300, 770), f"A: ≈ {eur(AG_RAISE)} (mit SV-Anteil)    B: ≈ {eur(AG_PAKET)}", 44, AMBER, a, "lm",
             "Black")
    a = prog(t, S.c(5), 0.5)
    text(d, (W / 2, 890), "In der Verhandlung nach Extras fragen – aber nur nach denen, die du nutzt.", 34, FG, a,
         "mm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), "Arbeitgeberanteil Sozialversicherung ≈ 21,15 % (ohne Umlagen) · " + "Ø-Zusatzbeitrag 2,9 %")


def draw_fragen(img, d, t, S):
    title(d, t, "5 Fragen, bevor du ein Extra wählst", S.c(0))
    cards(d, t, [(S.c(1), "1. Was zahle ich selbst?", "Gibt es einen Eigenanteil?", BLUE),
                 (S.c(2), "2. Lässt es sich kombinieren?", "Wird ein gemeinsames Budget aufgeteilt?", GREEN),
                 (S.c(3), "3. Was passiert mit ungenutztem Guthaben?", "Übertrag vom Monatsbudget, Gültigkeit von Gutscheinen",
                  AMBER),
                 (S.c(4), "4. Ab wann und wie?", "Probezeit, Anmeldung, Fristen", VIOLET),
                 (S.c(5), "5. Zusätzlich oder Umwandlung?", "Zahlt der Arbeitgeber oben drauf – oder dein Gehalt?",
                  RED)], y0=220, h=125, gap=15)


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Steuertarif 2026 als Näherung", "Der Tarif 2027 war bei Erstellung noch nicht endgültig – hier geht es um Cent-Beträge."),
                       (2, "Dein Arbeitgeber legt die Regeln fest", "Eigenanteile, Fristen und Kombinierbarkeit sind überall anders."),
                       (3, "Nebenwirkungen", "Jobticket-Zuschuss mindert die Entfernungspauschale, Umwandlung senkt Rentenbeiträge.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Gehalt oder Extra?", [
        (1, BLUE, "Gehaltserhöhung:", "kommt an – aber nur gut zur Hälfte"),
        (2, GREEN, "Extra:", "kann mehr wert sein – wenn es zu deinen Ausgaben passt"),
        (3, AMBER, "Faustregel:", "nicht den Nennwert zählen, sondern was du wirklich weniger zahlst")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Kindergeld oder", "Kinderfreibetrag?", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Dein Chef bietet dir fünfzig Euro im Monat an.",
            "Entweder als Gehaltserhöhung.",
            "Oder als Gutschein, den du jeden Monat zusätzlich bekommst.",
            "Was bringt dir mehr? Und wie sieht es mit Jobticket, Dienstrad und Betriebsrente aus? Wir rechnen es nach.",
        ], draw_hook),
        Scene("faden", [
            "Vorweg das Wichtigste.",
            "Mehr Netto auf dem Konto ist nicht dasselbe wie weniger Ausgaben.",
            "Ein Extra vom Arbeitgeber bringt dir meist kein zusätzliches Geld aufs Konto. Es kann aber deine Ausgaben senken, und zwar nur dann, wenn es zu dem passt, was du sowieso bezahlst.",
            "Genau das rechnen wir für jedes Extra durch.",
            "Unsere Beispielperson verdient dreitausendfünfhundert Euro brutto im Monat, Steuerklasse eins, keine Kinder, keine Kirchensteuer.",
        ], draw_faden),
        Scene("gehalt", [
            "Fangen wir mit der Gehaltserhöhung an.",
            "Fünfzig Euro mehr brutto.",
            "Davon gehen elf Euro achtundfünfzig Lohnsteuer ab.",
            "Und zehn Euro siebenundachtzig für Renten-, Arbeitslosen-, Kranken- und Pflegeversicherung.",
            "Auf deinem Konto landen siebenundzwanzig Euro fünfundfünfzig mehr.",
            "Also gut die Hälfte.",
            "Umgekehrt heißt das: Damit fünfzig Euro mehr netto ankommen, bräuchtest du einundneunzig Euro mehr brutto.",
        ], draw_gehalt),
        Scene("gutschein", [
            "Jetzt der Gutschein.",
            "Gutscheine und Guthabenkarten vom Arbeitgeber bleiben bis fünfzig Euro im Monat steuer- und beitragsfrei.",
            "Allerdings nur unter drei Bedingungen.",
            "Erstens: Der Gutschein muss zusätzlich zum Gehalt kommen. Wird dafür Gehalt umgewandelt, gilt die Steuerfreiheit nicht.",
            "Zweitens: Er darf nur für Waren oder Dienstleistungen gelten, nicht als Ersatz für Bargeld. Dafür gibt es gesetzliche Kriterien.",
            "Drittens: Die fünfzig Euro sind eine Grenze, kein Anspruch. Ob es so etwas gibt, entscheidet dein Arbeitgeber.",
        ], draw_gutschein),
        Scene("freigrenze", [
            "Und hier steckt die erste Falle.",
            "Die fünfzig Euro sind eine Freigrenze, kein Freibetrag.",
            "Bekommst du in einem Monat einundfünfzig Euro, ist der ganze Betrag steuer- und beitragspflichtig, nicht nur der eine Euro darüber.",
            "In unserem Beispiel kostet dich das rund dreiundzwanzig Euro Abgaben.",
            "Vom Gutschein über einundfünfzig Euro bleiben dir dann nur gut achtundzwanzig Euro Wert.",
            "Ein Euro mehr kann dich also über zwanzig Euro kosten.",
        ], draw_freigrenze),
        Scene("wert", [
            "Was ist der Gutschein also wert?",
            "Auf dein Konto kommt dadurch kein einziger Euro mehr.",
            "Kaufst du damit Lebensmittel, die du sowieso gekauft hättest, zahlst du fünfzig Euro weniger aus eigener Tasche.",
            "Dann ist der Gutschein so viel wert wie einundneunzig Euro mehr brutto.",
            "Kaufst du damit etwas, das du sonst gar nicht gekauft hättest, sparst du dagegen nichts.",
            "Und Guthaben, das verfällt, ist gar nichts wert. Frag deshalb zwei Dinge: Wird ein nicht genutztes Monatsbudget übertragen? Und wie lange gilt ein Gutschein, den du schon abgerufen hast?",
        ], draw_wert),
        Scene("ticket", [
            "Nächstes Extra: das Jobticket.",
            "Zuschüsse des Arbeitgebers zu Bus und Bahn sind steuerfrei, wenn sie zusätzlich zum Gehalt gezahlt werden. Das gilt auch für einen Zuschuss zu einem Ticket, das du schon hast.",
            "Das Deutschlandticket kostet ab zweitausendsiebenundzwanzig sechsundsechzig Euro achtzig im Monat.",
            "Als Jobticket gibt es fünf Prozent Rabatt, wenn der Arbeitgeber mindestens fünfundzwanzig Prozent übernimmt.",
            "Zahlt dein Arbeitgeber genau diesen Mindestzuschuss von sechzehn Euro siebzig, zahlst du selbst noch sechsundvierzig Euro sechsundsiebzig.",
            "Das sind zwanzig Euro vier weniger als beim normalen Ticket. Dafür bräuchtest du siebenunddreißig Euro mehr brutto.",
            "Übernimmt er das Ticket ganz, sparst du sechsundsechzig Euro achtzig im Monat. Das entspricht hundertzweiundzwanzig Euro mehr brutto.",
            "Aber nur, wenn du Bus und Bahn wirklich nutzt. Fährst du sowieso mit dem Auto, ist das Ticket für dich wenig wert.",
        ], draw_ticket),
        Scene("rad", [
            "Das Dienstrad.",
            "Hier ist die entscheidende Frage: Zahlt dein Arbeitgeber das Rad zusätzlich, oder wird dafür ein Teil deines Gehalts umgewandelt?",
            "Zahlt er es zusätzlich, ist das bis Ende zweitausenddreißig steuerfrei. Du fährst das Rad, ohne selbst etwas zu bezahlen.",
            "Bei der Gehaltsumwandlung sinkt dein Brutto um die Leasingrate. Dafür versteuerst du jeden Monat ein Viertel Prozent des Listenpreises als geldwerten Vorteil.",
            "Ein Beispiel: ein Rad für dreitausend Euro, Leasingrate neunzig Euro im Monat. Die Rate ist eine Annahme, echte Angebote unterscheiden sich.",
            "Dein Netto sinkt dadurch nur um dreiundfünfzig Euro vier.",
            "Über sechsunddreißig Monate zahlst du so rund tausendneunhundert Euro netto.",
            "Ob das günstiger ist als ein Kauf, hängt vom Übernahmepreis am Ende ab, davon, was in der Rate alles enthalten ist, und ob du das Rad wirklich fährst.",
        ], draw_rad),
        Scene("bav", [
            "Und die betriebliche Altersvorsorge.",
            "Sie ist kein Geld für heute, sondern Vorsorge für später.",
            "Bei der Entgeltumwandlung zahlst du einen Teil deines Bruttogehalts in einen Vertrag ein, bis zu bestimmten Grenzen steuer- und beitragsfrei.",
            "Und dein Arbeitgeber muss fünfzehn Prozent dazugeben, wenn er dadurch Sozialabgaben spart.",
            "Wandelst du hundert Euro um, sinkt dein Netto nur um fünfundfünfzig Euro fünfundzwanzig.",
            "In den Vertrag fließen aber hundertfünfzehn Euro.",
            "Der Haken: Die spätere Betriebsrente wird versteuert, und meist fallen Kranken- und Pflegeversicherung an. Außerdem zahlst du heute weniger in die gesetzliche Rente ein.",
            "Wie viel am Ende herauskommt, hängt stark vom Vertrag und seinen Kosten ab.",
        ], draw_bav),
        Scene("uebersicht", [
            "Hier alles auf einen Blick, für unsere Beispielperson.",
            "Fünfzig Euro mehr Gehalt: siebenundzwanzig Euro fünfundfünfzig mehr auf dem Konto.",
            "Fünfzig Euro Gutschein: so viel wert wie einundneunzig Euro brutto, wenn du ihn für ohnehin geplante Einkäufe nutzt.",
            "Jobticket, voll bezahlt: wie hundertzweiundzwanzig Euro brutto, wenn du sowieso Bahn fährst.",
            "Dienstrad: zusätzlich gezahlt ein echtes Extra, als Gehaltsumwandlung eher ein günstiger Kauf auf Raten.",
            "Betriebsrente: Vorsorge mit Zuschuss, aber kein Geld für heute.",
        ], draw_uebersicht),
        Scene("paket", [
            "Jetzt ein Vergleich, wie er in Gehaltsgesprächen vorkommt.",
            "Variante A: hundertfünfzig Euro mehr Gehalt. Netto bleiben davon zweiundachtzig Euro achtunddreißig.",
            "Variante B: fünfzig Euro Gutschein plus ein voll bezahltes Jobticket.",
            "Wenn du beides wirklich nutzt, zahlst du jeden Monat hundertsechzehn Euro achtzig weniger. Das entspricht zweihundertdreizehn Euro mehr brutto.",
            "Und für deinen Arbeitgeber? Die Gehaltserhöhung kostet ihn mit seinem Anteil zur Sozialversicherung rund hundertzweiundachtzig Euro im Monat, das Paket rund hundertdreizehn.",
            "Darum lohnt es sich, in einer Verhandlung auch nach Extras zu fragen. Aber nur nach denen, die du wirklich nutzt.",
        ], draw_paket),
        Scene("fragen", [
            "Bevor du dich für ein Extra entscheidest, frag nach diesen fünf Dingen.",
            "Erstens: Was zahle ich selbst? Gibt es einen Eigenanteil?",
            "Zweitens: Lässt sich das Extra mit anderen kombinieren, oder teilen sie sich ein Budget?",
            "Drittens: Was passiert mit Guthaben, das ich nicht nutze? Und wie lange gilt ein Gutschein?",
            "Viertens: Ab wann kann ich es nutzen, zum Beispiel schon in der Probezeit, und wie melde ich mich an?",
            "Und fünftens: Zahlt der Arbeitgeber das wirklich zusätzlich, oder wird dafür Gehalt umgewandelt?",
        ], draw_fragen),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Wir rechnen mit dem Steuertarif zweitausendsechsundzwanzig. Der Tarif für zweitausendsiebenundzwanzig war bei Erstellung noch nicht endgültig. Bei diesen Beträgen geht es um wenige Cent.",
            "Zweitens: Was es bei dir gibt und zu welchen Bedingungen, legt dein Arbeitgeber fest. Eigenanteile, Fristen und was sich kombinieren lässt, sind überall anders.",
            "Drittens: Steuerfreie Zuschüsse zum Jobticket mindern die Entfernungspauschale in der Steuererklärung. Und eine Gehaltsumwandlung senkt deine Beiträge zur gesetzlichen Rente.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "Eine Gehaltserhöhung kommt auf dem Konto an, aber nur gut zur Hälfte.",
            "Ein Extra kann deutlich mehr wert sein, aber nur, wenn es zu deinen Ausgaben passt.",
            "Rechne deshalb nicht mit dem Nennwert, sondern mit dem, was du wirklich weniger bezahlst.",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Regeln.",
            "Alle Werte, Annahmen und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Kindergeld oder Kinderfreibetrag? Ab welchem Einkommen sich was lohnt.",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
