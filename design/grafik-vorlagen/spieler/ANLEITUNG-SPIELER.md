# Spieler – Vorlagen, Referenzen und Prompts

Der Spieler kann auf zwei Arten geliefert werden (siehe [`../ANLEITUNG.md`](../ANLEITUNG.md)):
als **Einzelteile** (Körper + Schläger, Vorlage `vorlage-spieler-teile.png`) oder als **Bildfolge**
von 6 ganzen Posen. Die Bildfolge sieht natürlicher aus und ist der empfohlene Weg; sie beschreibt
der Rest dieser Anleitung.

## Schlag als Bildfolge

Der Schuss wird im Spiel als **Folge von 6 Einzelbildern** abgespielt: Schultern, Arme und Beine
bewegen sich mit, nicht nur der Schläger. Für die Kohrener Nr. 10 ist die Folge fertig und eingebaut
(`prototypes/kohrener-hockey-shootout/assets/figuren/spieler/kohrener-10-folge/`). Diese Anleitung
beschreibt, wie weitere Spieler auf dieselbe Weise entstehen, z. B. mit anderer Nummer, als Gastspieler
oder als überarbeitete Fassung der Nr. 10.

![Übersicht](uebersicht-schlag.png)

## Dateien in diesem Ordner

| Datei | Wofür |
|---|---|
| `vorlage-spieler-teile.png` | Vorlage für die Einzelteile (Körper grau, Schläger orange, Drehpunkt, Puckkontakt) |
| `uebersicht-schlag.png` | alle 6 Phasen auf einen Blick, mit Fußlinie, Körpermitte und Puckkontakt |
| `vorlage-schlag-N-….png` | beschriftete Vorlage je Phase: die fertige Pose der Nr. 10 blassgrau, dazu Leinwand, Fußlinie, Körpermitte, Helm-Oberkante und Puckkontakt. Als unterste Ebene ins Grafikprogramm legen, vor dem Export ausblenden |
| `referenz/schlag-N-….png` | **die fertigen Bilder der Nr. 10** (gleiche Dateien wie in `kohrener-10-folge/`), freigestellt, 1500 × 1250. Sie zeigen Pose, Lage auf der Leinwand und wie weit sich der Körper bewegt, und dienen als Eingabebild für die Bild-KI |
| `erzeuge_vorlagen.py` | erzeugt Übersicht, Vorlagen und Referenzbilder neu aus `kohrener-10-folge/` (`python -I design/grafik-vorlagen/spieler/erzeuge_vorlagen.py`). Nach dem Austausch eines Bildes dort einfach erneut ausführen |

## So sieht die fertige Folge der Nr. 10 aus

| Nr | Körper | Schläger |
|---|---|---|
| 1 Grundstellung | breiter Stand, Knie leicht gebeugt, Arme vor dem Körper | flach auf dem Eis rechts, Schaufel auf dem Puckkontakt |
| 2 Bereit | tief in den Knien, Oberkörper leicht nach rechts gedreht | Schaufel weiter rechts, knapp über dem Eis |
| 3 Ausholen | Schultern deutlich nach rechts gedreht, rechter Ellbogen außen | Schläger fast waagerecht nach rechts, Schaufel etwa auf Hüfthöhe |
| 4 Treffer | Schultern wieder gerade, Gewicht wandert nach links | flach auf dem Eis, Schaufel auf dem Puckkontakt |
| 5 Durchschwung | Gewicht auf dem linken Bein, Oberkörper nach links/vorn gedreht, rechtes Bein gestreckt | zeigt nach vorn zum Tor, wirkt kurz, Schaufel vor dem Körper |
| 6 Ausklingen | richtet sich auf, Stand wie in Bild 1 | zurück rechts neben dem Körper, Richtung Eis |

Ablauf im Spiel: 1 → 2 → 3, während der Puck heranrollt. Auf den Klick folgen 4 (Treffer, kurzer
Standbild-Moment), 5, 6 und wieder 1.

## Regeln für alle 6 Bilder

- **PNG, 1500 × 1250 px, transparenter Hintergrund**, kein Bodenschatten (den zeichnet das Spiel).
- **Gleiche Leinwand, gleiche Position:** Kufen auf der Fußlinie (y = 1216), Figur mittig auf x = 520.
  Die Füße dürfen sich drehen oder minimal verschieben, aber nicht springen. Sonst „hüpft“ der Spieler.
- **Puckkontakt:** In Phase **1 und 4** liegt die Schaufel genau auf dem grünen Kreuz (x = 1050, y = 1190).
- **Von hinten, gleiche Figur:** Trikot, Logo, Nummern, Helm und Farben in jedem Bild identisch.
  Hände bleiben vom Körper verdeckt oder sind höchstens am Rand zu sehen.
- **Handgelenkschuss, kein Schlagschuss:** Der Schläger geht nie über Schulterhöhe.
- Licht wie im Hintergrund: Abendsonne von links.

## Die 6 Dateien

| Nr | Datei |
|---|---|
| 1 | `spieler-schlag-1-grundstellung.png` |
| 2 | `spieler-schlag-2-bereit.png` |
| 3 | `spieler-schlag-3-ausholen.png` |
| 4 | `spieler-schlag-4-treffer.png` |
| 5 | `spieler-schlag-5-durchschwung.png` |
| 6 | `spieler-schlag-6-ausklingen.png` |

## Prompts für die Bild-KI

Jede Phase einzeln erzeugen. Als Eingabebilder mitgeben:
1. `referenz/schlag-N-….png` dieser Phase (Pose und Lage auf der Leinwand),
2. ein Bild des **neuen** Spielers für das Aussehen (Trikot, Logo, Nummer, Helm), z. B. ein Foto oder
   ein fertiges Bild 1 dieses Spielers,
3. bei Phase 2–6 zusätzlich das fertige Bild der vorherigen Phase (damit alle Bilder zusammenpassen).

Soll nur die Nummer oder das Trikot wechseln, reicht als Bild 2 die Beschreibung im Grundtext.
Die Angaben in **[eckigen Klammern]** für den neuen Spieler anpassen.

**Grundtext (vor jeden Phasen-Prompt setzen):**

> Eishockeyspieler genau von hinten gesehen, [Kohrener-Trikot mit Nummer 10 und Kohrener-Logo,
> weiß-dunkelblau-hellblau-grüne Kleidung, weißer Helm mit 10], wie im zweiten Bild. Gleiche Pose,
> gleiche Größe und gleiche Position auf der Leinwand wie im ersten Bild. Kufen auf derselben Linie
> wie im ersten Bild. Dunkelblau-schwarzer Carbon-Schläger mit weiß getapter Schaufel, Schaufel rechts
> vom Spieler. Hände vom Körper verdeckt. Fotorealistisch, Abendlicht von links. Echter transparenter
> Hintergrund, kein Boden, kein Schatten, kein Puck. Bildgröße 1500 × 1250 px.

**Phase 1 – Grundstellung**
> Ruhige Schussbereitschaft: breiter Stand, Knie leicht gebeugt, Gewicht gleichmäßig auf beiden Beinen,
> Oberkörper gerade. Schläger schräg nach rechts unten, Schaufel flach auf dem Eis an derselben Stelle
> wie im ersten Bild.

**Phase 2 – Bereit**
> Der Puck kommt: tief in die Knie, Oberkörper dreht sich leicht nach rechts. Die Schaufel geht weiter
> nach rechts und hebt sich knapp vom Eis.

**Phase 3 – Ausholen**
> Ausholbewegung für einen Handgelenkschuss: Gewicht auf dem rechten Bein, Schultern deutlich nach
> rechts gedreht, rechter Ellbogen geht nach außen und ist seitlich zu sehen. Der Schläger zeigt fast
> waagerecht nach rechts, die Schaufel etwa auf Hüfthöhe. Nicht über die Schulter ausholen.

**Phase 4 – Treffer**
> Moment des Schusses: Schultern wieder gerade zum Tor, Gewicht verlagert sich nach links, Körper
> gespannt. Schaufel flach auf dem Eis an genau derselben Stelle wie in der Grundstellung.

**Phase 5 – Durchschwung**
> Nach dem Schuss: Gewicht auf dem linken Bein, rechtes Bein gestreckt, Oberkörper dreht nach links
> und nach vorn. Der Schläger zeigt nach vorn in Schussrichtung, also vom Betrachter weg in die
> Bildtiefe, und wirkt dadurch kurz. Die Schaufel ist vor dem Körper und wird teilweise verdeckt.

**Phase 6 – Ausklingen**
> Der Spieler richtet sich nach dem Schuss wieder auf, Stand wie in der Grundstellung. Der Schläger
> kommt rechts neben dem Körper zurück Richtung Eis.

## Prüfen vor der Abgabe

- Alle 6 Bilder exakt 1500 × 1250, RGBA, Hintergrund wirklich transparent (keine weißen Ränder).
- Bilder übereinandergelegt und durchgeblättert: Füße bleiben auf der Fußlinie, Figur springt nicht.
- Phase 1 und 4: Schaufel auf dem Kreuz.
- Logo und Nummer in allen Bildern gleich, keine Hände oder Puck im Bild.

## Einbauen

1. Den Ordner `prototypes/kohrener-hockey-shootout/assets/figuren/spieler/kohrener-10-folge/` kopieren
   und umbenennen, z. B. `gast-7-folge/` (nur Buchstaben, Ziffern, `-` und `_`).
2. Die 6 PNGs mit genau den Dateinamen oben ersetzen.
3. In `figur.js` den `name` anpassen. `helmY` nur ändern, wenn die Helm-Oberkante in Bild 1 woanders
   liegt (sie bestimmt die Größe im Spiel). Steht die Figur woanders als x = 520 oder die Schaufel nicht
   auf dem Kreuz, `mitteX` bzw. `puck` anpassen.
4. Ansehen mit `index.html?spieler=gast-7-folge`, oder in `config.js` unter `CONTENT.figures` als
   Standard eintragen.
5. Die neuen Dateien in `assets/provenance.yaml` eintragen.

Mehr zu den Feldern: `prototypes/kohrener-hockey-shootout/assets/figuren/LIESMICH.md`.
