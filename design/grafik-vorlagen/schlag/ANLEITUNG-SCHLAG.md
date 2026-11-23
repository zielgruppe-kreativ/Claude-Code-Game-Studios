# Schlag des Spielers als Bildfolge – Vorlagen und Prompts

Im Spiel dreht sich derzeit nur der Schläger, der Körper neigt sich leicht mit. Natürlicher wird
der Schlag, wenn sich auch Schultern, Arme und Beine bewegen. Dafür braucht das Spiel **6 Einzelbilder**
derselben Figur. Diese Vorlagen zeigen, wie sie aussehen und wo sie liegen müssen.

![Übersicht](uebersicht-schlag.png)

## Dateien in diesem Ordner

| Datei | Wofür |
|---|---|
| `uebersicht-schlag.png` | alle 6 Phasen auf einen Blick |
| `vorlage-schlag-N-….png` | beschriftete Vorlage je Phase: Leinwand, Fußlinie, Körpermitte, Drehpunkt, Puckkontakt. Als unterste Ebene ins Grafikprogramm legen, vor dem Export ausblenden |
| `referenz/schlag-N-….png` | dieselbe Phase **ohne Beschriftung**, freigestellt, 1500 × 1250 – als Eingabebild für die Bild-KI |
| `erzeuge_vorlagen.py` | erzeugt alles neu aus der aktuellen Figur (`python -I design/grafik-vorlagen/schlag/erzeuge_vorlagen.py`) |

Die Referenzbilder zeigen die **aktuelle** Figur mit gedrehtem Schläger, der Körper bleibt darin
unbewegt. Genau das soll die neue Grafik besser machen: Der Text jeder Phase beschreibt, wie sich der Körper bewegt.

## Regeln für alle 6 Bilder

- **PNG, 1500 × 1250 px, transparenter Hintergrund**, kein Bodenschatten (den zeichnet das Spiel).
- **Gleiche Leinwand, gleiche Position:** Kufen auf der Fußlinie (y = 1216), Figur mittig auf x = 520.
  Die Füße dürfen sich drehen oder minimal verschieben, aber nicht springen. Sonst „hüpft“ der Spieler.
- **Puckkontakt:** In Phase **1 und 4** liegt die Schaufel genau auf dem grünen Kreuz (x = 1050, y = 1190).
- **Von hinten, gleiche Figur:** Kohrener-Trikot Nr. 10, Logo, Nummern, Helm und Farben in jedem Bild
  identisch. Hände bleiben vom Körper verdeckt oder sind höchstens am Rand zu sehen.
- **Handgelenkschuss, kein Schlagschuss:** Der Schläger geht nie über Schulterhöhe.
- Licht wie im Hintergrund: Abendsonne von links.

## Die 6 Phasen

| Nr | Datei | Körper | Schläger |
|---|---|---|---|
| 1 | `spieler-schlag-1-grundstellung.png` | ruhig, Knie leicht gebeugt, Gewicht auf beiden Beinen | flach auf dem Eis, **auf dem Kreuz** |
| 2 | `spieler-schlag-2-bereit.png` | tiefer in die Knie, Oberkörper dreht leicht nach rechts | Schaufel eine Handbreit über dem Eis, rechts |
| 3 | `spieler-schlag-3-ausholen.png` | Gewicht rechts, Schultern deutlich nach rechts gedreht, rechter Ellbogen nach außen | Schaufel rechts hoch, etwa Kniehöhe |
| 4 | `spieler-schlag-4-treffer.png` | Schultern gerade, Gewicht wandert nach links | auf dem Eis, **auf dem Kreuz**, Schaft leicht gebogen |
| 5 | `spieler-schlag-5-durchschwung.png` | Gewicht auf dem linken Bein, Oberkörper dreht nach links/vorn | zeigt nach vorn zum Tor: wirkt kürzer, Schaufel vor dem Körper etwa auf Kniehöhe |
| 6 | `spieler-schlag-6-ausklingen.png` | richtet sich auf, zwischen 5 und 1 | kommt zurück Richtung Eis, rechts neben dem Körper |

Ablauf im Spiel: 1 → 2 → 3, während der Puck heranrollt. Auf den Klick folgen 4 (Treffer, kurzer
Standbild-Moment), 5, 6 und wieder 1.

## Prompts für die Bild-KI

Jede Phase einzeln erzeugen. Als Eingabebilder mitgeben:
1. `referenz/schlag-N-….png` dieser Phase (Pose und Lage auf der Leinwand),
2. die aktuelle Figur `prototypes/kohrener-hockey-shootout/assets/figuren/spieler/kohrener-10/koerper.png`
   (Aussehen: Trikot, Logo, Nummer, Helm),
3. bei Phase 2–6 zusätzlich das fertige Bild der vorherigen Phase (damit alle Bilder zusammenpassen).

**Grundtext (vor jeden Phasen-Prompt setzen):**

> Eishockeyspieler genau von hinten gesehen, Kohrener-Trikot mit Nummer 10 und Kohrener-Logo,
> weiß-dunkelblau-hellblau-grüne Kleidung, weißer Helm mit 10, wie im zweiten Bild. Gleiche Person,
> gleiche Kleidung, gleiche Größe und gleiche Position auf der Leinwand wie im ersten Bild. Kufen auf
> derselben Linie wie im ersten Bild. Dunkelblau-schwarzer Carbon-Schläger mit weiß getapter Schaufel,
> Schaufel rechts vom Spieler. Hände vom Körper verdeckt. Fotorealistisch, Abendlicht von links.
> Echter transparenter Hintergrund, kein Boden, kein Schatten, kein Puck. Bildgröße 1500 × 1250 px.

**Phase 1 – Grundstellung**
> Ruhige Schussbereitschaft: Knie leicht gebeugt, Gewicht gleichmäßig auf beiden Beinen, Oberkörper
> gerade. Schläger schräg nach rechts unten, Schaufel flach auf dem Eis an derselben Stelle wie im ersten Bild.

**Phase 2 – Bereit**
> Der Puck kommt: tiefer in die Knie, Oberkörper dreht sich leicht nach rechts. Die Schaufel hebt sich
> eine Handbreit vom Eis, weiterhin rechts neben dem Körper.

**Phase 3 – Ausholen**
> Ausholbewegung für einen Handgelenkschuss: Gewicht auf dem rechten Bein, Schultern deutlich nach
> rechts gedreht, rechter Ellbogen geht nach außen und ist seitlich zu sehen. Schaufel rechts neben
> dem Körper etwa auf Kniehöhe angehoben. Nicht über die Schulter ausholen.

**Phase 4 – Treffer**
> Moment des Schusses: Schultern wieder gerade zum Tor, Gewicht verlagert sich nach links, Körper
> gespannt. Schaufel flach auf dem Eis an genau derselben Stelle wie in der Grundstellung, der Schaft
> biegt sich leicht.

**Phase 5 – Durchschwung**
> Nach dem Schuss: Gewicht auf dem linken Bein, Oberkörper dreht nach links und nach vorn. Der Schläger
> zeigt nach vorn in Schussrichtung, also vom Betrachter weg in die Bildtiefe, und wirkt dadurch
> verkürzt. Die Schaufel ist vor dem Körper etwa auf Kniehöhe und wird vom Körper teilweise verdeckt.

**Phase 6 – Ausklingen**
> Der Spieler richtet sich nach dem Schuss wieder auf, das Gewicht kommt zurück auf beide Beine. Der
> Schläger senkt sich und kommt rechts neben dem Körper zurück Richtung Eis, die Schaufel noch knapp über dem Eis.

## Prüfen vor der Abgabe

- Alle 6 Bilder exakt 1500 × 1250, RGBA, Hintergrund wirklich transparent (keine weißen Ränder).
- Bilder übereinandergelegt und durchgeblättert: Füße bleiben auf der Fußlinie, Figur springt nicht.
- Phase 1 und 4: Schaufel auf dem Kreuz.
- Logo und Nummer in allen Bildern gleich, keine Hände oder Puck im Bild.

## Abgabe

Die 6 Dateien in einen neuen Varianten-Ordner legen, z. B.
`prototypes/kohrener-hockey-shootout/assets/figuren/spieler/kohrener-10-folge/`, und Bescheid geben.
Das Abspielen der Bildfolge wird dann eingebaut: Die Variante bekommt in `figur.js` eine Liste
`schlag: [...]`, und die bisherigen Varianten (Körper + gedrehter Schläger) funktionieren weiter.
