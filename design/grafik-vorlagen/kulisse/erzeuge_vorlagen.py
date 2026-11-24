"""Erzeugt die Vorlagen für eigene Kulissen je Gerät (Handy/Tablet, hoch/quer).

Aufruf aus dem Projektordner:
    python -I design/grafik-vorlagen/kulisse/erzeuge_vorlagen.py

Liest die heutige Kulisse (hintergrund.jpg, bande.png, tor.png) und rechnet sie so zu, wie das Spiel
sie auf dem jeweiligen Gerät zeigt. Schreibt nach design/grafik-vorlagen/kulisse/:
  vorlage-<variante>.png          heutige Kulisse abgedunkelt + Markierungen (Tor, Eislinie, Bande,
                                  Spieler, Anzeigen, Randbereiche, die nicht jedes Gerät zeigt)
  referenz/<variante>-heute.png   heutige Kulisse ohne Markierungen, als Eingabebild für die Bild-KI
  werte.json                      Bildgröße und Torposition je Variante (gehört nach config.js, CONTENT.scenes)
Die Rechnung entspricht fit() und layout() in index.html.
"""
import json, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
GAME = os.path.join(ROOT, 'prototypes', 'kohrener-hockey-shootout')
IMW, IMH = 1606, 979                                   # heutige Kulisse
GOAL = dict(left=560, right=1042, top=178, bottom=528, post=19)
ICE_TOP, BOARDS_TOP = 503, 304

# Variante: Referenz-Bildschirm (CSS-Pixel), Bildbreite der Vorlage, Bereich der logischen langen
# Seite, den die Geräte dieser Klasse abdecken (daraus die Randbereiche).
VARIANTEN = {
    'mobile-hoch': dict(screen=(390, 844), img_w=1080, spanne=(1280, 1700), name='Handy hochkant'),
    'mobile-quer': dict(screen=(844, 390), img_w=2337, spanne=(1280, 1700), name='Handy quer'),
    'tablet-hoch': dict(screen=(768, 1024), img_w=1536, spanne=(900, 1152), name='Tablet hochkant'),
    'tablet-quer': dict(screen=(1024, 768), img_w=2048, spanne=(900, 1152), name='Tablet quer'),
}

def font(size, bold=False):
    for f in (['arialbd.ttf', 'Arial Bold.ttf'] if bold else ['arial.ttf', 'Arial.ttf']):
        for d in ('C:/Windows/Fonts', '/Library/Fonts', '/usr/share/fonts/truetype/msttcorefonts'):
            p = os.path.join(d, f)
            if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def logisch(cw, ch):
    """Logische Spielgröße wie fit(): kurze Seite 720, lange Seite folgt dem Bildschirm (900..1700)."""
    if ch > cw * 1.05: return 720, round(min(1700, max(900, 720 * ch / cw)))
    return round(min(1700, max(900, 720 * cw / ch))), 720

def szene(W, H, iw, ih):
    """Skalierung und Lage eines Kulissenbilds iw x ih im Spiel (W x H), wie layout()."""
    ref_h = min(H, W * 16 / 9) if H > W else H
    s = max(W / iw, ref_h / ih)
    return s, (W - iw * s) / 2, 0.0

def heute(W, H, f):
    """Die heutige Kulisse so, wie das Spiel sie bei W x H zeigt, in f-facher Auflösung."""
    s, ox, oy = szene(W, H, IMW, IMH)
    out = Image.new('RGBA', (round(W * f), round(H * f)), (11, 26, 63, 255))
    for name in ('hintergrund.jpg', 'bande.png', 'tor.png'):
        im = Image.open(os.path.join(GAME, 'assets', name)).convert('RGBA')
        out.alpha_composite(im.resize((round(IMW * s * f), round(IMH * s * f)), Image.LANCZOS), (round(ox * f), round(oy * f)))
        if H > oy + IMH * s:                           # Eis nach unten verlängern wie drawLayer()
            n = 150; y0 = oy + IMH * s - n * s
            st = im.crop((0, IMH - n, IMW, IMH)).resize((round(IMW * s * f), round((H - y0) * f) + 1), Image.LANCZOS)
            out.alpha_composite(st, (round(ox * f), round(y0 * f)))
    return out.crop((0, 0, round(W * f), round(H * f)))

def sichtbar(W, H, iw, ih):
    """Sichtbarer Ausschnitt eines Bilds iw x ih (Bildpixel) bei Spielgröße W x H."""
    s, ox, oy = szene(W, H, iw, ih)
    return max(0, -ox / s), 0, min(iw, (W - ox) / s), min(ih, H / s)

def text(d, xy, s, f, fill=(255, 255, 255), anchor='la'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=max(2, f.size // 10), stroke_fill=(8, 20, 55))

def main():
    os.makedirs(os.path.join(HERE, 'referenz'), exist_ok=True)
    werte = {}
    for key, v in VARIANTEN.items():
        W, H = logisch(*v['screen'])
        f = v['img_w'] / W
        ref = heute(W, H, f)
        iw, ih = ref.size
        ref.convert('RGB').save(os.path.join(HERE, 'referenz', f'{key}-heute.png'))
        hoch = H > W

        # Torposition in der Vorlage: genau dort, wo das Spiel das Tor heute zeigt
        s, ox, oy = szene(W, H, IMW, IMH)
        g = {k: round(((ox if k in ('left', 'right') else oy) + GOAL[k] * s) * f) for k in ('left', 'right', 'top', 'bottom')}
        g['post'] = round(GOAL['post'] * s * f)
        ice = round((oy + ICE_TOP * s) * f); bande = round((oy + BOARDS_TOP * s) * f)
        werte[key] = dict(imageW=iw, imageH=ih, goal=g, iceTop=ice)

        bg = Image.blend(ref.convert('RGB'), Image.new('RGB', ref.size, (11, 26, 63)), 0.45).convert('RGBA')
        u = iw / 1080 if iw < ih else ih / 1080        # Schrift und Striche je Bildgröße
        F, FB, FS = font(round(30 * u)), font(round(40 * u), True), font(round(24 * u))
        lw = max(3, round(4 * u))

        # Randbereiche, die nicht jedes Gerät dieser Klasse zeigt: schraffiert
        sx0, sy0, sx1, sy1 = 0, 0, iw, ih
        for lang in range(v['spanne'][0], v['spanne'][1] + 1, 4):
            x0, y0, x1, y1 = sichtbar(*((720, lang) if hoch else (lang, 720)), iw, ih)
            sx0, sy0, sx1, sy1 = max(sx0, x0), max(sy0, y0), min(sx1, x1), min(sy1, y1)
        raender = [b for b in ((0, 0, sx0, ih), (sx1, 0, iw, ih), (0, sy1, iw, ih)) if b[2] - b[0] > 1 and b[3] - b[1] > 1]
        schraffur = Image.new('RGBA', ref.size, (255, 160, 60, 60)); sd = ImageDraw.Draw(schraffur)
        for t in range(-ih, iw + ih, round(40 * u)):
            sd.line((t, 0, t + ih, ih), fill=(255, 160, 60, 140), width=2)
        maske = Image.new('L', ref.size, 0); md = ImageDraw.Draw(maske)
        for b in raender: md.rectangle(b, fill=255)
        ov = Image.composite(schraffur, Image.new('RGBA', ref.size, (0, 0, 0, 0)), maske)
        d = ImageDraw.Draw(ov)
        if sy1 < ih - 1:
            text(d, (iw / 2, sy1 + 20 * u), 'Randbereich: nicht jedes Gerät zeigt ihn', FS, (255, 200, 140), 'ma')
            text(d, (iw / 2, sy1 + 52 * u), 'nur Eis bzw. Himmel, nichts Wichtiges', FS, (255, 200, 140), 'ma')
        if sx0 > 1:
            for cx in (sx0 / 2, (sx1 + iw) / 2):
                text(d, (cx, ih * 0.55), 'Rand', FS, (255, 200, 140), 'mm')

        # Ebenen-Grenzen
        d.line((0, bande, iw, bande), fill=(125, 194, 66, 255), width=lw)
        text(d, (16 * u, bande - 8 * u), f'Bande oben (y {bande})', FS, (190, 240, 150), 'ls')
        d.line((0, ice, iw, ice), fill=(47, 180, 233, 255), width=lw)
        text(d, (16 * u, ice + 8 * u), f'Eislinie: Bande trifft Eis (y {ice})', FS, (170, 225, 250), 'la')
        text(d, (iw / 2, bande * 0.45), 'Himmel, Skyline, Bäume', F, (230, 235, 255), 'mm')

        # Tor: zeichnet das Spiel
        p = g['post']; mx = (g['left'] + g['right']) / 2
        d.rectangle((g['left'] - p, g['top'] - p, g['right'] + p, g['bottom']), outline=(215, 38, 46, 255), width=lw * 2)
        d.rectangle((g['left'], g['top'], g['right'], g['bottom']), outline=(255, 255, 255, 200), width=max(2, lw // 2))
        text(d, (mx, g['top'] + 30 * u), 'TOR – zeichnet das Spiel', FB, (255, 255, 255), 'ma')
        text(d, (mx, g['top'] + 80 * u), 'kein Tor ins Bild malen;', FS, (255, 225, 225), 'ma')
        text(d, (mx, g['top'] + 112 * u), 'im Tor sieht man Bande und Himmel', FS, (255, 225, 225), 'ma')

        # Spieler (wie layout()) und Anzeigen (wie drawHud)
        gw = (g['right'] - g['left']) / f; gh = (g['bottom'] - g['top']) / f; gb = g['bottom'] / f
        ph = min(H - gb + gh * 0.12, H * (0.36 if hoch else 0.46)); feet = H * 0.98
        px = max(W / 2 - gw * 0.55, ph * 0.34 + 8)
        sp = tuple(round(c * f) for c in (px - ph * 0.31, feet - ph, px + ph * 0.76, feet))
        d.rounded_rectangle(sp, radius=round(20 * u), outline=(255, 211, 77, 255), width=lw)
        text(d, ((sp[0] + sp[2]) / 2, sp[1] + 20 * u), 'Spieler', F, (255, 225, 140), 'ma')
        for x0, y0, x1, y1, lab in ((18, 18, 340, 136, 'Punkte'), (W - 34 * 9 - 30, 10, W - 10, 140, 'Pucks, Ton, Pause')):
            b = tuple(round(c * f) for c in (max(0, x0), y0, x1, y1))
            d.rounded_rectangle(b, radius=round(14 * u), outline=(255, 255, 255, 200), width=max(2, lw // 2))
            text(d, ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2), lab, FS, (255, 255, 255), 'mm')

        text(d, (iw / 2, ih - 40 * u), f"{v['name']} ({key}) · {iw} × {ih} px · ganze Fläche exportieren", F, (255, 255, 255), 'ms')
        Image.alpha_composite(bg, ov).convert('RGB').save(os.path.join(HERE, f'vorlage-{key}.png'))
        print(f'{key}: {iw}x{ih}  goal {g}  iceTop {ice}')

    with open(os.path.join(HERE, 'werte.json'), 'w', encoding='utf-8') as fh:
        json.dump(werte, fh, indent=2)

if __name__ == '__main__':
    main()
