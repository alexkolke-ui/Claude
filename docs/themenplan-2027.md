# Themenplan 2027 – Ideen für ~10-Minuten-Videos (Stand 01.12.2026)

Produziert und eingeplant (Montag 17:30): v018 Wie reich bist du? (07.12.), v019 Teilzeit oder Vollzeit (14.12.),
v020 Erben und Schenken (21.12.), v021 Dienstwagen (11.01.), v022 Abfindung (18.01.), v017 Gehalt oder Extras (25.01.). 28.12. und 04.01. bewusst frei (Shorts-Test).

Ziel: Entscheidungs- und Vergleichsfragen aus Sicht des Zuschauers („du“), 8–12 Minuten, echte Rechnung mit
offiziellen Regeln/Daten. Vorbild-Format: `videos/v017_gehalt_oder_extras` (roter Faden, Beispielperson,
Paket-Vergleich, „5 Fragen“, 3 ehrliche Einschränkungen). Keine Anlage-/Produktempfehlung.

Bereits geplant/erschienen (nicht doppeln): Zinseszins, Inflation vs. Lohn, Tagesgeld, Kredite, Mieten/Kaufen,
Brutto-Netto, Weihnachtsgeld, 2026 in Zahlen, Altersvorsorgedepot, gesetzliche Rente, Steuererklärung,
Kindergeld/Freibetrag, Mindestlohn 2027, Festgeld, Sondertilgung, Krankenkasse 2027, Gehalt vs. Extras.

## A. Anlässe 2027 (Termin = wann das Thema gesucht wird)

| Wann | Thema / Arbeitstitel | Stand bei Recherche | Daten/Rechnung |
|---|---|---|---|
| Jan–Feb | **Steuerreform 2027: Wie viel mehr Netto bleibt dir?** (Grundfreibetrag 12.564 €, abgeflachte Progression) | Regierungsentwurf (BT-Drs. 21/8235), noch nicht beschlossen – erst nach Verabschiedung produzieren | `lib/lohn2026.py` auf Tarif 2027 erweitern (BMF-PAP 2027) |
| Jan–Mär | **Frühstart-Rente: 10 € im Monat vom Staat – was wird daraus?** | Bundestag 16.10.2026 beschlossen, Bundesrat ausstehend; Start 01.01.2027, gestaffelte Jahrgänge (Angaben widersprüchlich) | 1.440 € Förderung (6–18 J.), Szenarien mit/ohne Aufstockung; Verbindung zu v009 |
| Jan / laufend | **CO₂-Preis: Was er dich beim Tanken und Heizen kostet – und was 2028 kommt** | Korridor 55–65 €/t für 2027 (Kabinett 12.08.2026, Gesetzesstand unklar); ETS2 auf 2028 verschoben | ~18,5 ct/l Benzin, ~20,7 ct/l Diesel/Heizöl bei 65 €; HVPI-Energiedaten (EZB) vorhanden |
| Mär–Jun | **Rentenerhöhung Juli 2027: Wie viel mehr – und was bleibt netto?** | Prognose ~4,4 % (Rentenwert ~44,39 €), endgültig im Frühjahr | Rente netto (KV/PV, Steuer), Haltelinie 48 % bis 2031 |
| Feb–Jul | **Steuererklärung 2026: Diese Posten bringen dir am meisten** (Ergänzung zu v011) | Regeln 2026 bekannt | Homeoffice, Arbeitsmittel, Handwerker, Spenden – je Rechenbeispiel |
| Jul | **Neue EU-Bargeldregeln ab 10.07.2027** | Laut einer Quelle EU-Geldwäscheverordnung mit Bargeldobergrenze – **vor Produktion amtlich prüfen** | eher Short als Langvideo |
| Sommer | **Urlaub: Wo ist dein Euro mehr wert?** (Wechselkurse + Preisniveau) | Wechselkurse EZB vorhanden; Preisniveau (Eurostat PPP) von hier gesperrt | evtl. Short-Serie |
| Okt–Nov | **Krankenkasse 2028 / Rechengrößen 2028** | Folgejahr | wie v016 |
| Nov–Dez | **Weihnachtsgeld 2027 / Jahresrückblick 2027** | wiederkehrend | wie v007/v008 |

## B. Vergleichsformate (zeitlos, 10 min tragfähig)

Priorität nach: Suchinteresse/Konkurrenz-Erfolg × Alleinstellung (HR-Wissen) × Datenlage.

| # | Arbeitstitel | Warum | Datenlage |
|---|---|---|---|
| 1 | **Wie reich bist du im Vergleich? Vermögen der Deutschen nach Zehnteln** | Erfolgreichstes Konkurrenzformat („Wie reich bist du für dein Alter?“) | EZB Distributional Wealth Accounts (`DWA`, Nettovermögen je Haushalt nach Dezilen, quartalsweise) – per API erreichbar |
| 2 | **Teilzeit oder Vollzeit: Was kostet dich jede Stunde weniger – heute und in der Rente?** | HR-Thema, hohe Relevanz | `lib/lohn2026.py` + Entgeltpunkte (wie v010) |
| 3 | **Dienstwagen oder Gehaltserhöhung?** (1 %-Regel, E-Auto 0,25 %, Fahrten Wohnung–Arbeit) | HR, Fortsetzung von v017 | Regeln EStG; Brutto-Netto-Rechner |
| 4 | **Abfindung: Was davon wirklich bleibt** (Fünftelregelung nur noch über die Steuererklärung) | HR, hohes Suchinteresse | EStG § 34; Rechner erweitern |
| 5 | **Minijob, Midijob oder Teilzeit: Wo bleibt am meisten?** (Übergangsbereich, Grenze 633 €) | HR, viele Betroffene | SV-Regeln 2027 |
| 6 | **Steuerklasse 3/5 oder 4/4 (Faktor)? Was Ehepaare wirklich bekommen** | Dauerbrenner in der Suche | PAP; **vorher prüfen, ob die Abschaffung von 3/5 beschlossen ist** |
| 7 | **Auto: Leasing, Finanzierung oder bar kaufen?** | klassische Entscheidungsfrage | Bundesbank-Kreditzinsen (wie v004) |
| 8 | **Was ein normales Leben heute kostet – gegenüber 2002** | knüpft an Euro-Jubiläum an | HVPI-Unterindizes (EZB) vorhanden |
| 9 | **Erben und Schenken: Wie viel ist steuerfrei?** | zeitlos, offizielle Freibeträge | ErbStG |
| 10 | **Angestellt oder selbstständig: Was brauchst du als Stundensatz für das gleiche Netto?** | HR + Rechnung | SV/Steuer, eigene Annahmen offenlegen |

Bewusst vorsichtig: „Vermietete Wohnung vs. ETF“ (Konkurrenz-Hit) nur als neutrale Modellrechnung ohne
Produktbezug; „Bürgergeld/Grundsicherung vs. Mindestlohn“ hat großes Reichweitenpotenzial, ist aber politisch
aufgeladen – nur mit amtlichen Zahlen und neutraler Sprache.

## C. Lücken gegenüber vergleichbaren Kanälen

Aus der Konkurrenzanalyse (Nachgerechnet, Was lohnt sich?, FinanzKlar, Geldwerk; Stand 01.12.2026):
- **Persönlicher Vergleich** („Wie viel verdienst du / wie reich bist du im Vergleich?“) – fehlt bei uns ganz → B1, später Einkommen.
- **Große Lebensentscheidungen** (Auto, Teilzeit, Selbstständigkeit, Immobilie vermieten) – fehlen bis auf Mieten/Kaufen → B2, B7, B10.
- **„Neue Regeln“-Überblicke** (FinanzKlar) – teilweise abgedeckt; Steuerreform 2027 und Frühstart-Rente fehlen → A.
- **Kooperationen** – noch keine; Anfrage an Nachgerechnet / Was lohnt sich? z. B. zu B1.

## Quellen der Recherche (01.12.2026)
- Verbraucherzentrale NRW, Änderungen 2027: https://www.verbraucherzentrale.nrw/aenderungen2027
- Bundesregierung, Einkommensteuerreform 2027: https://www.bundesregierung.de/breg-de/aktuelles/einkommensteuerreform-2027-2451192
- DRV, Frühstart-Rente im Bundestag beschlossen: https://www.deutsche-rentenversicherung.de/DRV/DE/Ueber-uns-und-Presse/Presse/Meldungen/2026/261019_fruehstartrente_faq.html
- Bundestag hib 692/2026 (CO₂-Preis): https://www.bundestag.de/presse/hib/kurzmeldungen-1210950
- ZfK, CO₂-Preis 2027: https://www.zfk.de/politik/deutschland/co2-preis-2027-einigung-union-spd-behg-ets2
- Rentenerhöhung 2027 (Prognose): https://www.stuttgarter-zeitung.de/wirtschaft/rentenerhoehung-prognose-fuer-die-jahre-2027-2028-und-2029-79635844.html
- EZB Data Portal, Distributional Wealth Accounts (DWA): https://data.ecb.europa.eu/
