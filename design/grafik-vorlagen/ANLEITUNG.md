# Grafik-Vorlagen: Kohrener Hockey-Shootout

Diese Vorlagen zeigen, wie Spieler, Torwart und Hintergrund geliefert werden müssen, damit das Spiel
sie einsetzen **und animieren** kann. Die Maße stammen direkt aus dem Spiel.

| Datei | Wofür |
|---|---|
| `vorlage-spieler.png` | Schütze von hinten, Leinwand 1500 × 1250 px |
| `vorlage-torwart.png` | Torwart von vorn, Leinwand 1200 × 1250 px |
| `vorlage-hintergrund.jpg` | Winterkulisse in drei Ebenen (Hintergrund, Bande, Tor + Eis), je 1606 × 979 px |

Die Vorlage als unterste Ebene ins Grafikprogramm legen, darüber zeichnen bzw. das KI-Bild
einpassen, die Vorlage-Ebene vor dem Export ausblenden. Exportiert wird **nur der rot
umrandete Bereich** in genau dieser Größe.

## Für alle Figuren

- **PNG mit transparentem Hintergrund** – kein weißer Rand, kein Bodenschatten (den zeichnet das Spiel).
- **Gleiche Leinwand für alle Teile bzw. Posen** einer Figur, Füße immer auf der blauen Fußlinie,
  mittig auf der gestrichelten Linie. Sonst springt die Figur bei der Animation.
- **Ansicht:** Spieler genau von hinten, Torwart genau von vorn; Licht wie im Hintergrund
  (Abendsonne von links).
- **Farben/Branding:** Spieler im Kohrener-Trikot Nr. 10 (Weiß, Dunkelblau #1d3f8f, Hellblau, Grün),
  Torwart weiß-blau mit Nr. 01.

## Weg A – Einzelteile (empfohlen, besonders bei KI-Bildern)

Jedes Teil wird einmal gezeichnet, das Spiel bewegt es. Logo, Nummer und Gesicht bleiben dadurch in
jeder Bewegung identisch.

**Spieler** – er steht mit dem Rücken zu uns, deshalb:
- `spieler-koerper.png` – Spieler ohne Schläger (grau in der Vorlage). Die Arme gehen nach vorn:
  **keine Hände sichtbar**, nur Oberarme und Ellbogen seitlich. Diese Ebene liegt im Spiel **oben**.
- `spieler-schlaeger.png` – nur der Schläger in Grundstellung, gleiche Leinwand (orange). Liegt im
  Spiel **unter** dem Körper, sichtbar bleiben nur unterer Schaft und Schaufel rechts neben ihm.
  Trotzdem den **ganzen** Schläger zeichnen (gestrichelter Teil): beim Ausholen dreht das Spiel
  ihn, dann ragt mehr davon neben dem Körper heraus.
- Drehpunkt (rot) = obere Hand am Schläger, unsichtbar vor der Brust. Die Schaufel liegt auf dem
  grünen Kreuz – dort trifft der Puck.
- Der Schuss ist ein kurzer Handgelenkschuss: der Schläger holt nur leicht nach rechts aus (hell
  in der Vorlage). Ein Schlagschuss über die Schulter würde mitgehende Arme brauchen – dafür
  optional ein drittes Teil `spieler-arm-rechts.png` (rechter Arm, dreht sich mit dem Schläger,
  liegt zwischen Schläger und Körper).

**Torwart**
- `torwart-koerper.png` – Rumpf, Kopf und Schoner, ohne Arme (grau)
- `torwart-blocker.png` – Arm mit Blocker und Schläger, aus Sicht des Schützen LINKS (blau)
- `torwart-fanghand.png` – Arm mit Fanghandschuh, aus Sicht des Schützen RECHTS (grün)
- Drehpunkte = Schultern (Kreuze). Die Schoner unten nicht breiter als in der Vorlage: das ist die
  Fläche, die der Torwart im Spiel abdeckt.

Weichen die Drehpunkte in eurer Grafik ab: einfach in einer Kopie einen farbigen Punkt setzen und
mitschicken.

## Weg B – Einzelbilder (Posen)

Jede Pose ist ein komplettes Bild auf derselben Leinwand. Gut, wenn ein Illustrator von Hand zeichnet.

**Spieler (6): Schlag als Bildfolge** – Vorlagen je Phase, Referenzbilder und fertige Prompts für
die Bild-KI stehen in [`schlag/ANLEITUNG-SCHLAG.md`](schlag/ANLEITUNG-SCHLAG.md): Grundstellung, Bereit,
Ausholen, Treffer, Durchschwung, Ausklingen. In Grundstellung und Treffer liegt die Schaufel auf dem
grünen Kreuz. Auch hier von hinten: Hände und der größte Teil des Schafts sind vom Körper verdeckt.
Für die Nr. 10 ist die Bildfolge fertig und eingebaut (`assets/figuren/spieler/kohrener-10-folge/`),
ihre Bilder liegen als Referenz für weitere Spieler in `schlag/referenz/`.

**Torwart (9, optional 10):** Vorlagen je Pose, Referenzbilder und fertige Prompts für die Bild-KI
stehen in [`torwart/ANLEITUNG-TORWART.md`](torwart/ANLEITUNG-TORWART.md): `torwart-grundstellung`, `-schritt-links`, `-schritt-rechts`,
`-fanghand-oben`, `-fanghand-mitte`, `-blocker-oben`, `-blocker-mitte`, `-schoner-links`,
`-schoner-rechts` (optional `-gefangen`). „Links/rechts“ immer aus Sicht des Schützen. Über dem
Kopf ist auf der Leinwand Platz für die hohen Paraden.

## Hintergrund – drei Ebenen

> Eigene Kulissen für **Handy und Tablet** (hoch und quer): Vorlagen, Maße und Prompts in
> [`kulisse/ANLEITUNG-KULISSE.md`](kulisse/ANLEITUNG-KULISSE.md). Dieser Abschnitt beschreibt die
> Standard-Kulisse für den Rechner.

Die Kulisse besteht aus drei übereinanderliegenden Bildern, damit jede Ebene einzeln bewegt oder
animiert werden kann (z. B. Wolken, Laufschrift auf der Bande, bebendes Tor). Alle drei haben
**dieselbe Größe** (1606 × 979 px oder größer im gleichen Seitenverhältnis) und liegen
deckungsgleich übereinander. Von hinten nach vorn:

| Ebene | Datei | Inhalt | Transparenz |
|---|---|---|---|
| 3 | `hintergrund.jpg` | Himmel, Molkerei, Berliner Skyline, Bäume | keine – volle Fläche |
| 2 | `bande.png` | die Bande mit den Werbeflächen (jetzt y 309–503) | alles außer der Bande |
| 1 | `tor.png` | Eisfläche (ab y 503) und Torgestell mit Seitennetzen | Himmel/Bande-Bereich und **das Tormaul** |

- **Ebenen 2 und 3 auch hinter dem Tor vollständig malen.** Durch das Netz sieht man Bande und
  Himmel, und bei Animationen einer Ebene wird sichtbar, was hinter den Pfosten liegt.
- **Ebene 1: Tormaul transparent lassen.** Durch das Tor sieht man Bande und Himmel; das Netz
  zeichnet das Spiel selbst (es wackelt bei einem Tor).
- **Ohne Torwart.**
- Die Torinnenkante (gelb) liegt bei links 560, rechts 1042, oben 178, unten 528 px. Liegt das Tor
  anders, die Werte in `prototypes/kohrener-hockey-shootout/config.js` unter
  `CONTENT.background.goal` eintragen, die Linie Bande/Eis unter `iceTop`.
- Das untere Drittel (Eis) frei lassen: dort stehen Schütze und Puck.
- Statt drei Ebenen geht auch ein einziges Komplettbild: dann in `config.js` bei `images` nur
  `background` eintragen und `boards`/`goal` leer lassen (ohne Ebenen-Animation).

## Abgabe

Die fertigen Dateien in `prototypes/kohrener-hockey-shootout/assets/` legen und Bescheid geben –
dann wird das Laden und Animieren dafür eingebaut (je nach Weg A oder B).
