<!-- PROTOTYPE - NOT FOR PRODUCTION -->
# Figuren: Varianten für Spieler und Torwart

Jede Variante ist ein eigener Ordner:

```
assets/figuren/
├── spieler/
│   ├── kohrener-10/        figur.js, koerper.png, schlaeger.png          (Teile: Schläger wird gedreht)
│   └── kohrener-10-folge/  figur.js, spieler-schlag-1…6.png              (Bildfolge: 6 ganze Posen)
└── torwart/
    └── kohrener-01/        figur.js, koerper.png, blocker.png, fanghand.png
```

## Variante auswählen

- **Standard:** in `config.js` unter `CONTENT.figures`, z. B. `{ player: 'kohrener-10', goalie: 'kohrener-01' }`.
- **Per URL:** `index.html?spieler=kohrener-10&torwart=kohrener-01`. Die URL hat Vorrang vor `config.js`.
- **`gezeichnet`:** nimmt die im Code gezeichnete Figur, z. B. `?torwart=gezeichnet`.
- Fehlt ein Ordner oder lädt er nicht, nimmt das Spiel die gezeichnete Figur (Warnung in der Browser-Konsole).
- Alle Figuren nebeneinander ansehen: `index.html?scene=figures&spieler=…&torwart=…`

Ordnernamen bestehen nur aus Buchstaben, Ziffern, `-` und `_`.

## Neue Variante anlegen

1. Einen vorhandenen Ordner kopieren und umbenennen, z. B. `spieler/kohrener-10` → `spieler/gast-7`.
2. Die PNGs ersetzen. Alle Teile einer Figur haben **dieselbe Leinwandgröße** und liegen deckungsgleich übereinander; die Leinwand nicht auf den Inhalt zuschneiden.
3. In `figur.js` die Werte anpassen (Pixel auf der vollen Leinwand, Ursprung oben links).
4. Aufrufen mit `?spieler=gast-7`, oder in `config.js` als Standard eintragen.
5. Die neuen Dateien in `assets/provenance.yaml` eintragen.

## Felder in `figur.js`

| Feld | Bedeutung |
|---|---|
| `name` | Anzeigename (Figurenansicht) |
| `leinwand` | `{ w, h }`: Größe aller PNGs dieser Figur |
| `mitteX` | Körpermitte; sie steht auf der Spieler- bzw. Torwartposition |
| `helmY` | Oberkante Helm. Helm bis Fußlinie = Figurenhöhe im Spiel |
| `fussY` | Fußlinie; sie steht auf dem Eis |
| `puck` | nur Spieler: Puckkontakt auf der Schaufel in Grundstellung. Daraus berechnet das Spiel, wo der Pass ankommt |
| `teile` | Liste der Bilder **von hinten nach vorn** (Teile-Variante) |
| `schlag` | nur Spieler, statt `teile`: genau 6 ganze Posen in der Reihenfolge Grundstellung, Bereit, Ausholen, Treffer, Durchschwung, Ausklingen (Bildfolge-Variante) |

Jedes Teil: `{ rolle, datei, drehpunkt?, hand? }`. Die `rolle` bestimmt die Animation:

| Rolle | Animation |
|---|---|
| `koerper` | keine (beim Torwart lehnt sich die ganze Figur beim Seitwärtsgleiten) |
| `schlaeger` | dreht beim Schuss um `drehpunkt` (Ausholen, Schlag, Nachschwung) |
| `blocker` | dreht um `drehpunkt` (Schulter), sodass `hand` auf einen Schuss links zeigt |
| `fanghand` | wie `blocker`, für Schüsse rechts; ein gefangener Puck liegt bei `hand` |

Links und rechts gelten beim Torwart aus Sicht des Schützen. Andere Rollennamen werden einfach unbewegt gezeichnet, z. B. für ein zusätzliches Teil wie eine Trinkflasche auf dem Tor.

Wie weit sich Schläger und Arme bewegen, regeln `stickSwing` und `goalieArmMax` in `config.js`.

## Bildfolge statt Teile (Spieler)

Eine Variante mit `schlag: [...]` zeigt je nach Lage ein ganzes Bild: Bild 1 bis 3, während der Puck
heranrollt (Grenzen: `frameReady1`, `frameReady2`), beim Schuss 4 (Treffer, Dauer `frameHitShare`),
dann 5 und 6 und wieder 1. Die Zeiten kommen aus denselben Reglern wie bei der Teile-Variante
(`strikeTime`, `followTime`, `recoverTime`). Vorlagen und Prompts für neue Bildfolgen:
`design/grafik-vorlagen/spieler/ANLEITUNG-SPIELER.md`.
