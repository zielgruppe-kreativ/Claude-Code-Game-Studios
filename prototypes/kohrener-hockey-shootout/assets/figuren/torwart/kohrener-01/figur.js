// PROTOTYPE - NOT FOR PRODUCTION
// Torwart-Variante "kohrener-01": Nr. 01, von vorn. Links/rechts aus Sicht des Schützen.
// Alle Koordinaten in Pixeln auf der vollen PNG-Leinwand, Ursprung oben links.
// Aufbau und Felder: assets/figuren/LIESMICH.md
FIGUR({
  name: 'Torwart Nr. 01',
  leinwand: { w: 1200, h: 1250 },
  mitteX: 600,
  helmY: 236,
  fussY: 1216,
  // von hinten nach vorn
  teile: [
    { rolle: 'koerper', datei: 'koerper.png' },
    // drehpunkt = Schulter, hand = Mitte von Blocker bzw. Fangfläche in Grundstellung
    { rolle: 'blocker', datei: 'blocker.png', drehpunkt: { x: 430, y: 485 }, hand: { x: 350, y: 790 } },
    { rolle: 'fanghand', datei: 'fanghand.png', drehpunkt: { x: 775, y: 485 }, hand: { x: 930, y: 610 } },
  ],
});
