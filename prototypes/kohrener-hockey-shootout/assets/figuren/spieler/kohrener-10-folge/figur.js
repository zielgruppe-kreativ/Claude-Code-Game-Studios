// PROTOTYPE - NOT FOR PRODUCTION
// Spieler-Variante "kohrener-10-folge": Kohrener-Trikot Nr. 10, von hinten, Schuss als Bildfolge.
// Jedes Bild zeigt die ganze Figur samt Schläger. Pixel auf der vollen Leinwand, Ursprung oben links.
// Aufbau und Felder: assets/figuren/LIESMICH.md
FIGUR({
  name: 'Kohrener Nr. 10 (Bildfolge)',
  leinwand: { w: 1500, h: 1250 },
  mitteX: 520,
  helmY: 94,                        // Oberkante Helm in Bild 1 (bestimmt die Größe im Spiel)
  fussY: 1216,
  puck: { x: 1050, y: 1190 },       // Puckkontakt in Bild 1 und 4
  // genau 6 Bilder, in dieser Reihenfolge:
  // 1 Grundstellung · 2 Bereit · 3 Ausholen · 4 Treffer · 5 Durchschwung · 6 Ausklingen
  schlag: [
    'spieler-schlag-1-grundstellung.png',
    'spieler-schlag-2-bereit.png',
    'spieler-schlag-3-ausholen.png',
    'spieler-schlag-4-treffer.png',
    'spieler-schlag-5-durchschwung.png',
    'spieler-schlag-6-ausklingen.png',
  ],
});
