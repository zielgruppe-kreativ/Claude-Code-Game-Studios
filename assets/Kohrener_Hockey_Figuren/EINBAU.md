# Kohrener Hockey-Shootout – freigestellte Figuren

Umgesetzt nach **Weg A: Einzelteile** der mitgelieferten Anleitung.
Alle fünf Spielgrafiken sind RGBA-PNGs mit echtem transparentem Hintergrund, ohne Boden und ohne Bodenschatten.

## Dateien

| Datei in `assets/` | Größe | Inhalt |
|---|---|---|
| `spieler-koerper.png` | 1500 × 1250 px | Rückansicht, Nr. 10; Hände vor dem Körper verdeckt; ohne Schläger |
| `spieler-schlaeger.png` | 1500 × 1250 px | Vollständiger Schläger einschließlich des verdeckten Schafts |
| `torwart-koerper.png` | 1200 × 1250 px | Kopf, Rumpf, Hose, Schoner und Schlittschuhe; ohne Arme |
| `torwart-blocker.png` | 1200 × 1250 px | Aus Schützensicht linker Arm mit Blocker und Schläger |
| `torwart-fanghand.png` | 1200 × 1250 px | Aus Schützensicht rechter Arm mit Fanghandschuh |

Die fünf Dateien nach `prototypes/kohrener-hockey-shootout/assets/` kopieren.
Die Leinwände beim Laden und Exportieren beibehalten: nicht auf den sichtbaren Inhalt zuschneiden.
Die Grafiken wurden für die Vorgaben angepasst: schmalere, aufrechte Torwart-Grundstellung und Spieler genau von hinten mit verdeckten Händen. Der Spieler hat vollständige lange Ärmel mit seitlich sichtbaren Ellbogen auf Taillenhöhe; die Unterarme greifen nach vorn und verschwinden hinter dem Körper. Verdeckte Anschlussflächen sind ergänzt.

## Ausrichtung und Drehpunkte

Alle Koordinaten sind Pixelkoordinaten auf der vollständigen Leinwand; Ursprung oben links.
Die Fußlinie liegt bei beiden Figuren bei **y = 1216**.

| Punkt | x | y |
|---|---:|---:|
| Spieler: Figurenmitte | 520 | – |
| Spieler: Helmoberkante | – | 94 |
| Spieler: Schläger-Drehpunkt | 424 | 589 |
| Spieler: Puckkontakt auf der Schaufel | 1050 | 1190 |
| Torwart: Figurenmitte | 600 | – |
| Torwart: Helmoberkante | – | 236 |
| Torwart: Blocker-Schulter | 430 | 485 |
| Torwart: Fanghand-Schulter | 775 | 485 |

Die tatsächlichen Drehpunkte weichen von der schematischen Vorlage ab. Für diese Dateien die Werte oben bzw. aus `figuren.json` verwenden. Unter `markierungen/` liegen deckungsgleiche Kontrollkopien: Rot = Spieler-Drehpunkt, Grün beim Spieler = Puckkontakt, Blau = Blocker-Schulter, Grün beim Torwart = Fanghand-Schulter. Diese Kontrollkopien nicht als Spielgrafiken laden.

## Reihenfolge von hinten nach vorn

- Spieler: `spieler-schlaeger.png`, darüber `spieler-koerper.png`.
- Torwart: `torwart-koerper.png`, darüber `torwart-blocker.png`, darüber `torwart-fanghand.png`.

Beim Drehen eines Teils bleibt sein Drehpunkt an derselben Weltposition. Alle Teile einer Figur mit demselben Skalierungsfaktor darstellen. Beim Spieler reicht eine leichte Drehung des Schlägers nach rechts oben für das Ausholen; der Körper bleibt stehen.

## Vorschauen

`vorschau/spieler-gesamt.png` und `vorschau/torwart-gesamt.png` sind zusätzlich zusammengesetzte, transparente Gesamtfiguren. Für die getrennte Animation die fünf Dateien aus `assets/` verwenden.

## Prüfung

Geprüft wurden exakte Leinwandgrößen, RGBA-Transparenz, freie Außenflächen, gemeinsame Fußlinie und die zusammengesetzten Grundstellungen. Der Spieler-Drehpunkt ist vom Körper vollständig verdeckt; der Puckkontakt liegt auf der Schaufel. Die Torwart-Schoner liegen innerhalb der Breite der Vorlage. Eine Prüfung im eigentlichen Spielprojekt war ohne dessen Quellcode nicht Bestandteil dieser Grafikabgabe.
