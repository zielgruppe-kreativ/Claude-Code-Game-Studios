# Kulisse für Rechner, Handy und Tablet

Am Rechner zeigt das Spiel die Kulisse im Breitformat (`hintergrund.jpg`, `bande.png`, `tor.png`).
Auf Handy und Tablet kann jede Ausrichtung ein **eigenes Hintergrund- und Bandenbild** bekommen,
passend zugeschnitten statt beschnitten.

## Welche Variante wann

| Variante | Gerät | Bildgröße | Vorlage |
|---|---|---|---|
| `rechner` | Rechner (Standard-Kulisse, gilt auch überall, wo keine eigene Variante liegt) | 1606 × 979 | `vorlage-rechner.png` |
| `mobile-hoch` | Handy hochkant (kurze Bildschirmseite unter 600 px) | 1080 × 2337 | `vorlage-mobile-hoch.png` |
| `mobile-quer` | Handy quer | 2337 × 1080 | `vorlage-mobile-quer.png` |
| `tablet-hoch` | Tablet hochkant (größer, mit Touch) | 1536 × 2048 | `vorlage-tablet-hoch.png` |
| `tablet-quer` | Tablet quer | 2048 × 1536 | `vorlage-tablet-quer.png` |
| `breit` | jedes Gerät quer, sehr breites Fenster (Breite/Höhe ab `wideSceneFrom`, 1.9; bis 21:9) | 2560 × 1084 | `vorlage-breit.png` |

Fehlt das Bild einer Variante, nimmt das Spiel die Rechner-Kulisse. Man kann also mit einer
Variante anfangen, am besten mit `mobile-hoch`.

Am Rechner heißen die Dateien wie heute (`hintergrund.jpg`, `bande.png`, `tor.png` für das Eis) und
stehen in `config.js` unter `CONTENT.images`, die Maße unter `CONTENT.background`. Beim Rechner sind
die schraffierten Ränder die Teile, die bei sehr breiten Fenstern (21:9) unten bzw. bei 16:10 seitlich
wegfallen.

Ohne eigenes Breitbild wächst die Rechner-Kulisse bei breiten Fenstern nur gebremst mit
(`wideZoom` in `config.js`, 0.5 = halb so stark), damit das Tor nicht übergroß wird; die freien
Streifen links und rechts füllt das Spiel mit dem gespiegelten Bildrand (`CONTENT.background.wideFill`:
`'spiegeln'` oder `'strecken'`). Ein eigenes Bild für `breit` sieht dort am saubersten aus.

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

## Die drei Ebenen einzeln

Für jede Ebene gibt es je Variante eine eigene Vorlage und eine eigene Referenz, damit jede Ebene
für sich gemalt, erzeugt oder getauscht werden kann.

| Datei | Wofür |
|---|---|
| `vorlage-<variante>-hintergrund.png` | Ebene 3 farbig, Bande und Eis blass darüber. Linien und Tor wie in der Gesamtvorlage |
| `vorlage-<variante>-bande.png` | Ebene 2 farbig; Karos = muss transparent bleiben, Himmel und Eis blass als Orientierung |
| `vorlage-<variante>-eis.png` | Ebene 1 farbig; Karos = muss transparent bleiben, Himmel und Bande blass |
| `referenz/ebenen/<variante>-hintergrund.png` | die heutige Ebene 3, zugeschnitten und skaliert wie auf dem Gerät, volle Fläche |
| `referenz/ebenen/<variante>-bande.png` | die heutige Bande allein, mit Transparenz |
| `referenz/ebenen/<variante>-eis.png` | das heutige Eis allein, mit Transparenz |

`<variante>` ist auch `rechner`: Dort sind die Ebenen-Referenzen die heutigen Dateien in voller Größe.
Über jeder Vorlage stehen Dateiname, Bildgröße und der Eintrag in `config.js`
(`images.background`, `images.boards`, `images.goal`).

**Was in jede Ebene gehört:**

- **Hintergrund (hinten):** Himmel, Molkerei, Skyline, Bäume. Volle Fläche ohne Transparenz. Auch die
  Bereiche unter Bande und Eis füllen: Sie sind verdeckt, aber bewegt sich eine Ebene davor (z. B. bei
  einem Tor), werden sie kurz sichtbar. In der Referenz liegen dort noch Reste des alten Gesamtbilds,
  das ist egal.
- **Bande (Mitte):** nur die Bande zwischen grüner und blauer Linie, durchgehend über die ganze Breite,
  auch hinter dem Tor. Durch das Netz sieht man sie. Darüber und darunter transparent.
- **Eis (vorn):** nur die Eisfläche ab der blauen Linie, darüber transparent. Kein Tor, kein Netz, kein
  Puck: Das Tor zeichnet das Spiel. Spiegelungen der Torpfosten und rote Linien auf dem Eis dürfen sein,
  sie liegen in der Referenz schon richtig unter dem Tor.

**Prüfen:** Die drei Bilder übereinandergelegt ergeben wieder die ganze Kulisse, ohne Lücke an der
grünen und blauen Linie. Am besten die Bande ein paar Pixel über die blaue Linie nach unten ziehen,
das Eis deckt den Übergang ab.

**Bild-KI je Ebene:** Die Referenz der Ebene als Eingabebild nehmen, dazu die Gesamtreferenz
`referenz/<variante>-heute.png`, damit Licht und Farben zusammenpassen. Für Bande und Eis
ausdrücklich „transparenter Hintergrund, nur die Bande“ bzw. „nur die Eisfläche“ verlangen und danach
prüfen, ob die Transparenz echt ist (keine weißen oder karierten Flächen). Oft ist es einfacher, ein
Gesamtbild zu erzeugen und die Ebenen anhand der Linien der Vorlage auszuschneiden.

## Einbauen

**Rechner:** die drei Dateien in `prototypes/kohrener-hockey-shootout/assets/` ersetzen
(`hintergrund.jpg`, `bande.png`, `tor.png`). Bleiben Größe und Linien gleich, ist in `config.js`
nichts zu ändern; sonst `CONTENT.background` (Bildgröße, `goal`, `iceTop`) anpassen.

**Handy und Tablet:**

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

**Querformat (Rechner, Handy, Tablet):** derselbe Text, aber „querformatig, breites Panorama“ statt
„hochformatig“ und „das untere Drittel“ statt „die untere Bildhälfte“.

Für die Ebenen danach freistellen: Bande als eigene Ebene, Eis als eigene Ebene. Das Logo auf der
Bande besser nachträglich als Originaldatei einsetzen (`assets/logo.png`) als von der KI malen lassen.

## Vorlagen neu erzeugen

Ändert sich die Standard-Kulisse oder das Spielfeld, die Vorlagen neu rechnen:

```
python -I design/grafik-vorlagen/kulisse/erzeuge_vorlagen.py
python -I design/grafik-vorlagen/kulisse/erzeuge_vorlagen.py breit   (nur eine Variante)
```

Das schreibt auch `werte.json` mit den passenden Zahlen für `config.js` (`CONTENT.scenes`, nur
Handy und Tablet; die Rechner-Werte stehen in `CONTENT.background`).
