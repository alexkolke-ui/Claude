# Autopilot – Wochenablauf für Rechenweg

Freigegeben vom Kanalinhaber am 01.12.2026: Jede Woche eigenständig auswerten, recherchieren, produzieren und
**privat mit festem Termin** einplanen. Gestartet wird der Ablauf von zwei geplanten Aufgaben:
**Montag ~05:45 (Hauptlauf)** und **Dienstag ~09:45 (Nachlauf für restliche Uploads)**, Europe/Berlin.
Projektregeln stehen in `CLAUDE.md` – sie gelten vollständig. Diese Datei regelt nur den Wochenablauf.

## 0. Arbeitsstand herstellen
```bash
git fetch origin claude/youthful-clarke-a4cr9d && git checkout -B work FETCH_HEAD
```
Gearbeitet wird auf dem Stand des Produktions-Branches `claude/youthful-clarke-a4cr9d`. Am Ende:
`git push origin HEAD:claude/youthful-clarke-a4cr9d` (nur Fast-Forward; bei Ablehnung `git fetch` + `git merge`,
nie force-push). Zusätzlich auf den eigenen Sitzungs-Branch pushen, falls die Umgebung einen vorgibt.

## 1. Auswerten (nur Montag)
- `python3 -m lib.analytics 7` und `python3 -m lib.analytics 28` → Berichte liegen in `reports/`.
- Kurz notieren: Top-/Flop-Videos (Aufrufe pro Tag seit Veröffentlichung), Formate (Langvideo Mo/Do, Short-Kartenformate,
  freie Formate s068+), Zugriffsquellen. Vergleichswerte: Memory-Notiz „shorts-baseline-metrics“.
- Konsequenz für die Themenwahl ableiten (mehr von dem, was läuft). Nicht mit unter ~100 Aufrufen argumentieren.

## 2. Recherchieren (nur Montag)
- `python3 -m lib.kalender 70 --frei` → belegte und freie Slots (Upload-Playlist + Suche; nie doppelt belegen).
- Themen aus `docs/themenplan-2027.md` + aktuelle Anlässe (Gesetze, Termine, neue Daten von EZB/Bundesbank).
- **Gesetzesstand immer prüfen** (amtliche Quelle oder mehrere seriöse Quellen). Ist etwas nur Entwurf/unklar:
  Thema überspringen und im Bericht vermerken. Steuerreform 2027 und Frühstart-Rente erst nach Bundesrat.
- Keine Dopplung mit bereits geplanten Videos (Titel im Kalender prüfen).

## 3. Produzieren
Pro Woche höchstens: **2 Langvideos** + **8 Shorts** (davon 2–4 begleitende Shorts zum Langvideo, Rest freie Formate).
- Langvideo: `videos/vNNN_slug/` nach Vorlage `v017`–`v022` (roter Faden, Beispielperson, Tabellen, „5 Fragen“,
  „3 ehrliche Einschränkungen“, Fazit, Outro mit dem tatsächlich nächsten Langvideo laut Kalender). 5–9 min.
  Thumbnail mit `lib/thumb.py` (Texte kurz halten, Vorschau ansehen!), `metadata.md` mit Kapiteln aus `timing.json`.
- Begleit-Shorts zum Langvideo: `lib/shorts.py`-Formate, Zahlen aus dem Modell des Langvideos importieren,
  Beschreibung mit „▶ Ganzes Video: https://youtu.be/ID“ (ID erst nach dem Upload bekannt → Langvideo zuerst hochladen).
- Freie Shorts: `lib/shortkit.py` / `lib/race.py` / `lib/rank.py` (Vorlagen s068–s083), echte Daten als CSV mit Quellkopf.
- Nummern: nächste freie `vNNN` bzw. `sNNN` (höchste vorhandene + 1).
- **Jede gesprochene Zahl per `assert`**. Schlägt eine Prüfung fehl oder ist eine Zahl nicht belegbar: Video
  nicht hochladen, im Bericht melden.
- Vorschau prüfen (`--preview`, Kontaktbogen ansehen): keine Überlappungen, nichts außerhalb des Bildes/sicheren Bereichs.
- Keine internen Firmeninformationen, keine Produktempfehlungen, keine Anlageberatung, KI-Stimme offenlegen.

## 4. Einplanen
- Upload: `python3 -m lib.youtube upload videos/<slug> --publish-at "YYYY-MM-DD HH:MM"` (bleibt privat).
- **Termine mindestens 5 Tage in der Zukunft**, nur freie Slots: Langvideo Mo (zusätzlich) oder Do 17:30; Shorts 17:00
  (freie Formate bevorzugt freitags; donnerstags kein Short). Nie sofort öffentlich.
- Langvideos in `brand/playlists.json` eintragen, danach `python3 -m lib.playlists`.
- **YouTube-Kontingent**: ca. 10.000 Einheiten/Tag (Upload ~1.600, Untertitel ~400, Thumbnail ~50, Kalender-Suche ~300).
  Montags höchstens ~4 Uploads; Rest bleibt fertig gerendert im Repo-Plan und wird am **Dienstag** hochgeladen.
  Da `output/` nicht im Repo liegt, schreibt der Montagslauf eine Liste offener Uploads in den Wochenbericht
  (Slug + Termin); der Dienstagslauf rendert diese bei Bedarf neu (TTS-Cache fehlt → kostet TTS-Kontingent) und lädt hoch.
  Bei `quotaExceeded` abbrechen und im Bericht vermerken.

## 5. Bericht
- `reports/woche-YYYY-MM-DD.md`: Auswertung (5–10 Zeilen), gewählte Themen + Begründung, neue Videos mit Link/Termin,
  offene Uploads, übersprungene Themen mit Grund, **Fragen an den Kanalinhaber** (z. B. Praxissicht bei HR-Themen).
- Committen und pushen (siehe 0). Die Zusammenfassung ist auch die letzte Nachricht der Sitzung (Push-Benachrichtigung).

## Dienstag-Nachlauf
1. Arbeitsstand herstellen (0), neuesten `reports/woche-*.md` lesen.
2. Offene Uploads abarbeiten (rendern falls nötig, hochladen, einplanen, Playlists), Begleit-Shorts mit Langvideo-ID.
3. Bericht um „Nachlauf“ ergänzen, committen, pushen. Gibt es nichts zu tun: kurz bestätigen und beenden.
