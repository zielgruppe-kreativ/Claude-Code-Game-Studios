# Torwart in Posen – Vorlagen, Referenzen und Prompts

Im Spiel besteht der Torwart heute aus drei Teilen (`assets/figuren/torwart/kohrener-01/`): Körper,
Blocker und Fanghand. Beim Seitwärtsgleiten neigt sich die ganze Figur, bei einem Schuss dreht sich
Blocker oder Fanghand an der Schulter zum Puck. Beine und Schoner bewegen sich nicht.

Natürlicher wird der Torwart mit **ganzen Posen** (Weg B in [`../ANLEITUNG.md`](../ANLEITUNG.md)):
9 Bilder, optional ein 10. Diese Vorlagen zeigen, wie sie aussehen und wo sie liegen müssen.

![Übersicht](uebersicht-torwart.png)

## Dateien in diesem Ordner

| Datei | Wofür |
|---|---|
| `vorlage-torwart-teile.png` | Vorlage für die Einzelteile (Weg A): Körper grau, Blocker blau, Fanghand grün, Schultern als Drehpunkte |
| `uebersicht-torwart.png` | alle 10 Posen auf einen Blick, mit Fußlinie |
| `vorlage-torwart-N-….png` | beschriftete Vorlage je Pose: Leinwand, Fußlinie, Körpermitte, Helm-Oberkante, Schultern und wohin der Puck kommt. Als unterste Ebene ins Grafikprogramm legen, vor dem Export ausblenden |
| `referenz/torwart-N-….png` | dieselbe Pose **ohne Beschriftung**, freigestellt, 1200 × 1250, als Eingabebild für die Bild-KI |
| `referenz/teile/torwart-koerper.png`, `-blocker.png`, `-fanghand.png` | die drei Einzelteile der aktuellen Figur, unverändert, je 1200 × 1250 und deckungsgleich. Zeigen Ausrüstung, Blocker und Handschuh vollständig, auch was in den Posen verdeckt ist. Gut als zusätzliches Eingabebild für das Aussehen |
| `erzeuge_vorlagen.py` | erzeugt alles neu aus der aktuellen Figur (`python -I design/grafik-vorlagen/torwart/erzeuge_vorlagen.py`) |

Die Referenzbilder zeigen die **aktuelle** Figur so, wie das Spiel sie heute bewegt: Arm gedreht,
Körper leicht geneigt, Beine unbewegt. Sie geben Größe, Lage auf der Leinwand und Richtung der
Parade vor. Wie sich Beine, Schoner und Oberkörper zusätzlich bewegen sollen, beschreibt der Text
jeder Pose. Genau das soll die neue Grafik besser machen.

## Regeln für alle Bilder

- **PNG, 1200 × 1250 px, transparenter Hintergrund**, kein Bodenschatten (den zeichnet das Spiel).
- **Gleiche Leinwand, gleiche Position:** Schoner bzw. Kufen auf der Fußlinie (y = 1216), Figur mittig
  auf x = 600, Helm-Oberkante in Grundstellung bei y = 236. Beim Gleiten und in der Butterfly darf sich
  der Körper seitlich verschieben, die Fußlinie bleibt.
- **Alles auf der Leinwand:** auch Schläger und ausgestreckte Arme. Über dem Kopf ist Platz für die
  hohen Paraden.
- **Von vorn, gleiche Figur:** Maske, Trikot Nr. 01, Logo und Farben (weiß-blau) in jedem Bild
  identisch. Blocker mit Schläger aus Sicht des Schützen **links**, Fanghand **rechts**.
- **Breite der Schoner:** in Grundstellung nicht breiter als in der Referenz. Das ist die Fläche, die
  der Torwart im Spiel abdeckt.
- Licht wie im Hintergrund: Abendsonne von links. Kein Puck im Bild, außer in Pose 10.

## Die Posen

„Links/rechts“ immer aus Sicht des Schützen.

| Nr | Datei | Körper und Beine | Arme |
|---|---|---|---|
| 1 | `torwart-grundstellung.png` | breit und tief, Knie gebeugt, Schoner zusammen auf dem Eis | Blocker links, Fanghand rechts, beide vor dem Körper |
| 2 | `torwart-schritt-links.png` | gleitet nach links: Gewicht links, rechtes Bein schiebt ab, Körper neigt sich in die Laufrichtung | wie Grundstellung |
| 3 | `torwart-schritt-rechts.png` | gleitet nach rechts: Gewicht rechts, linkes Bein schiebt ab | wie Grundstellung |
| 4 | `torwart-fanghand-oben.png` | geht leicht mit nach rechts, Füße auf dem Eis | Fanghand rechts oben ausgestreckt, Handschuh offen |
| 5 | `torwart-fanghand-mitte.png` | geht leicht mit nach rechts | Fanghand seitlich rechts auf Hüfthöhe |
| 6 | `torwart-blocker-oben.png` | geht leicht mit nach links | Blocker links oben, Schläger zeigt nach unten |
| 7 | `torwart-blocker-mitte.png` | geht leicht mit nach links | Blocker seitlich links auf Hüfthöhe |
| 8 | `torwart-schoner-links.png` | Butterfly: Knie auf dem Eis, linker Schoner flach nach links ausgestreckt | Schlägerblatt deckt den Boden |
| 9 | `torwart-schoner-rechts.png` | Butterfly: Knie auf dem Eis, rechter Schoner flach nach rechts ausgestreckt | Fanghand tief rechts |
| 10 | `torwart-gefangen.png` *(optional)* | aufrecht wie in Grundstellung | Fanghand vor der rechten Brust, Puck im Handschuh sichtbar |

## Prompts für die Bild-KI

Jede Pose einzeln erzeugen. Als Eingabebilder mitgeben:
1. `referenz/torwart-N-….png` dieser Pose (Lage, Größe, Richtung der Parade),
2. für das Aussehen (Maske, Trikot, Logo, Nummer) `referenz/torwart-1-grundstellung.png`,
   sobald es sie gibt die neue, fertige Grundstellung,
3. bei Pose 2–10 also die fertige Grundstellung, damit alle Bilder zusammenpassen,
4. bei Bedarf das passende Einzelteil aus `referenz/teile/`, z. B. `torwart-fanghand.png` für die
   Fanghand-Posen, `torwart-blocker.png` für die Blocker-Posen (zeigt Blocker und Schläger ganz).

Die Angaben in **[eckigen Klammern]** für einen anderen Torwart anpassen.

**Grundtext (vor jeden Posen-Prompt setzen):**

> Eishockey-Torwart genau von vorn gesehen, [weiß-blaue Ausrüstung mit Nummer 01 und Z-Logo auf der
> Brust, weiße Maske mit Gitter], wie im zweiten Bild. Gleiche Person, gleiche Ausrüstung, gleiche Größe
> und gleiche Position auf der Leinwand wie im ersten Bild. Schoner bzw. Kufen auf derselben Linie wie
> im ersten Bild. Blocker mit Schläger im Bild links, Fanghandschuh im Bild rechts. Fotorealistisch,
> Abendlicht von links. Echter transparenter Hintergrund, kein Boden, kein Schatten, kein Tor.
> Alles vollständig im Bild. Bildgröße 1200 × 1250 px.

**Pose 1 – Grundstellung**
> Bereit für den Schuss: breiter, tiefer Stand, Knie gebeugt, Schoner zusammen auf dem Eis, Oberkörper
> leicht nach vorn. Blocker links und Fanghand rechts vor dem Körper, Handschuh offen zum Betrachter.
> Schlägerblatt flach auf dem Eis vor den Schonern. Kein Puck.

**Pose 2 – Schritt nach links**
> Der Torwart gleitet im Bild nach links: Gewicht auf dem linken Bein, das rechte Bein schiebt seitlich
> ab, der Körper neigt sich leicht in die Laufrichtung. Arme wie in der Grundstellung. Kein Puck.

**Pose 3 – Schritt nach rechts**
> Der Torwart gleitet im Bild nach rechts: Gewicht auf dem rechten Bein, das linke Bein schiebt seitlich
> ab, der Körper neigt sich leicht in die Laufrichtung. Arme wie in der Grundstellung. Kein Puck.

**Pose 4 – Fanghand oben**
> Parade gegen einen hohen Schuss im Bild rechts: Die Fanghand streckt sich nach rechts oben über
> Kopfhöhe, Handschuh weit offen zum Betrachter. Der Körper geht leicht mit nach rechts, die Schoner
> bleiben auf dem Eis. Blocker bleibt vor dem Körper. Kein Puck.

**Pose 5 – Fanghand Mitte**
> Parade gegen einen Schuss im Bild rechts auf Hüfthöhe: Fanghand seitlich nach rechts ausgestreckt,
> Handschuh offen. Körper geht leicht mit nach rechts. Kein Puck.

**Pose 6 – Blocker oben**
> Parade gegen einen hohen Schuss im Bild links: Der Blocker-Arm streckt sich nach links oben bis etwa
> Schulterhöhe, Blockerfläche zum Betrachter. Der Schläger bleibt in der Blockerhand, zeigt nach unten
> und ist vollständig im Bild. Körper geht leicht mit nach links. Kein Puck.

**Pose 7 – Blocker Mitte**
> Parade gegen einen Schuss im Bild links auf Hüfthöhe: Blocker seitlich nach links ausgestreckt,
> Schläger zeigt nach unten. Körper geht leicht mit nach links. Kein Puck.

**Pose 8 – Schoner links**
> Butterfly gegen einen flachen Schuss im Bild links: beide Knie auf dem Eis, der linke Schoner liegt
> flach nach links ausgestreckt, das Schlägerblatt deckt den Boden davor. Oberkörper aufrecht, Arme
> seitlich. Kein Puck.

**Pose 9 – Schoner rechts**
> Butterfly gegen einen flachen Schuss im Bild rechts: beide Knie auf dem Eis, der rechte Schoner liegt
> flach nach rechts ausgestreckt, Fanghand tief rechts. Oberkörper aufrecht. Kein Puck.

**Pose 10 – Gefangen (optional)**
> Nach dem Fang: Torwart aufrecht in Grundstellung, die Fanghand vor der rechten Brust, ein schwarzer
> Puck ist im offenen Handschuh zu sehen.

## Prüfen vor der Abgabe

- Alle Bilder exakt 1200 × 1250, RGBA, Hintergrund wirklich transparent (keine weißen Ränder).
- Bilder übereinandergelegt und durchgeblättert: Schoner bleiben auf der Fußlinie, Figur springt nicht.
- Schläger, Blocker und Fanghand in jeder Pose vollständig im Bild.
- Maske, Nummer und Logo in allen Bildern gleich, kein Puck außer in Pose 10.

## Abgabe

Die Dateien in einen neuen Varianten-Ordner legen, z. B.
`prototypes/kohrener-hockey-shootout/assets/figuren/torwart/kohrener-01-posen/`, und Bescheid geben.
Das Abspielen der Posen ist im Spiel **noch nicht eingebaut**: Die Variante bekommt dann in `figur.js`
eine Liste der Posen, und die bisherige Teile-Variante funktioniert weiter.
