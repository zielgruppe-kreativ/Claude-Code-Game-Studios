# Kohrener-Spieler Nr. 10 – Schussfolge mit sechs Phasen

Die sechs vollständigen Figuren-PNGs liegen unter `kohrener-10-folge/`. Jedes Bild enthält den Spieler samt Schläger. Körper, Knie, Schultern und Arme bewegen sich entsprechend der jeweiligen Schussphase.

| Nr. | Datei | Phase |
|---|---|---|
| 1 | `spieler-schlag-1-grundstellung.png` | Ruhige Grundstellung, Schaufel am Kontaktpunkt |
| 2 | `spieler-schlag-2-bereit.png` | Tiefere Kniebeuge, beginnende Rechtsdrehung, Schaufel angehoben |
| 3 | `spieler-schlag-3-ausholen.png` | Ausholen rechts, rechter Ellbogen außen, Schaufel höher |
| 4 | `spieler-schlag-4-treffer.png` | Gewichtsverlagerung nach links, Schaufel wieder am Kontaktpunkt |
| 5 | `spieler-schlag-5-durchschwung.png` | Drehung nach links/vorn, perspektivisch verkürzter Schläger |
| 6 | `spieler-schlag-6-ausklingen.png` | Aufrichten und Rückkehr des Schlägers Richtung Grundstellung |

## Format und Ausrichtung

- Alle sechs Bilder: **1500 × 1250 px, RGBA-PNG mit echtem transparentem Hintergrund**.
- Kein Puck, kein Boden, kein Bodenschatten und keine Beschriftung in den Spielgrafiken.
- Gemeinsame Fußlinie: **y = 1216**. Die mittleren Standpunkte liegen auf **x ≈ 520**. Kleine Drehungen und Verschiebungen der einzelnen Füße gehören zur Gewichtsverlagerung.
- Puckkontakt in Phase 1 und 4: **x = 1050, y = 1190**; der Punkt liegt jeweils auf der weißen Schaufel.
- Hände und der obere Schaft liegen vor dem Spieler und werden überwiegend vom Körper verdeckt.
- Die sechs Bilder immer auf derselben Leinwand laden: nicht einzeln eng zuschneiden, nicht automatisch auf unterschiedliche sichtbare Umrisse skalieren.

## Einsatz im Projekt

Den Ordner `kohrener-10-folge` nach
`prototypes/kohrener-hockey-shootout/assets/figuren/spieler/` kopieren.

Die Variante bekommt gemäß der gelieferten Anleitung ihre eigene Bildliste `schlag` in der bestehenden `figur.js`. Die sechs Dateien in der Reihenfolge 1–6 eintragen. Die bisherige Variante mit Körper und getrenntem Schläger kann daneben bestehen bleiben. Für die vollständigen Phasen-PNGs keinen zusätzlichen Schläger darüberlegen.

Ablauf laut Anleitung: **1 → 2 → 3** während der Puck kommt; auf den Klick **4 → 5 → 6 → 1**. Das Paket enthält Bildmaterial und eine neutrale Dateiliste in `schlagfolge.json`; es nimmt keine Änderungen am Spielcode vor.

## Vorschauen

- `vorschau/uebersicht-schlag.jpg`: alle sechs Bilder nebeneinander.
- `vorschau/schlagfolge-animiert.gif`: beschriftete Schleife auf hellem Hintergrund, um die Phasen zu beurteilen. Der helle Hintergrund gehört nur zur Vorschau.
- Die Vorschauzeiten sind Darstellungswerte zum Prüfen der Grafiken. Die endgültige Schussgeschwindigkeit und die Wartephase bis zum Klick werden im Spiel gesteuert.

## Prüfung

Leinwandgrößen und Alphakanäle wurden kontrolliert. Die Bilder wurden deckungsgleich verglichen und als Schleife zusammengestellt. Die Standlinie wurde abgeglichen; der Kontaktpunkt in Phase 1 und 4 liegt auf einer vollständig deckenden Stelle der weißen Schaufel. Auf allen sechs Bildern sind Nr. 10, weißer Helm und das Kohrener-Trikot erkennbar.

Die Prüfung im laufenden Spiel und der Anschluss an dessen Klick-/Pucklogik benötigen den Projektcode und sind nicht Teil dieses Grafikpakets.
