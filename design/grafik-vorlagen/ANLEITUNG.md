# Grafik-Vorlagen: Kohrener Hockey-Shootout

Diese Vorlagen zeigen, wie Spieler, Torwart und Kulisse geliefert werden müssen, damit das Spiel
sie einsetzen **und animieren** kann. Die Maße stammen direkt aus dem Spiel; jeder Ordner hat ein
Skript `erzeuge_vorlagen.py`, das Vorlagen und Referenzen aus dem aktuellen Stand neu rechnet.

| Ordner | Inhalt | Anleitung |
|---|---|---|
| [`spieler/`](spieler/) | Schütze von hinten, 1500 × 1250: Vorlage für die Einzelteile, Schlag als Bildfolge (6 Phasen) mit Referenzen | [`ANLEITUNG-SPIELER.md`](spieler/ANLEITUNG-SPIELER.md) |
| [`torwart/`](torwart/) | Torwart von vorn, 1200 × 1250: Vorlage für die Einzelteile, 10 Posen mit Referenzen, Einzelteile als Referenz | [`ANLEITUNG-TORWART.md`](torwart/ANLEITUNG-TORWART.md) |
| [`kulisse/`](kulisse/) | Hintergrund, Bande, Eis für Rechner, Handy und Tablet (hoch und quer): Gesamtvorlage und je Ebene eine Vorlage und Referenz | [`ANLEITUNG-KULISSE.md`](kulisse/ANLEITUNG-KULISSE.md) |

Die Vorlage als unterste Ebene ins Grafikprogramm legen, darüber zeichnen bzw. das KI-Bild
einpassen, die Vorlage-Ebene vor dem Export ausblenden. Exportiert wird **nur der rot
umrandete Bereich** (bei der Kulisse: die ganze Fläche) in genau dieser Größe. Die Bilder in
`referenz/` sind dasselbe ohne Beschriftung, als Eingabebild für die Bild-KI.

## Für alle Figuren

- **PNG mit transparentem Hintergrund** – kein weißer Rand, kein Bodenschatten (den zeichnet das Spiel).
- **Gleiche Leinwand für alle Teile bzw. Posen** einer Figur, Füße immer auf der blauen Fußlinie,
  mittig auf der gestrichelten Linie. Sonst springt die Figur bei der Animation.
- **Ansicht:** Spieler genau von hinten, Torwart genau von vorn; Licht wie im Hintergrund
  (Abendsonne von links).
- **Farben/Branding:** Spieler im Kohrener-Trikot Nr. 10 (Weiß, Dunkelblau #1d3f8f, Hellblau, Grün),
  Torwart weiß-blau mit Nr. 01.

## Weg A – Einzelteile

Jedes Teil wird einmal gezeichnet, das Spiel bewegt es. Logo, Nummer und Gesicht bleiben dadurch in
jeder Bewegung identisch. So sind die heutigen Figuren gebaut.

**Spieler** (`spieler/vorlage-spieler-teile.png`) – er steht mit dem Rücken zu uns, deshalb:
- `spieler-koerper.png` – Spieler ohne Schläger (grau in der Vorlage). Die Arme gehen nach vorn:
  **keine Hände sichtbar**, nur Oberarme und Ellbogen seitlich. Diese Ebene liegt im Spiel **oben**.
- `spieler-schlaeger.png` – nur der Schläger in Grundstellung, gleiche Leinwand (orange). Liegt im
  Spiel **unter** dem Körper, sichtbar bleiben nur unterer Schaft und Schaufel rechts neben ihm.
  Trotzdem den **ganzen** Schläger zeichnen (gestrichelter Teil): beim Ausholen dreht das Spiel
  ihn, dann ragt mehr davon neben dem Körper heraus.
- Drehpunkt (rot) = obere Hand am Schläger, unsichtbar vor der Brust. Die Schaufel liegt auf dem
  grünen Kreuz – dort trifft der Puck.

**Torwart** (`torwart/vorlage-torwart-teile.png`)
- `torwart-koerper.png` – Rumpf, Kopf und Schoner, ohne Arme (grau)
- `torwart-blocker.png` – Arm mit Blocker und Schläger, aus Sicht des Schützen LINKS (blau)
- `torwart-fanghand.png` – Arm mit Fanghandschuh, aus Sicht des Schützen RECHTS (grün)
- Drehpunkte = Schultern (Kreuze). Die Schoner unten nicht breiter als in der Vorlage: das ist die
  Fläche, die der Torwart im Spiel abdeckt.

Weichen die Drehpunkte in eurer Grafik ab: einfach in einer Kopie einen farbigen Punkt setzen und
mitschicken.

## Weg B – ganze Posen (natürlicher)

Jede Pose ist ein komplettes Bild auf derselben Leinwand; Arme, Beine und Oberkörper bewegen sich mit.

- **Spieler: Schlag als Bildfolge (6)** – Grundstellung, Bereit, Ausholen, Treffer, Durchschwung,
  Ausklingen. Für die Nr. 10 fertig und eingebaut (`assets/figuren/spieler/kohrener-10-folge/`); ihre
  Bilder sind die Referenz für weitere Spieler. → [`spieler/ANLEITUNG-SPIELER.md`](spieler/ANLEITUNG-SPIELER.md)
- **Torwart (9, optional 10)** – Grundstellung, Schritt links/rechts, Fanghand oben/Mitte,
  Blocker oben/Mitte, Schoner links/rechts, optional gefangen. Referenzen aus der heutigen Figur;
  das Abspielen im Spiel wird eingebaut, sobald die Bilder da sind.
  → [`torwart/ANLEITUNG-TORWART.md`](torwart/ANLEITUNG-TORWART.md)

## Kulisse – drei Ebenen

Die Kulisse besteht aus drei übereinanderliegenden Bildern, damit jede Ebene einzeln bewegt oder
animiert werden kann. Von hinten nach vorn:

| Ebene | Rechner (heute) | Inhalt | Transparenz |
|---|---|---|---|
| 3 | `hintergrund.jpg` | Himmel, Molkerei, Skyline, Bäume | keine – volle Fläche |
| 2 | `bande.png` | die Bande mit den Werbeflächen | alles außer der Bande |
| 1 | `tor.png` | nur die Eisfläche | alles über der Eislinie |

- Das **Tor mit Netz zeichnet das Spiel**: in keine Ebene ein Tor malen. Durch das Netz sieht man
  Bande und Himmel, deshalb beide auch hinter dem Tor vollständig malen.
- **Ohne Torwart**, ohne Spieler, ohne Puck.
- Am Rechner sind die Bilder 1606 × 979; Handy und Tablet können je Ausrichtung eigene Bilder bekommen.
  Vorlagen, Referenzen je Ebene, Maße, Prompts und Einbau für alle Geräte:
  → [`kulisse/ANLEITUNG-KULISSE.md`](kulisse/ANLEITUNG-KULISSE.md)

## Abgabe

Die fertigen Dateien in `prototypes/kohrener-hockey-shootout/assets/` legen (Figuren unter
`assets/figuren/…`, siehe `assets/figuren/LIESMICH.md`) und Bescheid geben.
