// PROTOTYPE - NOT FOR PRODUCTION
// Spieler-Variante "kohrener-10": Kohrener-Trikot Nr. 10, von hinten.
// Alle Koordinaten in Pixeln auf der vollen PNG-Leinwand, Ursprung oben links.
// Aufbau und Felder: assets/figuren/LIESMICH.md
FIGUR({
  name: 'Kohrener Nr. 10',
  leinwand: { w: 1500, h: 1250 },   // alle Teile haben genau diese Größe
  mitteX: 520,                      // Körpermitte (steht auf der Spielerposition)
  helmY: 94,                        // Oberkante Helm
  fussY: 1216,                      // Fußlinie (steht auf dem Eis)
  puck: { x: 1050, y: 1190 },       // Puckkontakt auf der Schaufel in Grundstellung
  // von hinten nach vorn
  teile: [
    { rolle: 'schlaeger', datei: 'schlaeger.png', drehpunkt: { x: 424, y: 589 } },
    { rolle: 'koerper', datei: 'koerper.png' },
  ],
});
