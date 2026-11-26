// PROTOTYPE - NOT FOR PRODUCTION
// Question: Macht die Kombination aus Timing und Zielen Lust auf noch eine Runde?
// Date: 2026-11-20
//
// Zwei Teile:
//   window.CONFIG  – jeder Spielwert (Tempo, Schwierigkeit, Punkte), mit value, min, max, step.
//                    Das Spiel liest sie live über tune.<name> (index.html).
//   window.CONTENT – alles Austauschbare: Bilder, Logo, Texte, Farben, Highscore-Adresse.
// Einheiten: "u" = Anteil der Torbreite (0 = linker Pfosten, 1 = rechter Pfosten);
// "px" = Pixel bei einer Torbreite von 400 px (skaliert mit der Bildschirmgröße).
window.CONFIG = {
  seed: 1, // every gameplay random call reads rng(), seeded from this (or ?seed= in the address)
  volume: { value: 0.5, min: 0, max: 1, step: 0.05 },
  musicVolume: { value: 0.4, min: 0, max: 1, step: 0.05 },    // Musik im Verhältnis zu volume; 0 = keine Musik
  buttonSize: { value: 40, min: 32, max: 64, step: 2 },       // px auf dem Bildschirm: Pause- und Ton-Knopf mindestens so groß (Fingergröße)
  hudGap: { value: 14, min: 0, max: 40, step: 1 },             // Abstand zwischen Leben-Anzeige (Pucks) und den Knöpfen darunter

  // --- Vibration (Handy/Tablet mit Touch; iPhones unterstützen sie nicht) ---
  vibration: { value: 1, min: 0, max: 1, step: 1 },           // 1 = an, 0 = aus
  vibeShot: { value: 12, min: 0, max: 100, step: 1 },          // ms beim Schuss
  vibePerfect: { value: 25, min: 0, max: 150, step: 1 },       // ms beim perfekt getimten Schuss
  vibeGoal: { value: 70, min: 0, max: 300, step: 5 },          // ms, zweimal kurz beim Tor; doppelt lang bei Spielende
  vibeMiss: { value: 30, min: 0, max: 200, step: 5 },          // ms bei Parade, Pfosten, Daneben, verpasstem Puck

  // --- Versuche ---
  lives: { value: 5, min: 1, max: 20, step: 1 },              // Versuche (Pucks oben rechts): so viele Fehlversuche bis Spielende

  // --- Pucks und Schläge ---
  puckSize: { value: 1.5, min: 0.5, max: 2.5, step: 0.05 },    // Faktor für die Puckgröße auf dem Eis, im Flug, im Netz (nur Optik)
  pucksPerPass: { value: 1, min: 1, max: 6, step: 1 },        // Pucks, die pro Pass hintereinander hereinrollen
  puckGap: { value: 0.55, min: 0.2, max: 2, step: 0.05 },     // s Abstand zwischen den Pucks eines Passes
  swingsPerPuck: { value: 3, min: 1, max: 10, step: 1 },      // Schläge pro Puck (pro Pass: × pucksPerPass)
  swingCooldown: { value: 0.22, min: 0.05, max: 1, step: 0.01 }, // s Pause zwischen zwei Schlägen
  whiffCostsLife: { value: 0, min: 0, max: 1, step: 1 },      // 1 = jeder Luftschlag kostet einen Versuch, 0 = nur verpasste Pucks

  // --- Pass ---
  passSpeed: { value: 320, min: 200, max: 1400, step: 10 },   // px/s, Puck rollt herein
  firstPassSlow: { value: 0.7, min: 0.3, max: 1, step: 0.05 },// Faktor für die ersten 2 Pässe
  passSpeedPerGoal: { value: 0.05, min: 0, max: 0.3, step: 0.01 }, // +Anteil je Tor
  passSpeedMax: { value: 1.9, min: 1, max: 3, step: 0.05 },   // höchster Faktor
  passWarn: { value: 0.75, min: 0.2, max: 2, step: 0.05 },    // s, Ankündigung vor dem Pass
  passWarnMin: { value: 0.35, min: 0.1, max: 1, step: 0.05 }, // s, kürzeste Ankündigung später

  // --- Treffer-Fenster beim Spieler ---
  hitWindow: { value: 48, min: 10, max: 120, step: 1 },       // px um die Schaufel: Schuss möglich
  perfectWindow: { value: 14, min: 2, max: 40, step: 1 },     // px: perfekter Schuss
  inputBuffer: { value: 0.08, min: 0, max: 0.25, step: 0.01 },// s: kurz zu früh geklickt zählt noch

  // --- Schuss ---
  shotTime: { value: 0.34, min: 0.12, max: 0.8, step: 0.01 },       // s Flugzeit normal
  perfectShotTime: { value: 0.24, min: 0.08, max: 0.6, step: 0.01 },// s Flugzeit perfekt
  scatter: { value: 0.10, min: 0, max: 0.3, step: 0.01 },           // u Streuung bei schlechtem Timing
  postWidth: { value: 0.025, min: 0, max: 0.08, step: 0.005 },      // u Pfosten/Latte-Zone

  // --- Torwart ---
  goalieFollowFrom: { value: 6, min: 1, max: 10, step: 1 },          // ab diesem Schuss folgt er dem Fadenkreuz
  goalieSwaySpeed: { value: 0.25, min: 0, max: 1, step: 0.05 },      // u/s, träges Pendeln am Anfang
  goalieFollowSpeed: { value: 0.55, min: 0.1, max: 3, step: 0.05 },  // u/s
  goalieFollowPerGoal: { value: 0.07, min: 0, max: 0.4, step: 0.01 },
  goalieFollowMax: { value: 2.0, min: 0.2, max: 4, step: 0.05 },
  goalieDiveSpeed: { value: 0.45, min: 0, max: 3, step: 0.05 },      // u/s, Hechtsprung nach dem Schuss
  goalieDivePerGoal: { value: 0.05, min: 0, max: 0.3, step: 0.01 },
  goalieDiveMax: { value: 1.3, min: 0.1, max: 4, step: 0.05 },
  goalieEdge: { value: 0.27, min: 0.1, max: 0.45, step: 0.01 },    // u: so nah kommt die Torwart-Mitte an einen Pfosten (Figur bleibt im Tor)
  perfectDiveFactor: { value: 0.5, min: 0, max: 1, step: 0.05 },     // perfekter Schuss: Torwart langsamer
  diveReach: { value: 0.05, min: 0, max: 0.2, step: 0.01 },          // u, Arm-/Beinstrecken
  coverHead: { value: 0.065, min: 0, max: 0.2, step: 0.005 },        // u halbe Breite Kopf
  coverBody: { value: 0.18, min: 0, max: 0.4, step: 0.01 },          // u halbe Breite Oberkörper+Arme
  coverPadsTop: { value: 0.15, min: 0, max: 0.4, step: 0.01 },       // u halbe Breite Schoner oben
  coverPadsBottom: { value: 0.21, min: 0, max: 0.5, step: 0.01 },    // u halbe Breite Schoner am Eis

  // --- Punkte ---
  pointsGoal: { value: 100, min: 0, max: 1000, step: 10 },
  pointsStreak: { value: 25, min: 0, max: 500, step: 5 },    // je Tor in Serie
  pointsPerfect: { value: 100, min: 0, max: 1000, step: 10 },
  pointsCorner: { value: 50, min: 0, max: 1000, step: 10 },  // Schuss in den Winkel

  // --- Ebenen-Animation (0 = aus) ---
  goalShake: { value: 5, min: 0, max: 20, step: 1 },                   // px: Tor-Ebene bebt bei Pfosten/Latte
  goalShakeTime: { value: 0.35, min: 0.05, max: 1.5, step: 0.05 },     // s

  // --- Figuren-Animation (gilt für Bild-Figuren aus assets/figuren/) ---
  stickSwing: { value: 1, min: 0, max: 2, step: 0.05 },        // Faktor: wie weit der Schläger beim Schuss ausholt

  // --- Schlag-Animation des Spielers (Winkel in rad, Zeiten in s) ---
  readyDist: { value: 260, min: 0, max: 800, step: 10 },       // so weit vor der Schaufel beginnt er auszuholen (Spieleinheiten)
  windupAngle: { value: 0.6, min: 0, max: 1.5, step: 0.05 },   // Ausholen: Schläger hebt sich, während der Puck kommt
  strikeTime: { value: 0.05, min: 0.02, max: 0.3, step: 0.01 },// vom Ausholen bis zum Puckkontakt
  followTime: { value: 0.09, min: 0.02, max: 0.4, step: 0.01 },// Durchschwung bis zum höchsten Punkt
  followAngle: { value: 0.45, min: 0, max: 1.5, step: 0.05 },  // Durchschwung: so hoch geht die Schaufel nach dem Schlag
  foreshorten: { value: 0.4, min: 0, max: 0.8, step: 0.05 },   // im Durchschwung zeigt der Schläger zum Tor: so viel kürzer wirkt er
  recoverTime: { value: 0.32, min: 0.1, max: 1, step: 0.02 },  // zurück in die Grundstellung, mit leichtem Nachfedern
  bodyLean: { value: 0.07, min: 0, max: 0.3, step: 0.01 },     // Körper neigt sich mit dem Schläger (Anteil des Schlägerwinkels)
  bodySquat: { value: 0.04, min: 0, max: 0.15, step: 0.005 },  // geht beim Ausholen etwas in die Knie (Anteil der Höhe)
  bodyShift: { value: 0.03, min: 0, max: 0.12, step: 0.005 },  // Gewichtsverlagerung zur Schlagseite (Anteil der Höhe)
  stickGhosts: { value: 3, min: 0, max: 6, step: 1 },          // Nachbilder des Schlägers beim Durchziehen
  hitStop: { value: 0.05, min: 0, max: 0.2, step: 0.01 },      // Standbild im Moment des Treffers
  shotKick: { value: 6, min: 0, max: 20, step: 1 },            // Kamera-Ruck in Schussrichtung (Spieleinheiten)
  hitSparks: { value: 1.6, min: 0, max: 4, step: 0.1 },        // Faktor für die Eissplitter beim Treffer
  // nur für Bildfolgen (Variante mit 'schlag: [...]' in figur.js):
  frameReady1: { value: 0.25, min: 0, max: 1, step: 0.05 },    // ab dieser Bereitschaft Bild 2 „Bereit“ (0 = Puck weit weg, 1 = an der Schaufel)
  frameReady2: { value: 0.7, min: 0, max: 1, step: 0.05 },     // ab hier Bild 3 „Ausholen“
  frameHitShare: { value: 0.5, min: 0.1, max: 1, step: 0.05 }, // so lange (Anteil von followTime) bleibt Bild 4 „Treffer“ stehen
  goalieArmMax: { value: 1.4, min: 0, max: 3, step: 0.05 },    // rad: so weit drehen Blocker/Fanghand höchstens zum Puck

  // --- Spiegelung auf dem Eis ---
  reflectGoal: { value: 0.1, min: 0, max: 0.8, step: 0.02 },   // Stärke der Spiegelung von Tor und Netz (0 = aus)
  reflectGoalie: { value: 0.8, min: 0, max: 0.8, step: 0.02 }, // Stärke der Spiegelung des Torwarts (0 = aus)
  reflectPlayer: { value: 0.7, min: 0, max: 0.8, step: 0.02 }, // Stärke der Spiegelung des Spielers (0 = aus; er steht am unteren Rand, man sieht nur wenig)
  reflectLength: { value: 0.6, min: 0.1, max: 1, step: 0.05 }, // Länge des Spiegelbilds (1 = so hoch wie das Original, kleiner = gestaucht)
  reflectStart: { value: 0.6, min: 0.1, max: 1, step: 0.05 },   // Deckkraft direkt an der Eiskante; nach unten blendet es ganz aus

  // --- Netz (Muster: CONTENT.net.style unten) ---
  // Werte nach dem Foto assets/nur_tor.png (vorher: 32 Spalten, 26 Reihen, Faden 1.3, Deckkraft 0.62, Tiefe 0.38, Seitennetz 0.07/0.55)
  netColumns: { value: 40, min: 4, max: 80, step: 1 },         // Maschen nebeneinander (mehr = feiner)
  netRows: { value: 0, min: 0, max: 120, step: 1 },            // Maschenreihen übereinander (0 = automatisch, so dass die Rauten quadratisch sind)
  netLine: { value: 1.5, min: 0.3, max: 4, step: 0.1 },        // Fadenstärke in px (bei 400 px Torbreite)
  netAlpha: { value: 0.92, min: 0.1, max: 1, step: 0.02 },     // Deckkraft der Fäden
  netEdge: { value: 0.35, min: 0, max: 1, step: 0.05 },        // dunkle Kante unter jedem Faden, wirkt plastisch (0 = aus)
  netHaze: { value: 0.22, min: 0, max: 0.6, step: 0.02 },      // heller Schleier im Tor: das dichte Netz wirkt als weiße Fläche (0 = aus)
  netDepth: { value: 0.25, min: 0, max: 0.4, step: 0.02 },     // Tiefe: die Netzmitte wölbt sich nach hinten, der Rand bleibt an Pfosten, Latte und Eis (0 = flach)
  netShade: { value: 0.12, min: 0, max: 0.5, step: 0.02 },     // Netzgrund zur Mitte hin dunkler, wirkt tiefer (0 = gleichmäßig)
  netSkirt: { value: 0.06, min: 0, max: 0.2, step: 0.01 },     // Seitennetz: so weit läuft es unten über die Pfosten hinaus, Anteil der Torbreite (0 = aus)
  netSkirtTop: { value: 0.5, min: 0.2, max: 0.9, step: 0.05 }, // ab dieser Höhe beginnt das Seitennetz am Pfosten (0 = Latte, 1 = Eis)

  // --- Torrahmen ---
  goalCorner: { value: 4, min: 0.5, max: 4, step: 0.1 },     // Rundung der oberen Ecken, Vielfaches der Pfostenstärke
  postClips: { value: 12, min: 0, max: 24, step: 1 },          // Netzhalter innen an jedem Pfosten (0 = keine)
  baseTube: { value: 0.03, min: 0, max: 0.08, step: 0.005 },  // Dicke des gepolsterten Bodenrohrs, Anteil der Torhöhe (0 = dünne Stange wie früher)
  baseTubeLift: { value: 0.07, min: 0, max: 0.15, step: 0.01 }, // so viel höher liegt das Bodenrohr in der Mitte (es ist weiter hinten)
  baseTubeBend: { value: 0.1, min: 0.02, max: 0.3, step: 0.01 }, // Länge des Bogens, mit dem das Bodenrohr in den Pfostenfuß läuft, Anteil der Torbreite
  baseTubeOut: { value: 1.2, min: 0, max: 1.2, step: 0.05 },     // so weit läuft das Bodenrohr außen an den Pfosten vorbei, Anteil des Seitennetzes (netSkirt; 0 = endet am Pfosten)
  goalSnow:{ value: 0, min: 0, max: 1, step: 1 },             // Schnee auf der Latte (1 = an, 0 = aus)
  // --- Größen auf breiten Bildschirmen ---
  playerSize: { value: 1.36, min: 0.8, max: 2, step: 0.02 },    // Größe des Spielers, Vielfaches der Torhöhe (wächst so mit Tor und Torwart mit)
  playerMax: { value: 0.6, min: 0.3, max: 0.9, step: 0.01 },    // Spieler höchstens so hoch, Anteil der Bildschirmhöhe (quer)
  playerMaxHoch: { value: 0.36, min: 0.2, max: 0.6, step: 0.01 }, // dasselbe hochkant
  wideZoom: { value: 0.5, min: 0, max: 1, step: 0.05 },         // Fenster breiter als das Kulissenbild: so stark wächst das Bild mit (1 = füllt die Breite, Tor wird groß; 0 = Tor bleibt gleich, Ränder werden aufgefüllt, siehe CONTENT.background.wideFill)
  wideSceneFrom: { value: 1.9, min: 1.6, max: 2.4, step: 0.05 }, // ab diesem Seitenverhältnis (Breite/Höhe) nimmt das Spiel die Kulisse 'breit' (CONTENT.scenes), falls deren Bild da ist
  frameThick: { value: 0.7, min: 0.3, max: 3, step: 0.05 },      // Dicke von Pfosten und Latte, Vielfaches der Dicke aus dem Hintergrund (background.goal.post)
  goalieSize: { value: 1.2, min: 0.5, max: 1.3, step: 0.01 },  // Größe des Torwarts, Anteil der Torhöhe; was er hält, wächst mit (cover* gelten für 0.92)
  goalieForward: { value: 0.1, min: 0, max: 0.2, step: 0.01 }, // Torwart steht so weit vor der Torlinie, Anteil der Torhöhe (0 = auf der Linie)

  // --- Logos/Buchstaben im Netz (welche: CONTENT.netMarks unten) ---
  netMarks: { value: 1, min: 0, max: 8, step: 0.5 },              // höchstens so viele Zeichen ins Netz (0 = keine)
  netMarkSize: { value: 0.5, min: 0.05, max: 1, step: 0.01 }, // Höhe eines Zeichens, Anteil der Torhöhe
  netMarkAlpha: { value:0.9, min: 0.1, max: 1, step: 0.05 },    // Deckkraft (wie kräftig die Schnur wirkt)

  // --- Ablauf ---
  resultTime: { value: 1.1, min: 0.3, max: 3, step: 0.1 },   // s Anzeige nach jedem Schuss
  keyAimSpeed: { value: 1.2, min: 0.2, max: 4, step: 0.1 },  // u/s Zielen mit Pfeiltasten
  touchAimSpeed: { value: 1.6, min: 0.3, max: 6, step: 0.1 }, // Torbreiten/s: so schnell gleitet das Fadenkreuz zum Finger (nur Touch; Schuss geht dorthin, wo das Fadenkreuz beim Loslassen steht)
};

window.CONTENT = {
  // Figuren: Name eines Ordners in assets/figuren/spieler/ bzw. assets/figuren/torwart/.
  // 'gezeichnet' = die im Code gezeichnete Figur. Per URL überschreibbar:
  //   index.html?spieler=kohrener-10&torwart=gezeichnet
  // Neue Variante anlegen: assets/figuren/LIESMICH.md
  figures: { player: 'kohrener-10-folge', goalie: 'kohrener-01' },
  // Bilder: Pfade relativ zu index.html.
  // Die Kulisse besteht aus drei Ebenen, alle gleich groß (imageW × imageH), von hinten nach vorn:
  //   background = Ebene 3: Himmel, Stadt, Bäume
  //   boards     = Ebene 2: Bande (PNG, oben und unten transparent)
  //   goal       = Ebene 1: Eisfläche + Tor (PNG, Tormaul transparent – dort sieht man Bande und Himmel)
  // boards/goal leer = nur background wird gezeichnet (ein einziges Komplettbild geht also auch).
  images: {
    background: 'assets/hintergrund.jpg',
    boards: 'assets/bande.png',
    goal: 'assets/tor.png',
    logo: 'assets/logo.png',
    // Leben oben rechts (quadratisch, z. B. 128 × 128 px PNG mit transparentem Rand).
    // leer = gezeichneter Puck. Nur life gesetzt = verlorenes Leben wird dasselbe Bild, blass.
    life: '',      // noch vorhandenes Leben
    lifeLost: '',  // verlorenes Leben
  },
  // Muster der Netzmaschen: 'zickzack' (geknotetes Netz), 'raute' (Rautenmaschen), 'gitter' (Quadrate).
  // Anzahl, Fadenstärke und Deckkraft: netColumns, netRows, netLine, netAlpha oben in CONFIG.
  // verticals: true = zusätzlich gerade Fäden von oben nach unten (bei 'gitter' immer dabei).
  net: { style: 'raute', verticals: false},
  // Ins Netz eingeflochtene Zeichen, der Reihe nach verteilt: oben links, oben rechts,
  // unten links, unten rechts, dann Mitte (dort steht oft der Torwart davor). Höchstens 8;
  // wie viele davon erscheinen, regelt netMarks oben in CONFIG.
  //   { text: 'K' }                  = Buchstaben/Zahlen als weiße Netzschnur
  //   { image: 'assets/logo.png' }   = Logo als weiße Silhouette (PNG mit transparentem Hintergrund;
  //                                    alles Sichtbare wird weiß, Farben entfallen)
  // Optional je Zeichen:
  //   x: 0 = linker Pfosten … 0.5 = Mitte … 1 = rechter Pfosten   (Mitte des Zeichens)
  //   y: 0 = Latte … 0.5 = halbe Höhe … 1 = Eis
  //   size: Höhe als Anteil der Torhöhe (sonst netMarkSize aus CONFIG)
  //   Beispiel: { image: 'assets/logo.png', x: 0.25, y: 0.3, size: 0.2 }
  // Ohne x/y nimmt das Zeichen den nächsten Platz der Reihenfolge oben.
  netMarks: [
     { image: 'assets/zlogo-transparent.png',x:0.5,y:0.5 },
     // { image: 'assets/logo.png',x:0.5,y:0.5 },

 //  { text: 'zielgruppe' },
 //   { text: '10' },
  ],
  // Sounds: Pfad zu einer Datei (mp3, ogg, wav; relativ zu index.html) = eigener Sound,
  // leer = der im Spiel erzeugte Sound. Lautstärke: volume, Musik zusätzlich musicVolume (oben in CONFIG).
  sounds: {
    music: '',     // Hintergrundmusik in Schleife; leer = erzeugte Orgel-Schleife
    slap: '',      // Schuss
    perfect: '',   // perfekt getimter Schuss
    whiff: '',     // Luftschlag
    pass: '',      // Puck rollt herein
    goal: '',      // Tor
    save: '',      // Parade
    post: '',      // Pfosten oder Latte
    wide: '',      // daneben
    over: '',      // Spielende
    click: '',     // Knopf
  },
  // Wo das Tor im Hintergrundbild liegt (Pixel im Originalbild, Innenkante der Pfosten).
  // Bei einem anderen Hintergrund diese Werte anpassen.
  background: {
    imageW: 1606, imageH: 979,
    goal: { left: 560, right: 1042, top: 198, bottom: 528, post: 19 },
    iceTop: 503, // Pixelzeile, an der Bande und Eis sich treffen (Drehpunkt, falls eine Ebene gezoomt wird)
    zoomLandscape: 1.0, zoomPortrait: 1.0,
    anchorY: 0, // 0 = Bild oben bündig, 1 = unten bündig
    drawGoal: true, // Tor mit Netz über das Bild zeichnen
    wideFill: 'spiegeln', // Ränder, wenn das Bild schmaler als das Fenster ist (wideZoom < 1): 'spiegeln' oder 'strecken'
  },
  // Eigene Kulisse je Gerät. Das Spiel wählt: Gerät (mobile = kurze Bildschirmseite unter 600 px,
  // tablet = größer mit Touch, desktop = sonst) + Ausrichtung (hoch/quer). Zum Testen: ?geraet=mobile|tablet|desktop
  // Bild leer = diese Variante nimmt die Standard-Kulisse oben. Vorlagen, Maße und Prompts:
  // design/grafik-vorlagen/kulisse/ANLEITUNG-KULISSE.md
  // Ein einziges Komplettbild geht auch: nur background setzen, boards und goal leer lassen.
  // background: Bildgröße und Torposition in DIESEM Bild (überschreibt die Werte oben).
  scenes: {
    'mobile-hoch': {
      images: { background: '', boards: '', goal: '' },
      background: { imageW: 1080, imageH: 2337, goal: { left: 63, right: 1009, top: 349, bottom: 1036, post: 37 }, iceTop: 986 },
    },
    'mobile-quer': {
      images: { background: '', boards: '', goal: '' },
      background: { imageW: 2337, imageH: 1080, goal: { left: 815, right: 1516, top: 259, bottom: 768, post: 28 }, iceTop: 732 },
    },
    'tablet-hoch': {
      images: { background: '', boards: '', goal: '' },
      background: { imageW: 1536, imageH: 2048, goal: { left: 260, right: 1268, top: 372, bottom: 1105, post: 40 }, iceTop: 1052 },
    },
    'tablet-quer': {
      images: { background: '', boards: '', goal: '' },
      background: { imageW: 2048, imageH: 1536, goal: { left: 643, right: 1399, top: 279, bottom: 828, post: 30 }, iceTop: 789 },
    },
    // sehr breite Fenster, jedes Gerät quer, ab CONFIG.wideSceneFrom (Vorlage: vorlage-breit.png)
    'breit': {
      images: { background: '', boards: '', goal: '' },
      background: { imageW: 2560, imageH: 1084, goal: { left: 952, right: 1603, top: 240, bottom: 713, post: 26 }, iceTop: 679 },
    },
  },
  colors: {
    navy: '#1d3f8f', sky: '#2fb4e9', green: '#7dc242', red: '#d7262e',
    white: '#ffffff', text: '#ffffff', shadow: 'rgba(8,20,55,0.75)',
    browser: '#0b1a3f', // Farbe der Browserleiste am Handy und der Seite hinter dem Spiel
  },
  player: { number: '10', jerseyText: 'Kohrener' },
  goalie: { number: '01' },
  texts: {
    title: 'Kohrener Hockey-Shootout',
    subtitle: 'Wie viele Tore schaffst du?',
    start: 'Spielen',
    // Steuerung auf dem Startbildschirm, je nach Gerät. icon: finger, mouse, crosshair, star, keys
    controlsTouch: [
      { icon: 'finger', text: 'Finger aufs Tor halten – das Fadenkreuz gleitet hin' },
      { icon: 'crosshair', text: 'Loslassen schießt, sobald der Puck bei dir ist' },
      { icon: 'star', text: 'Perfektes Timing und Winkel geben Extrapunkte' },
    ],
    controlsMouse: [
      { icon: 'mouse', text: 'Maus aufs Tor – das Fadenkreuz folgt' },
      { icon: 'crosshair', text: 'Klick schießt, sobald der Puck bei dir ist' },
      { icon: 'star', text: 'Perfektes Timing und Winkel geben Extrapunkte' },
      { icon: 'keys', text: 'Pfeile zielen · Leertaste schießt · P Pause · M Ton' },
    ],
    hintTouch: 'Finger halten zum Zielen – loslassen schießt!',
    hint: 'Zielen – und klicken, wenn der Puck bei dir ist!',
    best: 'Bestwert',
    score: 'Punkte',
    goals: 'Tore',
    streak: 'Serie ×{n}',
    goal: 'TOR!',
    perfect: 'Perfekt getroffen!',
    corner: 'Im Winkel!',
    saved: 'Gehalten!',
    post: 'Pfosten!',
    bar: 'Latte!',
    wide: 'Daneben!',
    whiff: 'Luftschlag!',
    missed: 'Verpasst!',
    lastTry: 'Letzter Versuch!',
    paused: 'Pause',
    pauseHintTouch: 'Tippen: weiter',
    pauseHint: 'Klick oder P: weiter',
    gameOver: 'Spielende',
    finalScore: '{score} Punkte · {goals} Tore',
    formTitle: 'Ab in die Highscore-Liste!',
    formName: 'Name',
    formEmail: 'E-Mail-Adresse',
    formConsent: 'Ich willige ein, dass mein Name, meine E-Mail-Adresse und meine Punkte für die Highscore-Liste gespeichert werden.',
    formPrivacy: 'Datenschutzhinweise',
    formSubmit: 'Eintragen',
    formAgain: 'Nochmal spielen',
    formSending: 'Wird gesendet …',
    formSent: 'Eingetragen! Viel Glück in der Rangliste.',
    formRank: 'Platz {rank} von {total}',
    formNewBest: 'Neuer persönlicher Bestwert: {best} Punkte!',
    formBestKept: 'Dein Bestwert bleibt {best} Punkte.',
    formLocalNote: '(Nur auf diesem Gerät – es ist noch keine Highscore-Adresse eingetragen.)',
    formFullList: 'Ganze Bestenliste ansehen',
    formLocal: 'Gespeichert – nur auf diesem Gerät, es ist noch keine Highscore-Adresse eingetragen.',
    formError: 'Senden hat nicht geklappt. Dein Eintrag ist auf diesem Gerät gespeichert.',
    formInvalid: 'Bitte Name, gültige E-Mail und Einwilligung angeben.',
    restartHint: 'Enter oder R: nochmal',
  },
  highscore: {
    // Adresse der externen Highscore-Seite. Leer = nur lokal speichern.
    // Gesendet wird per POST als JSON: {name, email, score, goals, bestStreak, consent, game, time}
    // Mit dem PHP-Ordner highscore/ auf dem Webspace: endpoint: 'highscore/api.php', listUrl: 'highscore/'
    // Einrichten, Export, Datenschutz: highscore/LIESMICH.md
    endpoint: 'https://www.zielgruppe-kreativ.com/xmas/api.php',
    listUrl: 'https://www.zielgruppe-kreativ.com/xmas/',    // Link „Ganze Bestenliste“ unter der Liste im Spiel, leer = kein Link
    privacyUrl: '', // Link für "Datenschutzhinweise"
    gameId: 'kohrener-hockey-shootout',
  },
};
