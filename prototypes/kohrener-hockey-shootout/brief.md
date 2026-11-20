# Game Brief: Kohrener Hockey-Shootout

## In your words
Hockey-Shootout wie lagged.com/hockey-shootout: Spieler (Kohrener-Trikot, Nr. 10) schießt auf einen Torwart vor Berliner Winterkulisse. Alle Grafiken, Logos und Texte sollen austauschbar sein.

1. Schuss: der Puck kommt von einer Seite rein auf höhe des Spieler,Fadenkreuz gesteuert mit maus oder finger zeigt an die Position im Tor, bei klick wenn der puck auf höhe des Spielers, dann puck in richtung fadenkreuz,sonst luftschlag
3. Bilder: der üblich auch der Spieler nachbauen
5. Ziel: es wird eine externe seite geben, wo der Highscore angezeit wird, der Spieler muss sich mit name und e-Mail-Adresse eintragen
2, 4, 6, 7, 8: alles andere der übliche Fall
After play: mann müsste auc höfftesers schlagen können, auch mehr pucks sollte möglich sien, einstellbar per config
After play: „öfter schlagen“ = Mehrere Schläge pro Pass · „mehr Pucks“ = Beides (mehr Versuche und mehrere Pucks pro Pass)

**Pitch:** Ein Pass rollt herein, du triffst genau den richtigen Moment und jagst den Puck dorthin, wo dein Fadenkreuz steht – vorbei an einem Torwart, der mit jedem Tor schneller wird.

**Genre:** Arcade-Sport, Penalty-Shootout

**Controls:** Maus oder Finger bewegt das Fadenkreuz über das Tor; Klick/Tippen schießt – ist ein Puck gerade beim Spieler, fliegt er Richtung Fadenkreuz, sonst Luftschlag, und man darf nochmal schlagen (mehrere Schläge pro Puck).

**Question:** Macht die Kombination aus Timing (Puck annehmen) und Zielen (Lücke beim Torwart) Lust auf „noch eine Runde“?

**Hooks:** Zwei Dinge gleichzeitig: Der Pass von der Seite gibt den Takt vor, das Fadenkreuz das Ziel. Perfekt getimt (Sweet Spot) geht der Schuss härter und genauer.

**Intent:**

## Look and references
- Look: 2D-Illustration im Stil deiner Bilder. Hintergrund ist deine Winterkulisse (Abendrot, Molkerei, Fernsehturm, Brandenburger Tor, Kohrener-Banden) aus `assets/`. Davor ein gezeichnetes rotes Tor mit Netz, das den eingebauten Torwart verdeckt; davor der gezeichnete Torwart, weiß-blau mit „01“, beweglich. Unten der nachgebaute Spieler von hinten im Kohrener-Trikot Nr. 10 (Weiß, Dunkelblau, Hellblau, Grün). Palette: Eisblau und Abendrot (Hintergrund), Dunkelblau #1d3f8f (Spieler, Text), Hellblau und Grün (Akzente), Rot (Tor, Fadenkreuz). Signatur-Detail: Eissplitter und Leuchtspur hinter einem perfekt getimten Schuss. Every figure drawn, no emoji, no plain circles.
- References: deine Bilder `assets/Fokussierter-Torwart-vor-Berliner-Winterkulisse-(1).png` (Hintergrund, Torwart-Look) und `assets/Eishockeyspieler mit Kohrener-Trikot.png` (Spieler-Look, nachgebaut); lagged.com Hockey Shootout (nur das Prinzip Schütze gegen Torwart).
- View: 2D · Camera: statisch, von hinten über die Schulter des Schützen aufs Tor

## First minute
Startbildschirm mit Logo, Titel und „Spielen“. Nach dem Klick: Spieler unten, Tor oben, das Fadenkreuz folgt Maus/Finger. Ein Hinweis: „Zielen – und schießen, wenn der Puck bei dir ist“. Der erste Pass rollt langsam herein, der Torwart ist noch träge; ein Klick im richtigen Moment ergibt das erste Tor mit Netzwackeln, Jubel-Text und Punkten. Ab dem dritten oder vierten Pass folgt der Torwart dem Fadenkreuz – jetzt zählt, wohin du zielst.

## Challenge
Ab dem 4. Pass reagiert der Torwart auf die Zielrichtung; jedes Tor macht ihn schneller und den Pass flotter. Gehalten, daneben oder ein verpasster Puck kostet einen von 5 Versuchen; ein Luftschlag kostet nichts, außer `whiffCostsLife` ist 1. Perfektes Timing gibt Bonuspunkte und ist schwerer zu halten. Nach etwa 8–12 Toren wird es richtig eng.

## Core loop
- Pass kommt von links oder rechts, das Fadenkreuz zielt auf eine Lücke.
- Getimter Klick schießt → Tor bringt Punkte und Serienbonus, der Torwart wird schneller.
- Gehalten, daneben oder Luftschlag kostet einen Versuch.
- Nach 3 Fehlversuchen Schluss → Name und E-Mail eintragen für die Highscore-Liste → nochmal.

## Goal & fail state
- Ziel: so viele Punkte wie möglich, auf die externe Highscore-Liste
- Ende: alle Versuche verbraucht (Standard 5: gehalten, daneben oder verpasster Puck)

## Features
- [x] Pass von wechselnden Seiten, Fadenkreuz per Maus und Touch, Treffer-Fenster beim Spieler, Luftschlag wenn der Puck nicht da ist
- [ ] Sweet Spot: perfektes Timing = härterer, genauerer Schuss mit Leuchtspur
- [ ] Torwart, der dem Fadenkreuz folgt und mit jedem Tor schneller wird
- [x] Punkte, Serienbonus, Versuche (Pucks) – groß sichtbar
- [x] Mehrere Schläge pro Puck, mehrere Pucks pro Pass, Anzahl der Versuche – alles in `config.js` (lives, pucksPerPass, puckGap, swingsPerPuck, swingCooldown, whiffCostsLife)
- [x] Spielende mit Formular (Name, E-Mail, Einwilligung mit Datenschutz-Link), Senden an eine austauschbare URL der externen Highscore-Seite *(inferred (strong))* (thin stand-in)
- [x] Alle Bilder, Logos, Texte und Farben austauschbar in `config.js`; Texte auf Deutsch
- [x] Läuft auf Handy (Hochformat) und Desktop *(provisional)*

## Your systems
- Fadenkreuz-Schuss mit Timing · in the slice
- Highscore-Eintrag mit Name und E-Mail für externe Seite · thin stand-in *(guessed)*

## Keep
-

## Avoid
- Name, Grafik und UI von lagged.com Hockey Shootout

## Out of scope
- Die externe Highscore-Seite selbst und ein Server: needs a server. Gebaut wird das Formular, das Name, E-Mail und Punkte als JSON an eine einstellbare URL schickt; ohne URL bleibt der Eintrag lokal gespeichert und das wird angezeigt.
- Ein Kommentator: grow it
- Wiederholung eines schönen Tors: change it after play

## Build order
1. Das Spiel komplett: Pass, Fadenkreuz, Schuss oder Luftschlag, Torwart, Punkte, 3 Versuche, Spielende mit Highscore-Formular
2. Sweet Spot und Leuchtspur, Torwart-Steigerung feinjustieren
3. Feinschliff an Grafik, Sound und Texten

---
**Kill condition:** Wenn Timing und Zielen sich nach zwei Tuning-Runden gegeneinander anfühlen statt zusammen *(guessed)*

**Who it's for / what they feel:** Gelegenheitsspieler auf einer Marken- oder Aktionsseite, die 2 Minuten Spaß wollen und „noch einmal“ sagen *(guessed)*

**Games you love / don't:** lagged.com Hockey Shootout (das Prinzip)
