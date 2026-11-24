"""Erzeugt Referenzen und Vorlagen für die Posen des Torwarts (9 + 1 optional).

Aufruf aus dem Projektordner:
    python -I design/grafik-vorlagen/torwart/erzeuge_vorlagen.py

Liest die Teile der Torwart-Variante kohrener-01 (Körper, Blocker, Fanghand) und setzt jede Pose so
zusammen, wie das Spiel die Teile bewegt: der ganze Torwart neigt sich beim Seitwärtsgleiten um die
Füße (lean * 0.08 rad), Blocker bzw. Fanghand drehen sich an der Schulter, bis die Hand auf den Schuss
zeigt (höchstens goalieArmMax). Schreibt nach design/grafik-vorlagen/torwart/:
  referenz/torwart-N-<name>.png  freigestellte Pose, 1200 x 1250, als Eingabebild für die Bild-KI
  referenz/teile/torwart-*.png   Kopie der drei Einzelteile (Körper, Blocker, Fanghand)
  vorlage-torwart-N-<name>.png   beschriftete Vorlage je Pose
  uebersicht-torwart.png         alle Posen nebeneinander
Die Referenzen zeigen nur, was das Spiel heute kann (Arme drehen, Körper neigt sich). Beine und
Schoner bewegen sich darin nicht: wie sie sich bewegen sollen, beschreibt der Text jeder Pose.
"""
import math, os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
FIG = os.path.join(ROOT, 'prototypes', 'kohrener-hockey-shootout', 'assets', 'figuren', 'torwart', 'kohrener-01')
CW, CH = 1200, 1250                          # Leinwand der Figur (figur.js)
MITTE_X, HELM_Y, FUSS_Y = 600, 236, 1216
BLOCKER = {'drehpunkt': (430, 485), 'hand': (350, 790)}   # aus Sicht des Schützen links
FANGHAND = {'drehpunkt': (775, 485), 'hand': (930, 610)}  # aus Sicht des Schützen rechts
ARM_MAX = 1.4                                # goalieArmMax in config.js (rad)
LEAN = 0.08                                  # Neigung je Einheit lean, wie drawGoalieFigure
U = (FUSS_Y - HELM_Y) / 100                  # Figurpixel je Spieleinheit (100 = Körpergröße)

# (Nr, Name, Titel, lean -1..1 (+ = nach rechts), Ziel (dx, dy) in Spieleinheiten oder None, Puck gefangen?,
#  Beschreibung, optional?). dx > 0 = rechts aus Sicht des Schützen, dy < 0 = über dem Eis.
POSEN = [
    (1, 'grundstellung', 'Grundstellung', 0, None, False,
     ['Breit und tief, Knie gebeugt, Schoner zusammen auf dem Eis.',
      'Blocker links, Fanghand rechts, beide vor dem Körper, Blick zum Schützen.'], False),
    (2, 'schritt-links', 'Schritt nach links', -1, None, False,
     ['Gleitet nach links (aus Sicht des Schützen): Gewicht auf dem linken Bein,',
      'rechtes Bein schiebt ab, Körper neigt sich leicht in die Laufrichtung. Arme wie in Grundstellung.'], False),
    (3, 'schritt-rechts', 'Schritt nach rechts', 1, None, False,
     ['Gleitet nach rechts: Gewicht auf dem rechten Bein, linkes Bein schiebt ab,',
      'Körper neigt sich leicht in die Laufrichtung. Arme wie in Grundstellung.'], False),
    (4, 'fanghand-oben', 'Fanghand oben', 0.4, (40, -88), False,
     ['Schuss rechts oben: Fanghand streckt sich nach rechts oben, Handschuh offen zum Schützen.',
      'Körper geht leicht mit nach rechts, Füße bleiben auf dem Eis.'], False),
    (5, 'fanghand-mitte', 'Fanghand Mitte', 0.4, (45, -50), False,
     ['Schuss rechts auf Hüfthöhe: Fanghand seitlich nach rechts ausgestreckt, Handschuh offen.',
      'Körper geht leicht mit nach rechts.'], False),
    (6, 'blocker-oben', 'Blocker oben', -0.4, (-42, -65), False,
     ['Schuss links oben: Blocker-Arm streckt sich nach links oben, Blockerfläche zum Schützen.',
      'Körper geht leicht mit nach links. Schläger bleibt in der Blockerhand, zeigt nach unten',
      'und bleibt ganz auf der Leinwand (in der Referenz ragt er links etwas heraus).'], False),
    (7, 'blocker-mitte', 'Blocker Mitte', -0.4, (-45, -50), False,
     ['Schuss links auf Hüfthöhe: Blocker seitlich nach links ausgestreckt.',
      'Körper geht leicht mit nach links.'], False),
    (8, 'schoner-links', 'Schoner links', -1, (-38, -6), False,
     ['Flacher Schuss links: Butterfly – Knie auf dem Eis, linker Schoner flach nach links',
      'ausgestreckt, Schlägerblatt deckt den Boden. Hier nur die Armstellung, Beine nach Text.'], False),
    (9, 'schoner-rechts', 'Schoner rechts', 1, (38, -6), False,
     ['Flacher Schuss rechts: Butterfly – Knie auf dem Eis, rechter Schoner flach nach rechts',
      'ausgestreckt. Hier nur die Armstellung, Beine nach Text.'], False),
    (10, 'gefangen', 'Gefangen (optional)', 0, (30, -55), True,
     ['Nach dem Fang: Fanghand vor der rechten Brust, Puck (schwarz) im Handschuh sichtbar,',
      'Körper wieder aufrecht in Grundstellung.'], True),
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

def arm_angle(arm, target):
    """Drehung (rad, im Uhrzeigersinn wie im Canvas), damit die Hand auf das Ziel zeigt – wie im Spiel."""
    (px, py), (hx, hy) = arm['drehpunkt'], arm['hand']
    a = math.atan2(target[1] - py, target[0] - px) - math.atan2(hy - py, hx - px)
    a = math.atan2(math.sin(a), math.cos(a))
    return max(-ARM_MAX, min(ARM_MAX, a))

def turn(pt, pv, a):
    c, s = math.cos(a), math.sin(a); x, y = pt[0] - pv[0], pt[1] - pv[1]
    return (pv[0] + x * c - y * s, pv[1] + x * s + y * c)

def pose(teile, lean, ziel, gefangen):
    """Torwart in einer Pose; gibt Bild und Lage von Ziel und Hand (nach der Neigung) zurück."""
    koerper, blocker, fanghand = teile
    target = ziel and (MITTE_X + ziel[0] * U, FUSS_Y + ziel[1] * U)
    want = None if not ziel else ('fanghand' if ziel[0] >= 0 else 'blocker')
    fig = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
    fig.alpha_composite(koerper)
    hand = None
    for rolle, im, arm in (('blocker', blocker, BLOCKER), ('fanghand', fanghand, FANGHAND)):
        a = arm_angle(arm, target) if rolle == want else 0.0
        fig.alpha_composite(im.rotate(-math.degrees(a), resample=Image.BICUBIC, center=arm['drehpunkt']))
        if rolle == want: hand = turn(arm['hand'], arm['drehpunkt'], a)
        if gefangen and rolle == 'fanghand':
            q = turn(arm['hand'], arm['drehpunkt'], a); d = ImageDraw.Draw(fig)
            d.ellipse([q[0] - 34, q[1] - 16, q[0] + 34, q[1] + 16], fill=(17, 17, 17, 255))
    fig = fig.rotate(-math.degrees(lean * LEAN), resample=Image.BICUBIC, center=(MITTE_X, FUSS_Y))
    tilt = lambda p: p and turn(p, (MITTE_X, FUSS_Y), lean * LEAN)
    return fig, tilt(target), tilt(hand)

def checker(w, h, s=40):
    im = Image.new('RGB', (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    for y in range(0, h, s):
        for x in range(0, w, s):
            if (x // s + y // s) % 2: d.rectangle([x, y, x + s - 1, y + s - 1], fill=(236, 239, 244))
    return im

def cross(d, x, y, r, col, w=5):
    d.line([(x - r, y), (x + r, y)], fill=col, width=w); d.line([(x, y - r), (x, y + r)], fill=col, width=w)

def vorlage(nr, key, titel, text, optional, teile, lean, ziel, gefangen):
    M, TOP = 20, 300
    W, H = CW + 2 * M, CH + TOP + M
    img = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(img)
    navy, red, green, blue, grey = (16, 32, 74), (215, 38, 46), (46, 150, 50), (40, 90, 200), (110, 120, 140)
    d.text((M, 16), f'VORLAGE TORWART {nr}/10 – {titel} · torwart-{key}.png', font=font(28, True), fill=navy)
    y = 62
    for line in text:
        d.text((M, y), line, font=font(21), fill=navy); y += 30
    d.text((M, y + 4), 'Grau = Körper, Blau = Blocker, Grün = Fanghand der aktuellen Figur, so wie das Spiel sie heute bewegt.',
           font=font(18), fill=grey)
    d.text((M, y + 28), 'Nur Orientierung für Lage und Größe – Beine und Schoner nach dem Text oben bewegen.', font=font(18), fill=grey)
    d.text((M, TOP - 34), 'Leinwand (rot umrandet) = genau 1200 × 1250 px liefern, PNG mit transparentem Hintergrund:',
           font=font(21, True), fill=red)
    img.paste(checker(CW, CH), (M, TOP))
    koerper, blocker, fanghand = teile
    g, target, _ = pose((tint(koerper, (150, 160, 180), 0.55), tint(blocker, (60, 110, 230), 0.8),
                         tint(fanghand, (50, 170, 70), 0.8)), lean, ziel, gefangen)
    base = img.crop((M, TOP, M + CW, TOP + CH)).convert('RGBA'); base.alpha_composite(g)
    img.paste(base.convert('RGB'), (M, TOP)); d = ImageDraw.Draw(img)
    ox, oy = M, TOP
    d.rectangle([ox - 2, oy - 2, ox + CW + 1, oy + CH + 1], outline=red, width=3)
    for yy in range(oy, oy + CH, 24): d.line([(ox + MITTE_X, yy), (ox + MITTE_X, yy + 12)], fill=navy, width=2)
    d.text((ox + MITTE_X + 10, oy + 8), 'Mitte der Figur', font=font(20), fill=navy)
    d.line([(ox, oy + HELM_Y), (ox + CW, oy + HELM_Y)], fill=grey, width=2)
    d.text((ox + 20, oy + HELM_Y + 6), 'Oberkante Helm in Grundstellung', font=font(20), fill=grey)
    d.line([(ox, oy + FUSS_Y), (ox + CW, oy + FUSS_Y)], fill=(29, 63, 143), width=4)
    d.text((ox + 20, oy + FUSS_Y + 6), 'Fußlinie: Schoner/Kufen stehen hier – in jeder Pose', font=font(20, True), fill=(29, 63, 143))
    for arm, col in ((BLOCKER, blue), (FANGHAND, green)):
        cx, cy = turn(arm['drehpunkt'], (MITTE_X, FUSS_Y), lean * LEAN)
        d.ellipse([ox + cx - 12, oy + cy - 12, ox + cx + 12, oy + cy + 12], outline=col, width=4)
    d.text((ox + 20, oy + 440), 'Kreise = Schultern\n(Drehpunkte der Arme)', font=font(18, True), fill=grey)
    if target and not gefangen:
        tx, ty = target
        cross(d, ox + tx, oy + ty, 26, red)
        d.ellipse([ox + tx - 34, oy + ty - 16, ox + tx + 34, oy + ty + 16], outline=red, width=3)
        lx = ox + tx - 260 if tx > CW / 2 else ox + tx + 40
        d.text((lx, oy + ty - 62), 'Puck: hierhin greift er', font=font(21, True), fill=red)
    if optional:
        d.text((ox + CW - 160, oy + 8), 'OPTIONAL', font=font(26, True), fill=red)
    img.save(os.path.join(HERE, f'vorlage-torwart-{nr}-{key}.png'), optimize=True)

def main():
    teile = [Image.open(os.path.join(FIG, n)).convert('RGBA') for n in ('koerper.png', 'blocker.png', 'fanghand.png')]
    assert all(t.size == (CW, CH) for t in teile)
    os.makedirs(os.path.join(HERE, 'referenz', 'teile'), exist_ok=True)
    for n in ('koerper.png', 'blocker.png', 'fanghand.png'):   # die Einzelteile unverändert dazu
        shutil.copyfile(os.path.join(FIG, n), os.path.join(HERE, 'referenz', 'teile', f'torwart-{n}'))
    thumbs = []
    for nr, key, titel, lean, ziel, gefangen, text, optional in POSEN:
        ref, _, _ = pose(teile, lean, ziel, gefangen)
        ref.save(os.path.join(HERE, 'referenz', f'torwart-{nr}-{key}.png'), optimize=True)
        vorlage(nr, key, titel, text, optional, teile, lean, ziel, gefangen)
        thumbs.append((nr, titel, ref))
    tw, th, sc = 300, 360, 0.25
    sheet = Image.new('RGB', (tw * 5, th * 2 + 70), (234, 238, 245)); d = ImageDraw.Draw(sheet)
    d.text((20, 18), 'TORWART – 9 Posen + 1 optional, Leinwand 1200 × 1250, von vorn, links/rechts aus Sicht des Schützen',
           font=font(22, True), fill=(16, 32, 74))
    for i, (nr, titel, ref) in enumerate(thumbs):
        x, y = (i % 5) * tw, 70 + (i // 5) * th
        t = ref.resize((int(CW * sc), int(CH * sc)), Image.LANCZOS)
        sheet.paste(t, (x, y), t)
        fy = y + int(FUSS_Y * sc); d.line([(x + 10, fy), (x + tw - 10, fy)], fill=(29, 63, 143), width=2)
        d.text((x + 12, y + th - 40), f'{nr}  {titel}', font=font(18, True), fill=(16, 32, 74))
    sheet.save(os.path.join(HERE, 'uebersicht-torwart.png'), optimize=True)
    print('fertig:', len(thumbs), 'Posen')

if __name__ == '__main__':
    main()
