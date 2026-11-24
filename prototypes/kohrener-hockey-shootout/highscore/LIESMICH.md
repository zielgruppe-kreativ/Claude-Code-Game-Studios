<!-- PROTOTYPE - NOT FOR PRODUCTION -->
# Highscore-Liste (PHP + SQLite)

Speichert die Einträge aus dem Spiel und zeigt die Bestenliste. Läuft auf fast jedem Webspace mit
PHP 7.4 oder neuer und der Erweiterung `pdo_sqlite`. Eine MySQL-Datenbank ist nicht nötig.

| Datei | Wofür |
|---|---|
| `api.php` | Schnittstelle: Eintrag aus dem Spiel annehmen, Top-Liste liefern, Export, Löschen |
| `index.php` | öffentliche Bestenliste (auch zum Einbetten) |
| `config.php` | Einstellungen: erlaubte Domains, Texte und Farben der Seite |
| `config.local.php` | geheime Werte (Admin-Schlüssel), nicht im Repository |
| `lib.php` | Logik (wird nicht direkt aufgerufen) |
| `daten/` | hier entsteht `scores.sqlite`, per `.htaccess` gesperrt |
| `test/test.php` | Tests: `php highscore/test/test.php` |

## Wertung

- **Jedes eingetragene Spiel ist ein eigener Eintrag**, mit Datum. Eine Person kann also mehrmals
  in der Liste stehen, auch unter demselben Namen.
- Im Spiel steht nach dem Eintragen der Platz dieses Spiels und ob es ein neuer persönlicher Bestwert
  ist (je E-Mail-Adresse).
- Bei Gleichstand steht vorn, wer die Punktzahl zuerst erreicht hat.
- Die Seite zählt „Teilnehmende“ als verschiedene E-Mail-Adressen.
- Eine Datenbank aus der früheren Fassung (ein Eintrag je E-Mail) wird beim ersten Aufruf
  automatisch übernommen.
- E-Mail-Adressen sind nie öffentlich: nicht auf der Seite, nicht in der Antwort an das Spiel.

## Einrichten

1. **`config.local.php` anlegen** (neben `config.php`, wird nicht ins Repository übernommen):
   ```php
   <?php return ['admin_token' => 'langer-zufälliger-schlüssel'];
   ```
   Mindestens 20 Zeichen. Ohne ihn sind Export und Löschen abgeschaltet. Diese Datei mit hochladen.
   **`config.php` anpassen:**
   - `allowed_origins`: nur nötig, wenn das Spiel auf einer **anderen** Domain liegt als dieser
     Ordner, z. B. `['https://www.kohrener.de']`.
   - `db_file`: am besten außerhalb des Web-Ordners, falls das Hosting das erlaubt.
   - Texte, Logo, Farben und Datenschutz-Link der Bestenliste unter `page`.
2. **Hochladen:** den ganzen Spielordner (oder nur `highscore/`) per FTP. Der Ordner `daten/`
   muss für PHP beschreibbar sein.
3. **Im Spiel eintragen** (`config.js`, `CONTENT.highscore`):
   ```js
   endpoint: 'highscore/api.php',   // bei anderer Domain die volle Adresse
   listUrl: 'highscore/',           // Link „Ganze Bestenliste ansehen“
   privacyUrl: 'https://…/datenschutz',
   ```
4. **Prüfen:** `…/highscore/` im Browser öffnen, dort steht „Noch keine Einträge“. Einmal spielen
   und eintragen. Prüfen, dass `…/highscore/daten/scores.sqlite` **nicht** abrufbar ist (403).

Bei **nginx** gelten die `.htaccess`-Dateien nicht. Dann `daten/` außerhalb des Web-Ordners legen
(`db_file`) oder den Zugriff auf `daten/`, `test/`, `config.php` und `lib.php` in der
Server-Konfiguration sperren.

## Einbetten

```html
<iframe src="https://…/highscore/?eingebettet=1" style="width:100%;height:640px;border:0"></iframe>
```
Eingebettet ohne Logo und Überschrift, mit transparentem Hintergrund.

## Export und Löschen

- **Alle Einträge als CSV** (für Excel, eine Zeile je Spiel, mit E-Mail, Datum und Einwilligungszeitpunkt):
  `…/highscore/api.php?aktion=export&token=DEIN_SCHLÜSSEL`
- **Alle Einträge einer Person löschen** (z. B. auf Löschanfrage):
  ```
  curl -X POST "…/highscore/api.php?aktion=loeschen&token=DEIN_SCHLÜSSEL" -H "Content-Type: application/json" -d "{\"email\":\"person@example.com\"}"
  ```
Den Link mit dem Schlüssel nicht weitergeben und nicht in Mails verschicken.

## Schutz

- Punkte werden auf Plausibilität geprüft: höchstens so viele, wie mit der Anzahl Tore möglich ist.
  Ändert ihr `pointsGoal`, `pointsStreak`, `pointsPerfect` oder `pointsCorner` in `config.js`,
  die gleichen Werte in `config.php` eintragen.
- Höchstens 20 Einträge je Anschluss in 10 Minuten (`rate_max`, `rate_window_s`). Die IP-Adresse
  wird dafür nur als Prüfsumme gespeichert und nach dem Zeitfenster gelöscht.
- Grenze: Ein Browserspiel kann man nie vollständig gegen Schummeln absichern. Wer die Anfrage
  von Hand baut, kann plausible, aber nicht erspielte Punkte eintragen. Bei einem Gewinnspiel mit
  Preisen die Spitzenplätze vor der Vergabe ansehen und im Zweifel streichen.

## Datenschutz (Hinweise, keine Rechtsberatung)

Gespeichert werden je Spiel Name, E-Mail, Punkte, Tore, beste Serie und die Zeitpunkte von Eintrag
und Einwilligung. Öffentlich sind nur Name, Punkte, Tore und Datum. Die Einwilligung holt das Spiel per Häkchen ein. In der
Datenschutzerklärung (Link `privacyUrl`) sollte stehen: Zweck (Bestenliste, ggf. Gewinnspiel),
Speicherdauer, was öffentlich angezeigt wird (nur Name und Punkte) und wie man Löschung verlangt.
