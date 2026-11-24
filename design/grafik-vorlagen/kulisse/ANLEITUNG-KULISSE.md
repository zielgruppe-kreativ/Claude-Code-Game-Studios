# Eigene Kulisse für Handy und Tablet

Am Rechner zeigt das Spiel die Kulisse im Breitformat. Auf Handy und Tablet kann jede Ausrichtung
ein **eigenes Hintergrund- und Bandenbild** bekommen, passend zugeschnitten statt beschnitten.

## Welche Variante wann

| Variante | Gerät | Bildgröße | Vorlage |
|---|---|---|---|
| `mobile-hoch` | Handy hochkant (kurze Bildschirmseite unter 600 px) | 1080 × 2337 | `vorlage-mobile-hoch.png` |
| `mobile-quer` | Handy quer | 2337 × 1080 | `vorlage-mobile-quer.png` |
| `tablet-hoch` | Tablet hochkant (größer, mit Touch) | 1536 × 2048 | `vorlage-tablet-hoch.png` |
| `tablet-quer` | Tablet quer | 2048 × 1536 | `vorlage-tablet-quer.png` |

Fehlt das Bild einer Variante, nimmt das Spiel die heutige Kulisse. Man kann also mit einer
Variante anfangen, am besten mit `mobile-hoch`.

Zum Ansehen am Rechner: `index.html?geraet=mobile` oder `?geraet=tablet`, dazu das Browserfenster
hoch bzw. breit ziehen.

## Die Vorlagen

- `vorlage-<variante>.png` zeigt die heutige Kulisse so, wie das Spiel sie auf dem Gerät zeigt,
  abgedunkelt und mit Markierungen:
  - **roter Rahmen = Tor.** Das Tor zeichnet das Spiel selbst. Im Bild steht dort nur, was *hinter*
    dem Tor liegt: Bande und Himmel.
  - **grüne Linie = Bande oben**, **blaue Linie = Eislinie** (dort trifft die Bande aufs Eis).
  - **gelber Rahmen = Spieler.** Dort steht die Figur und verdeckt das Bild.
  - **weiße Rahmen = Anzeigen** (Punkte, Pucks, Ton, Pause). Dort ruhige Flächen, kein Logo.
  - **orange schraffiert = Randbereich.** Nicht jedes Gerät zeigt ihn, je nach Bildschirmformat
    wird er abgeschnitten. Dort nur Eis oder Himmel, nichts Wichtiges.
- `referenz/<variante>-heute.png` ist dasselbe ohne Markierungen, das Eingabebild für die Bild-KI.

Die Vorlage als unterste Ebene ins Grafikprogramm legen, das neue Bild darüber einpassen, die
Vorlage-Ebene vor dem Export ausblenden. Exportiert wird **die ganze Fläche** in genau der Größe
aus der Tabelle.

## Liefern: drei Ebenen oder ein Bild

**Drei Ebenen** (wie heute am Rechner, damit Bande oder Himmel später animiert werden können), alle
in der Größe der Variante, deckungsgleich:

| Datei | Inhalt | Transparenz |
|---|---|---|
| `hintergrund-<variante>.jpg` | Himmel, Molkerei, Skyline, Bäume, volle Fläche | keine |
| `bande-<variante>.png` | nur die Bande mit den Werbeflächen, zwischen grüner und blauer Linie | alles außer der Bande |
| `eis-<variante>.png` | nur die Eisfläche ab der blauen Linie | alles darüber |

**Ein Komplettbild** geht auch: nur `hintergrund-<variante>.jpg` mit Himmel, Bande und Eis.

## Einbauen

1. Dateien nach `prototypes/kohrener-hockey-shootout/assets/` legen.
2. In `config.js` unter `CONTENT.scenes` bei der Variante eintragen, zum Beispiel:
   ```js
   'mobile-hoch': {
     images: { background: 'assets/hintergrund-mobile-hoch.jpg', boards: 'assets/bande-mobile-hoch.png', goal: 'assets/eis-mobile-hoch.png' },
     background: { imageW: 1080, imageH: 2337, goal: { left: 63, right: 1009, top: 349, bottom: 1036, post: 37 }, iceTop: 986 },
   },
   ```
   Bei einem Komplettbild bleiben `boards` und `goal` leer (`''`).
3. Die Zahlen unter `background` sind schon eingetragen und passen, solange das Bild die Größe
   aus der Tabelle hat und die Linien der Vorlage einhält. Liegt die Eislinie woanders, `iceTop`
   anpassen. Die Torposition (`goal`) nur ändern, wenn das Tor bewusst an eine andere Stelle soll.
4. Einen Eintrag in `assets/provenance.yaml` ergänzen (woher das Bild stammt).

## Prompts für die Bild-KI

Am besten mit `referenz/<variante>-heute.png` als Eingabebild arbeiten: Bild-zu-Bild oder Erweitern
(Outpainting). Dann bleiben Eislinie und Bande dort, wo das Spiel sie erwartet.

**Hochformat (Handy, Tablet):**
> Winterliche Eishockey-Szene im Freien in der Abenddämmerung, Blick vom Eis auf die Bande, hochformatig.
> Oben ein weiter Himmel in Blau, Violett und Orange mit zarten Wolken, darunter am Horizont die Berliner
> Skyline mit Fernsehturm und verschneiten Bäumen, links eine Molkerei mit Silo. Quer durchs Bild eine
> weiße Eishockey-Bande mit dunkelblauer Oberkante und hellblauem Fußstreifen, darauf das Logo
> „Kohrener Landmolkerei“. Die untere Bildhälfte ist eine glänzende, zerkratzte Eisfläche mit
> Lichtreflexen, ohne Spieler, ohne Tor, ohne Puck. Malerisch-realistischer Stil, weiches Abendlicht von
> links, ruhige Flächen oben links und oben rechts.

**Querformat (Handy, Tablet):** derselbe Text, aber „querformatig, breites Panorama“ statt „hochformatig“
und „das untere Drittel“ statt „die untere Bildhälfte“.

Für die Ebenen danach freistellen: Bande als eigene Ebene, Eis als eigene Ebene. Das Logo auf der
Bande besser nachträglich als Originaldatei einsetzen (`assets/logo.png`) als von der KI malen lassen.

## Vorlagen neu erzeugen

Ändert sich die Standard-Kulisse oder das Spielfeld, die Vorlagen neu rechnen:

```
python -I design/grafik-vorlagen/kulisse/erzeuge_vorlagen.py
```

Das schreibt auch `werte.json` mit den passenden Zahlen für `config.js`.
