"""Reel: SnackSeed 'The 4 PM swap' (13.5 s, 1080x1920, 30 fps). Approved style 30 Nov 2026."""
import subprocess, sys, shutil, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw
from brve import Canvas, img, hexa

W, H, FPS, DUR = 1080, 1920, 30, 13.5
P = dict(purple='#3B2466', lime='#8DC63F', lilac='#F2EEF7', ink='#21163A', muted='#5D5370', cream='#F7F3EC')
OUT = Path(__file__).resolve().parent.parent / 'media' / '2026-12' / 'seeds-4pm-reel.mp4'

cl = lambda v: max(0.0, min(1.0, v))
seg = lambda t, a, b: cl((t - a) / (b - a))
eo = lambda v: 1 - (1 - v) ** 3
def eb(v):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (v - 1) ** 3 + c1 * (v - 1) ** 2


def T(c, t, y, size, color, kind='s', weight=800, a=1.0, s=1.0):
    if a <= 0.01 or s <= 0.01:
        return
    c.text(t, y, kind, weight, max(1, int(round(size * s))), color, x=W // 2, align='c', alpha=a, mw=4000)


def circle_jar(c, cx, cy, r, scale):
    rr = int(r * scale)
    if rr < 4:
        return
    jar = img('seeds-roasted-cutout.webp').resize((2 * rr, 2 * rr), Image.LANCZOS)
    tile = Image.new('RGBA', (2 * rr, 2 * rr), (255, 255, 255, 255)); tile.alpha_composite(jar)
    mask = Image.new('L', (2 * rr, 2 * rr), 0); ImageDraw.Draw(mask).ellipse([0, 0, 2 * rr - 1, 2 * rr - 1], fill=255)
    c.im.paste(tile, (int(cx - rr), int(cy - rr)), mask)


def frame(t):
    if t < 2.3:
        c = Canvas(P['purple'], W, H)
        a = eo(seg(t, 0, .35)); T(c, '4 PM.', 760, 280, P['lime'], a=a, s=1.25 - .25 * a)
        b = eo(seg(t, .55, .95)); T(c, 'Haath phir se', 960 + 40 * (1 - b), 100, P['cream'], a=b)
        d = eo(seg(t, .75, 1.15)); T(c, 'biscuit ki taraf?', 1080 + 40 * (1 - d), 100, P['cream'], a=d)
        c.logo(0, 1640, 150, dark=True, alpha=.9, center=True)
        if t > 2.0:
            w = eo(seg(t, 2.0, 2.3)); ImageDraw.Draw(c.im).rectangle([W * (1 - w), 0, W, H], fill=hexa(P['lime']))
    elif t < 4.6:
        c = Canvas(P['lime'], W, H)
        a = eo(seg(t, 2.35, 2.7)); T(c, 'Swap it.', 520, 170, P['purple'], a=a, s=.9 + .1 * a)
        b = eb(seg(t, 2.5, 3.1)); fl = math.sin((t - 2.5) * 2.2) * 12
        circle_jar(c, 540, 1060 + fl, 400, b)
        d = eo(seg(t, 3.2, 3.6)); T(c, 'SnackSeed roasted pumpkin seeds', 1580, 46, P['purple'], kind='m', a=d)
    elif t < 7.0:
        c = Canvas(P['purple'], W, H)
        z = 1.05 + .08 * seg(t, 4.6, 7.0)
        c.photo('review-seeds-hand.jpeg', 90, 260, 900, 1240, 48, zoom=z, keep_top=.82)
        g = Image.new('RGBA', (900, 450), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for yy in range(450):
            gd.line([(0, yy), (900, yy)], fill=(33, 22, 58, int(235 * yy / 450)))
        mask = Image.new('L', (900, 1240), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, 899, 1239], 48, fill=255)
        layer = Image.new('RGBA', (900, 1240), (0, 0, 0, 0)); layer.alpha_composite(g, (0, 790))
        c.im.paste(Image.alpha_composite(c.im.crop((90, 260, 990, 1500)), layer), (90, 260), mask)
        a = eo(seg(t, 4.75, 5.15)); T(c, 'Slow-roasted.', 1340 + 30 * (1 - a), 96, P['cream'], a=a)
        b = eo(seg(t, 5.1, 5.5)); T(c, 'Never fried.', 1450 + 30 * (1 - b), 96, P['lime'], a=b)
        T(c, 'A real customer’s jar', 1610, 30, P['cream'], kind='m', weight=600, a=.7 * b)
    elif t < 9.6:
        c = Canvas(P['lilac'], W, H)
        T(c, 'In one 30 g handful', 620, 48, P['muted'], kind='m', weight=700, a=eo(seg(t, 7.0, 7.3)))
        n = round(9 * eo(seg(t, 7.1, 7.9))); T(c, f'{n} g', 1040, 420, P['purple'])
        b = eo(seg(t, 7.8, 8.2)); T(c, 'plant protein', 1220 + 30 * (1 - b), 110, P['ink'], a=b)
        T(c, 'Typical value per 30 g serve · bybrve.com/snackseed-nutrition', 1400, 28, P['muted'], kind='m', weight=600, a=b)
        c.logo(0, 1640, 150, alpha=.9, center=True)
    elif t < 11.3:
        c = Canvas(P['purple'], W, H)
        T(c, 'Just 2 ingredients.', 640, 96, P['cream'], a=eo(seg(t, 9.6, 9.9)))
        T(c, 'Pumpkin seeds', 900, 112, P['lime'], s=eb(seg(t, 9.9, 10.35)))
        T(c, '+ salt', 1050, 112, P['lime'], s=eb(seg(t, 10.25, 10.7)))
        T(c, 'No artificial colour, flavour or preservatives', 1250, 36, P['cream'], kind='m', weight=600, a=.85 * eo(seg(t, 10.6, 10.95)))
        c.logo(0, 1640, 150, dark=True, alpha=.9, center=True)
    else:
        c = Canvas(P['lilac'], W, H)
        a = eo(seg(t, 11.3, 11.7))
        if a > .01:
            jar = img('seeds-roasted-cutout.webp').resize((700, 700), Image.LANCZOS)
            tile = Image.new('RGBA', (700, 700), (255, 255, 255, 255)); tile.alpha_composite(jar)
            tile.putalpha(Image.new('L', (700, 700), int(255 * a)))
            mask = Image.new('L', (700, 700), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, 699, 699], 48, fill=int(255 * a))
            c.im.paste(tile, (190, int(330 + 30 * (1 - a))), mask)
        b = eo(seg(t, 11.6, 11.95)); T(c, 'SnackSeed by Brve', 1150, 92, P['ink'], a=b)
        T(c, 'Roasted Pumpkin Seeds · 250 g · ₹449', 1230, 40, P['purple'], kind='m', weight=700, a=b)
        d = eo(seg(t, 11.9, 12.3))
        if d > .01:
            c.rr(540 - 160, 1300, 320, 92, 46, fill=P['purple'], alpha=d)
            T(c, 'BYBRVE.COM', 1360, 40, '#FFFFFF', kind='m', a=d)
        T(c, 'Free delivery across India · Cash on Delivery', 1460, 34, P['muted'], kind='m', weight=600, a=d)
        c.logo(0, 1640, 150, alpha=.9 * d, center=True)
    return c.im.convert('RGB')


if __name__ == '__main__':
    tmp = Path('/tmp/reel_frames'); shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir()
    n = int(DUR * FPS)
    for i in range(n):
        frame(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    part = OUT.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'),
                    '-f', 'lavfi', '-t', str(DUR), '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(OUT)
    print(OUT)
