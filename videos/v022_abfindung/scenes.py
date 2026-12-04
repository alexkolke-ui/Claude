"""Video 022: Abfindung – was davon wirklich bleibt. Sozialversicherung, Steuer, Fünftelregelung, Auszahlungszeitpunkt,
Arbeitslosengeld. Regeln: § 1a KSchG, § 34 EStG (Fünftelregelung, seit 2025 nur über die Steuererklärung),
§§ 158, 159 SGB III. Steuer: Grundtarif 2026 als Näherung (lib/lohn2026.py)."""
import lib.lohn2026 as L
from lib.engine import Scene
from lib.gfx import AMBER, BLUE, FG, GRAY, GREEN, MUTED, RED, VIOLET, W, card, eur, fade, prog, rrect, text
from lib.longform import cards, fazit, footer, hook_two, numbered, outro, table, title

L.rechengroessen_2027()

# ---------------------------------------------------------------- model
MONAT, JAHRE, FAKTOR = 5000, 8, 0.5
ABF = MONAT * JAHRE * FAKTOR
LOHN_DEZ = 12 * MONAT                 # Auszahlung im Dezember: volles Jahresgehalt im selben Jahr
LOHN_JAN = 6 * MONAT                  # Auszahlung im Januar: Beispiel neuer Job ab Juli (30.000 €)

ST_DEZ_OHNE = L.steuer_abfindung(LOHN_DEZ, ABF, fuenftel=False)
ST_DEZ_MIT = L.steuer_abfindung(LOHN_DEZ, ABF, fuenftel=True)
ST_JAN_MIT = L.steuer_abfindung(LOHN_JAN, ABF, fuenftel=True)
N_DEZ_KONTO = ABF - ST_DEZ_OHNE
ZURUECK = ST_DEZ_OHNE - ST_DEZ_MIT
N_DEZ = ABF - ST_DEZ_MIT
N_JAN = ABF - ST_JAN_MIT
VORTEIL_JAN = N_JAN - N_DEZ

# Every number spoken in the narration is checked here.
assert ABF == 20_000
assert ST_DEZ_OHNE == 7483 and N_DEZ_KONTO == 12_517
assert ST_DEZ_MIT == 6930 and ZURUECK == 553 and N_DEZ == 13_070
assert ST_JAN_MIT == 5270 and N_JAN == 14_730 and VORTEIL_JAN == 1660

SRC = "Beispiel: 5.000 € im Monat, 8 Jahre, 20.000 € Abfindung · StKl I, ohne Kirchensteuer · Einkommensteuer-Tarif 2026"


# ---------------------------------------------------------------- scenes
def draw_hook(img, d, t, S):
    hook_two(d, t, S, "Abfindung: Was bleibt von 20.000 €?",
             (1, "Auszahlung im Dezember", eur(N_DEZ), "nach Steuererklärung", BLUE),
             (2, "Auszahlung im Januar", eur(N_JAN), "Beispiel: neuer Job ab Juli", GREEN),
             (3, "Steuer, Fünftelregelung, Arbeitslosengeld – nachgerechnet"), SRC)


def draw_wege(img, d, t, S):
    title(d, t, "Wie kommt es zur Abfindung?", S.c(0), "Einen allgemeinen Anspruch gibt es nicht")
    cards(d, t, [(S.c(1), "Aufhebungsvertrag", "beide Seiten einigen sich – Abfindung, Enddatum und Fälligkeit sind Verhandlungssache", BLUE),
                 (S.c(2), "Vergleich vor dem Arbeitsgericht", "nach Kündigung und Klage – hängt u. a. davon ab, wie angreifbar die Kündigung ist", AMBER),
                 (S.c(3), "Kündigung mit Angebot (§ 1a KSchG)", "betriebsbedingt, Hinweis im Schreiben, keine Klage binnen 3 Wochen", GREEN)],
          y0=250, h=170, gap=30)
    footer(d, prog(t, S.c(1), 0.5), "§ 1a Kündigungsschutzgesetz")


def draw_formel(img, d, t, S):
    title(d, t, "Die Faustformel", S.c(0), "gesetzlich nur beim Angebot nach § 1a KSchG")
    a = prog(t, S.c(1), 0.5)
    if a > 0:
        card(d, (250, 260, 1670, 480), a, GREEN)
        text(d, (W / 2, 330), "0,5 Monatsverdienste × Beschäftigungsjahre", 44, FG, a, "mm", "Black")
        text(d, (W / 2, 420), "5.000 € × 8 Jahre × 0,5 = 20.000 € brutto", 50, GREEN, prog(t, S.c(2), 0.5), "mm",
             "Black")
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        rrect(d, (250, 560, 1670, 680), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 620), "Realistischer Verhandlungsstart – kein Anspruch, kein Erwartungswert", 38, AMBER, a,
             "mm", "Black")
    footer(d, prog(t, S.c(1), 0.5), "§ 1a Abs. 2 KSchG")


def draw_sv(img, d, t, S):
    title(d, t, "Sozialabgaben und Steuer", S.c(0))
    for i, (ci, head, val, sub, col) in enumerate(((1, "Sozialversicherung", "frei", "bei echter Entschädigung für den Jobverlust", GREEN),
                                                   (2, "Einkommensteuer", "fällig", "voll steuerpflichtig", RED))):
        a = prog(t, S.c(ci), 0.5)
        if a <= 0:
            continue
        x0 = 300 + i * 720
        card(d, (x0, 260, x0 + 600, 560), a, col)
        text(d, (x0 + 300, 320), head, 36, MUTED, a, "mm", "SemiBold")
        text(d, (x0 + 300, 430), val, 84, col, a, "mm", "Black")
        text(d, (x0 + 300, 510), sub, 26, FG, a, "mm", "Medium")
    a = prog(t, S.c(3), 0.5)
    text(d, (W / 2, 680), "Offener Lohn oder Bonus wird nicht beitragsfrei, nur weil er „Abfindung“ heißt.", 34, AMBER,
         a, "mm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_dezember(img, d, t, S):
    title(d, t, "Auszahlung im Dezember", S.c(0), "im selben Jahr wie 60.000 € Gehalt")
    rows = [(S.c(1), [("Abfindung brutto", FG), (eur(ABF), FG)], GRAY),
            (S.c(2), [("Steuer ohne Fünftelregelung", FG), ("−" + eur(ST_DEZ_OHNE), RED)], RED),
            (S.c(2) + 1.0, [("landet zunächst auf dem Konto", FG), (eur(N_DEZ_KONTO), BLUE)], BLUE),
            (S.c(4), [("zurück über die Steuererklärung", FG), ("+" + eur(ZURUECK), GREEN)], GREEN),
            (S.c(5), [("bleibt am Ende", FG), (eur(N_DEZ), GREEN)], GREEN)]
    table(d, t, rows, [(290, "", "lm"), (1450, "", "mm")], y0=270, row_h=120)
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_fuenftel(img, d, t, S):
    title(d, t, "So funktioniert die Fünftelregelung", S.c(0), "§ 34 EStG")
    steps = [(S.c(1), "1. Ein Fünftel der Abfindung zum übrigen Einkommen rechnen", BLUE),
             (S.c(1) + 1.5, "2. Die Mehrsteuer auf dieses Fünftel ermitteln", BLUE),
             (S.c(1) + 3.0, "3. Diese Mehrsteuer mal fünf", BLUE)]
    for i, (st, s, col) in enumerate(steps):
        a = prog(t, st, 0.5)
        card(d, (250, 250 + i * 120, 1670, 350 + i * 120), a, col)
        text(d, (300, 300 + i * 120), s, 38, FG, a, "lm", "Bold")
    a = prog(t, S.c(2), 0.5)
    text(d, (250, 680), "Seit 2025: nur noch über die Steuererklärung, nicht mehr beim Lohnsteuerabzug.", 34, AMBER, a,
         "lm", "Bold")
    a = prog(t, S.c(3), 0.5)
    text(d, (250, 760), "Voraussetzung: Zusammenballung – mehr als ohne Jobverlust im selben Jahr zugeflossen wäre.",
         30, MUTED, a, "lm", "Medium")
    footer(d, prog(t, S.c(1), 0.5), "§ 34 Abs. 1 EStG · Wachstumschancengesetz (ab 2025)")


def draw_januar(img, d, t, S):
    title(d, t, "Dezember oder Januar?", S.c(0), "Steuer mit Fünftelregelung, nach Steuererklärung")
    rows = [(S.c(1), [("Dezember (60.000 € Gehalt im Jahr)", FG), ("−" + eur(ST_DEZ_MIT), RED), (eur(N_DEZ), BLUE)], BLUE),
            (S.c(2), [("Januar (30.000 € Gehalt im Jahr)", FG), ("−" + eur(ST_JAN_MIT), AMBER), (eur(N_JAN), GREEN)],
             GREEN)]
    table(d, t, rows, [(290, "Auszahlung", "lm"), (1150, "Steuer", "mm"), (1500, "bleibt", "mm")], y0=320, row_h=150)
    a = prog(t, S.c(3), 0.5)
    if a > 0:
        rrect(d, (250, 650, 1670, 760), 20, fill=fade((44, 38, 20), a), outline=fade(AMBER, a * 0.6), width=2)
        text(d, (W / 2, 705), f"+{eur(VORTEIL_JAN)} – wenn das übrige Einkommen im Folgejahr niedriger ist", 38,
             AMBER, a, "mm", "Black")
    a = prog(t, S.c(4), 0.5)
    text(d, (W / 2, 840), "Fälligkeit vorher vereinbaren · Geld fließt wirklich im Januar · nicht auf zwei Jahre aufteilen",
         30, FG, a, "mm", "Bold")
    footer(d, prog(t, S.c(1), 0.5), SRC)


def draw_alg(img, d, t, S):
    title(d, t, "Und das Arbeitslosengeld?", S.c(0), "§§ 158, 159 SGB III")
    cards(d, t, [(S.c(1), "Die Abfindung wird nicht vom Arbeitslosengeld abgezogen", "aber sie kann Folgen haben:", GREEN),
                 (S.c(2), "Sperrzeit: in der Regel 12 Wochen", "bei Aufhebungsvertrag ohne wichtigen Grund", RED),
                 (S.c(3), "Ruhen des Anspruchs", "wenn das Arbeitsverhältnis vor Ablauf der Kündigungsfrist endet", AMBER)],
          y0=250, h=170, gap=30)
    a = prog(t, S.c(4), 0.5)
    text(d, (250, 880), "Vor der Unterschrift: Enddatum und Sperrzeitrisiko getrennt prüfen.", 34, AMBER, a, "lm",
         "Bold")
    footer(d, prog(t, S.c(1), 0.5), "Sperrzeit (§ 159) und Ruhen (§ 158) sind zwei verschiedene Dinge")


def draw_fragen(img, d, t, S):
    title(d, t, "5 Fragen vor der Unterschrift", S.c(0))
    cards(d, t, [(S.c(1), "1. Ist es eine echte Abfindung?", "oder steckt offener Lohn, Urlaub oder Bonus darin?", BLUE),
                 (S.c(2), "2. Wann endet das Arbeitsverhältnis?", "Kündigungsfrist eingehalten? Sonst ruht das Arbeitslosengeld", AMBER),
                 (S.c(3), "3. Droht eine Sperrzeit?", "Gibt es einen wichtigen Grund?", RED),
                 (S.c(4), "4. Wann wird die Abfindung fällig?", "Dezember oder Januar – vorher festlegen", GREEN),
                 (S.c(5), "5. Was gilt fürs Zeugnis und die Freistellung?", "gleich mitverhandeln", VIOLET)],
          y0=220, h=125, gap=15)


def draw_grenzen(img, d, t, S):
    numbered(d, t, S, [(1, "Steuer genähert", "Tarif 2026, ohne Kirchensteuer, ohne weitere Einkünfte oder Abzüge."),
                       (2, "Arbeitslosengeld nicht gerechnet", "Es erhöht über den Progressionsvorbehalt den Steuersatz."),
                       (3, "Vor der Unterschrift beraten lassen", "Agentur für Arbeit, Fachanwalt oder Gewerkschaft.")],
             "3 ehrliche Einschränkungen")


def draw_fazit(img, d, t, S):
    fazit(d, t, S, "Was bleibt von der Abfindung?", [
        (1, BLUE, "Dezember:", "12.517 € aufs Konto, 13.070 € nach Steuererklärung"),
        (2, GREEN, "Januar (weniger Einkommen):", "14.730 € – rund 1.660 € mehr"),
        (3, AMBER, "Vorher klären:", "Enddatum, Sperrzeit, Fälligkeit")])


def draw_outro(img, d, t, S):
    outro(d, t, S, ["Lohnt sich deine", "Steuererklärung?", "Donnerstag, 17:30 Uhr"])


def scenes():
    return [
        Scene("hook", [
            "Nach acht Jahren im Job bekommst du eine Abfindung: zwanzigtausend Euro.",
            "Wird sie im Dezember ausgezahlt, bleiben dir am Ende dreizehntausendsiebzig Euro.",
            "Wird sie erst im Januar ausgezahlt, können es vierzehntausendsiebenhundertdreißig sein.",
            "Wir rechnen nach, was von einer Abfindung bleibt, wie die Fünftelregelung funktioniert und worauf du beim Arbeitslosengeld achten musst.",
        ], draw_hook),
        Scene("wege", [
            "Zuerst: Einen allgemeinen Anspruch auf eine Abfindung gibt es nicht. Sie entsteht meist auf einem von drei Wegen.",
            "Beim Aufhebungsvertrag einigen sich beide Seiten. Abfindung, Enddatum und Fälligkeit sind Verhandlungssache.",
            "Beim Vergleich vor dem Arbeitsgericht einigen sich beide Seiten nach einer Kündigung und Klage. Wie hoch die Abfindung ausfällt, hängt auch davon ab, wie angreifbar die Kündigung ist.",
            "Und dann gibt es den gesetzlich geregelten Sonderfall: eine betriebsbedingte Kündigung mit Abfindungsangebot. Der Arbeitgeber weist im Kündigungsschreiben darauf hin, und du lässt die dreiwöchige Klagefrist verstreichen.",
        ], draw_wege),
        Scene("formel", [
            "Daher kommt auch die bekannte Faustformel.",
            "Ein halbes Monatsgehalt pro Beschäftigungsjahr.",
            "In unserem Beispiel: fünftausend Euro mal acht Jahre mal null Komma fünf, also zwanzigtausend Euro brutto.",
            "Als Verhandlungsstart ist das realistisch. Einen Anspruch darauf gibt es aber nur in diesem Sonderfall, und in Verhandlungen kann es mehr oder weniger werden.",
        ], draw_formel),
        Scene("sv", [
            "Was geht von der Abfindung ab?",
            "Eine echte Entschädigung für den Verlust des Arbeitsplatzes ist frei von Sozialabgaben.",
            "Steuern fallen aber voll an.",
            "Achtung: Offener Lohn, Urlaubsabgeltung oder ein Bonus werden nicht beitragsfrei, nur weil sie im Vertrag Abfindung heißen.",
        ], draw_sv),
        Scene("dezember", [
            "Fall eins: Die Abfindung kommt im Dezember, im selben Jahr wie sechzigtausend Euro Gehalt.",
            "Brutto zwanzigtausend Euro.",
            "Beim Lohnsteuerabzug wird die Fünftelregelung nicht mehr berücksichtigt. Es gehen rund siebentausendvierhundertdreiundachtzig Euro Steuern ab, auf dem Konto landen zunächst zwölftausendfünfhundertsiebzehn Euro.",
            "Mit der Steuererklärung kannst du die Fünftelregelung nutzen.",
            "Dann kommen rund fünfhundertdreiundfünfzig Euro zurück.",
            "Am Ende bleiben dreizehntausendsiebzig Euro.",
        ], draw_dezember),
        Scene("fuenftel", [
            "Wie funktioniert die Fünftelregelung?",
            "Das Finanzamt rechnet so, als hättest du nur ein Fünftel der Abfindung bekommen, und multipliziert die Mehrsteuer darauf mit fünf. Das dämpft die Steuerprogression.",
            "Seit zweitausendfünfundzwanzig passiert das nicht mehr beim Lohnsteuerabzug, sondern nur noch über die Steuererklärung. Du musst sie also abgeben, auch wenn du sonst nicht müsstest.",
            "Und es gibt eine Voraussetzung: Die Einkünfte müssen zusammengeballt sein, also mehr, als du im selben Jahr ohne den Jobverlust bekommen hättest.",
        ], draw_fuenftel),
        Scene("januar", [
            "Fall zwei: Die Abfindung kommt im Januar. Im neuen Jahr hast du zum Beispiel erst ab Juli einen neuen Job, also dreißigtausend Euro Gehalt.",
            "Im Dezember-Fall zahlst du mit Fünftelregelung sechstausendneunhundertdreißig Euro Steuern, es bleiben dreizehntausendsiebzig Euro.",
            "Im Januar-Fall nur fünftausendzweihundertsiebzig Euro, es bleiben vierzehntausendsiebenhundertdreißig.",
            "Das sind tausendsechshundertsechzig Euro mehr, weil dein übriges Einkommen in dem Jahr niedriger ist.",
            "Damit das klappt, müsst ihr die Fälligkeit vereinbaren, bevor sie eintritt, und das Geld muss wirklich erst im Januar fließen. Eine Aufteilung auf zwei Jahre gefährdet dagegen die Fünftelregelung.",
        ], draw_januar),
        Scene("alg", [
            "Und das Arbeitslosengeld?",
            "Die Abfindung wird nicht einfach vom Arbeitslosengeld abgezogen.",
            "Aber ein Aufhebungsvertrag kann ohne wichtigen Grund eine Sperrzeit auslösen, in der Regel zwölf Wochen.",
            "Davon getrennt kann der Anspruch ruhen, wenn das Arbeitsverhältnis vor Ablauf der Kündigungsfrist endet, die der Arbeitgeber hätte einhalten müssen.",
            "Prüf deshalb vor der Unterschrift Enddatum und Sperrzeitrisiko getrennt.",
        ], draw_alg),
        Scene("fragen", [
            "Fünf Fragen vor der Unterschrift.",
            "Erstens: Ist es eine echte Abfindung, oder steckt offener Lohn, Urlaub oder Bonus darin?",
            "Zweitens: Wann endet das Arbeitsverhältnis, und ist die Kündigungsfrist eingehalten?",
            "Drittens: Droht eine Sperrzeit, und gibt es einen wichtigen Grund?",
            "Viertens: Wann wird die Abfindung fällig, im Dezember oder im Januar?",
            "Und fünftens: Was gilt für Zeugnis und Freistellung? Das lässt sich oft gleich mitverhandeln.",
        ], draw_fragen),
        Scene("grenzen", [
            "Drei ehrliche Einschränkungen.",
            "Erstens: Die Steuer ist mit dem Tarif zweitausendsechsundzwanzig genähert, ohne Kirchensteuer und ohne weitere Einkünfte oder Abzüge.",
            "Zweitens: Arbeitslosengeld haben wir nicht eingerechnet. Es ist steuerfrei, erhöht aber über den sogenannten Progressionsvorbehalt den Steuersatz.",
            "Drittens: Vor der Unterschrift lohnt sich Beratung, zum Beispiel bei der Agentur für Arbeit, einem Fachanwalt oder der Gewerkschaft.",
        ], draw_grenzen),
        Scene("fazit", [
            "Das Fazit.",
            "Von zwanzigtausend Euro Abfindung landen bei Auszahlung im Dezember zunächst rund zwölftausendfünfhundert Euro auf dem Konto, nach der Steuererklärung dreizehntausendsiebzig.",
            "Im Januar, mit weniger übrigem Einkommen, können es vierzehntausendsiebenhundertdreißig sein.",
            "Und bevor du unterschreibst: Enddatum, Sperrzeit und Fälligkeit klären.",
        ], draw_fazit),
        Scene("outro", [
            "Das hier ist keine Beratung, sondern Rechnen mit offiziellen Regeln.",
            "Alle Werte, Annahmen und Quellen findest du in der Beschreibung.",
            "Wenn du solche Rechnungen magst, dann abonnier den Kanal.",
            "Im nächsten Video: Lohnt sich deine Steuererklärung? So viel kommt wirklich zurück.",
            "Bis dann.",
        ], draw_outro, extra=6.0),
    ]
