"""Erzeugt die Vorlagen für die Schlag-Bildfolge des Spielers (6 Posen).

Aufruf aus dem Projektordner:
    python -I design/grafik-vorlagen/spieler/erzeuge_vorlagen.py

Liest die fertige Bildfolge der Variante kohrener-10-folge und schreibt nach
design/grafik-vorlagen/spieler/:
  vorlage-schlag-N-<name>.png   beschriftete Vorlage je Pose (wie vorlage-spieler-teile.png)
  referenz/schlag-N-<name>.png  Kopie des fertigen Bildes, 1500 x 1250, als Eingabebild für die Bild-KI
  uebersicht-schlag.png         alle Posen nebeneinander
"""
import os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
FOLGE = os.path.join(ROOT, 'prototypes', 'kohrener-hockey-shootout', 'assets', 'figuren', 'spieler', 'kohrener-10-folge')
CW, CH = 1500, 1250                          # Leinwand der Figur
MITTE_X, HELM_Y, FUSS_Y = 520, 94, 1216
PUCK = (1050, 1190)                          # Puckkontakt auf der Schaufel

# (Nr, Dateiname, Titel, Beschreibung, Puckkreuz verbindlich?). Beschreibung = wie die fertige Folge der Nr. 10 aussieht.
POSEN = [
    (1, 'grundstellung', 'Grundstellung',
     ['Breiter Stand, Knie leicht gebeugt, Gewicht auf beiden Beinen, Arme vor dem Körper.',
      'Schaufel flach auf dem Eis, genau auf dem grünen Kreuz.'], True),
    (2, 'bereit', 'Bereit – der Puck kommt',
     ['Tief in den Knien, Oberkörper leicht nach rechts gedreht.',
      'Schaufel weiter rechts, knapp über dem Eis.'], False),
    (3, 'ausholen', 'Ausholen',
     ['Gewicht rechts, Schultern deutlich nach rechts gedreht, rechter Ellbogen außen.',
      'Schläger fast waagerecht nach rechts, Schaufel etwa auf Hüfthöhe.',
      'Handgelenkschuss: NICHT über die Schulter ausholen.'], False),
    (4, 'treffer', 'Treffer',
     ['Schultern wieder gerade, Gewicht wandert nach links.',
      'Schaufel flach auf dem Eis, genau auf dem grünen Kreuz (hier trifft der Puck).'], True),
    (5, 'durchschwung', 'Durchschwung',
     ['Gewicht auf dem linken Bein, rechtes Bein gestreckt, Oberkörper nach links/vorn gedreht.',
      'Schläger zeigt nach vorn ZUM TOR (in die Bildtiefe) und wirkt dadurch kurz,',
      'Schaufel vor dem Körper, teils verdeckt.'], False),
    (6, 'ausklingen', 'Ausklingen',
     ['Richtet sich wieder auf, Stand wie in der Grundstellung.',
      'Schläger zurück rechts neben dem Körper, Richtung Eis.'], False),
]

def font(size, bold=False):
    for f in (['arialbd.ttf', 'Arial Bold.ttf'] if bold else ['arial.ttf', 'Arial.ttf']):
        for d in ('C:/Windows/Fonts', '/Library/Fonts', '/usr/share/fonts/truetype/msttcorefonts'):
            p = os.path.join(d, f)
            if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def tint(im, rgb, alpha):
    """Eingefärbte, halbtransparente Kopie eines Teils (Geister-Figur in der Vorlage)."""
    a = im.getchannel('A').point(lambda v: int(v * alpha))
    gray = ImageOps.grayscale(im.convert('RGB'))
    return Image.merge('RGBA', [gray.point(lambda v, c=c: int(c * 0.55 + v * 0.45)) for c in rgb] + [a])

def checker(w, h, s=40):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    for y in range(0, h, s):
        for x in range(0, w, s):
            if (x // s + y // s) % 2: d.rectangle([x, y, x + s - 1, y + s - 1], fill=(236, 239, 244))
    return im

def cross(d, x, y, r, col, w=5):
    d.line([(x - r, y), (x + r, y)], fill=col, width=w); d.line([(x, y - r), (x, y + r)], fill=col, width=w)

def vorlage(nr, key, titel, text, puck_fix, bild):
    M, TOP = 20, 300
    W, H = CW + 2 * M, CH + TOP + M
    img = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(img)
    navy, red, green, grey = (16, 32, 74), (215, 38, 46), (46, 150, 50), (110, 120, 140)
    d.text((M, 16), f'VORLAGE SCHLAG {nr}/6 – {titel} · spieler-schlag-{nr}-{key}.png', font=font(30, True), fill=navy)
    y = 64
    for line in text:
        d.text((M, y), line, font=font(22), fill=navy); y += 32
    d.text((M, y + 4), 'Blau-grau = fertige Pose der Kohrener Nr. 10 (referenz/) – so soll die Phase aussehen.',
           font=font(20), fill=grey)
    d.text((M, TOP - 34), 'Leinwand (rot umrandet) = genau 1500 × 1250 px liefern, PNG mit transparentem Hintergrund:',
           font=font(22, True), fill=red)
    img.paste(checker(CW, CH), (M, TOP))
    g = tint(bild, (150, 160, 180), 0.6)
    base = img.crop((M, TOP, M + CW, TOP + CH)).convert('RGBA'); base.alpha_composite(g)
    img.paste(base.convert('RGB'), (M, TOP)); d = ImageDraw.Draw(img)
    ox, oy = M, TOP
    d.rectangle([ox - 2, oy - 2, ox + CW + 1, oy + CH + 1], outline=red, width=3)
    for yy in range(oy, oy + CH, 24): d.line([(ox + MITTE_X, yy), (ox + MITTE_X, yy + 12)], fill=navy, width=2)
    d.text((ox + MITTE_X + 10, oy + 8), 'Mitte der Figur', font=font(20), fill=navy)
    d.line([(ox, oy + HELM_Y), (ox + CW, oy + HELM_Y)], fill=grey, width=2)
    d.text((ox + 20, oy + HELM_Y + 6), 'Oberkante Helm in Grundstellung (in den Knien darf er tiefer liegen)', font=font(20), fill=grey)
    d.line([(ox, oy + FUSS_Y), (ox + CW, oy + FUSS_Y)], fill=(29, 63, 143), width=4)
    d.text((ox + 20, oy + FUSS_Y + 6), 'Fußlinie: Kufen stehen hier – in jeder Phase gleich', font=font(20, True), fill=(29, 63, 143))
    px, py = PUCK
    cross(d, ox + px, oy + py, 26, green)
    d.text((ox + px - 330, oy + py - 70), 'Puck-Kontakt: Schaufel MUSS hier liegen' if puck_fix else 'Puck-Kontakt (in dieser Phase nicht verbindlich)',
           font=font(22, True), fill=green)
    img.save(os.path.join(HERE, f'vorlage-schlag-{nr}-{key}.png'), optimize=True)

def main():
    os.makedirs(os.path.join(HERE, 'referenz'), exist_ok=True)
    thumbs = []
    for nr, key, titel, text, fix in POSEN:
        bild = Image.open(os.path.join(FOLGE, f'spieler-schlag-{nr}-{key}.png')).convert('RGBA')
        assert bild.size == (CW, CH), f'Bild {nr} ist {bild.size}, erwartet {(CW, CH)}'
        shutil.copyfile(os.path.join(FOLGE, f'spieler-schlag-{nr}-{key}.png'), os.path.join(HERE, 'referenz', f'schlag-{nr}-{key}.png'))
        vorlage(nr, key, titel, text, fix, bild)
        thumbs.append((nr, titel, bild))
    tw, th = 500, 440
    sheet = Image.new('RGB', (tw * 3, th * 2 + 70), (234, 238, 245)); d = ImageDraw.Draw(sheet)
    d.text((20, 18), 'SCHLAG DES SPIELERS – 6 Phasen, Leinwand 1500 × 1250, Füße fest auf der Fußlinie', font=font(26, True), fill=(16, 32, 74))
    for i, (nr, titel, ref) in enumerate(thumbs):
        x, y = (i % 3) * tw, 70 + (i // 3) * th
        t = ref.resize((int(CW * 0.31), int(CH * 0.31)), Image.LANCZOS)
        sheet.paste(t, (x + 15, y + 10), t)
        fy = y + 10 + int(FUSS_Y * 0.31); d.line([(x + 15, fy), (x + 15 + t.width, fy)], fill=(29, 63, 143), width=2)
        d.text((x + 20, y + th - 44), f'{nr}  {titel}', font=font(22, True), fill=(16, 32, 74))
    sheet.save(os.path.join(HERE, 'uebersicht-schlag.png'), optimize=True)
    print('fertig:', len(thumbs), 'Vorlagen')

if __name__ == '__main__':
    main()
