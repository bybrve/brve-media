"""Week 2 (8–13 Dec 2026): 1 carousel + 3 reels (with in-file licence-free music).
Learning from week 1: reels reached 2-4x more people than carousels, but average watch was 3.4 s of 13.5 s.
So: reels are ~10 s, the hook is fully on screen from frame 0, first cut by 2 s, one clear ending action."""
import subprocess, sys, shutil, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw
from brve import Canvas, GHEE as G, SEEDS as S, M, W, H, img, hexa
from music import make_bed

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'media' / '2026-12'
RW, RH, FPS = 1080, 1920, 30
GOLD = '#F2B705'

cl = lambda v: max(0.0, min(1.0, v))
seg = lambda t, a, b: cl((t - a) / (b - a))
eo = lambda v: 1 - (1 - v) ** 3


def eb(v):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (v - 1) ** 3 + c1 * (v - 1) ** 2


def cut(c, name, cx, cy, h, a=1.0):
    """Paste a transparent product cutout centred at (cx, cy), height h."""
    if a <= .01 or h < 4:
        return
    src = img(name)
    w = int(h * src.width / src.height)
    im = src.resize((w, int(h)), Image.LANCZOS)
    if a < 1:
        im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    c.im.alpha_composite(im, (int(cx - w / 2), int(cy - h / 2)))


# ---------------------------------------------------------------- carousel
def seeds_which():
    s = []
    jars = [('seeds-roasted-cutout.webp', 'Roasted'), ('seeds-raw-cutout.png', 'Raw'), ('seeds-sunflower-cutout.webp', 'Caramel')]

    c = Canvas(S['main']); c.frame(1, 6, S, dark=True)
    c.text('Which SnackSeed\njar is yours?', 250, 's', 800, 100, S['cream'], lh=108)
    c.text('Salty, sweet or cook-it-yourself. 3 jars, 3 moods.', 480, 'm', 600, 34, S['cream'], lh=46, alpha=.8)
    c.rr(M, 560, W - 2 * M, 600, 36, fill=S['bg'])
    for i, (n, lab) in enumerate(jars):
        cx = M + 150 + i * 302
        cut(c, n, cx, 865, 420)
        c.text(lab, 1135, 'm', 800, 30, S['main'], x=cx, align='c')
    c.pill('SAVE THIS BEFORE YOU ORDER', M + 28, 588, S['accent'], S['dark2'], size=22)
    s.append(c)

    def product(n, tot, name, title, tag, points, use, price):
        c = Canvas(S['bg']); c.frame(n, tot, S)
        c.pill(tag, M, 150, S['main'], '#FFFFFF', size=22)
        c.text(title, 320, 's', 800, 84, S['ink'], lh=90)
        c.rr(M, 500, 380, 560, 32, fill=S['card'], outline=S['line'])
        cut(c, name, M + 190, 780, 520)
        tx = M + 420; tw = W - M - tx
        y = 560
        for p in points:
            c.check('', tx, y + 12, S['accent'])
            y2 = c.text(p, y + 12, 'm', 600, 31, S['ink'], x=tx + 46, mw=tw - 46, lh=42)
            y = y2 + 78
        from brve import font
        nl = len(c.wrap(use, font('m', 700, 28), tw - 56))
        bh = 56 + nl * 38
        c.rr(tx, 1060 - bh, tw, bh, 24, fill=S['main'])
        c.text(use, 1060 - bh + 58, 'm', 700, 28, S['accent'], x=tx + 28, mw=tw - 56, lh=38)
        c.text(price, 1150, 's', 800, 56, S['main'])
        return c

    s.append(product(2, 6, 'seeds-roasted-cutout.webp', 'Roasted & Salted\nPumpkin Seeds', 'SALTY · CRUNCHY',
                     ['Just 2 ingredients: pumpkin seeds + salt', 'Sand-roasted, never fried', '9 g protein per 30 g handful (typical value)'],
                     'FOR: the 4 PM snack, salads, poha', '250 g  ₹449'))
    s.append(product(3, 6, 'seeds-raw-cutout.png', 'Raw\nPumpkin Seeds', 'UNROASTED · UNSALTED',
                     ['Not roasted, no salt added', 'Season and roast them your way', 'Add them to your own recipes'],
                     'FOR: home cooks who like to make it their way', '250 g  ₹299'))
    s.append(product(4, 6, 'seeds-sunflower-cutout.webp', 'Caramel\nSunflower Seeds', 'SWEET · CRUNCHY',
                     ['Sunflower kernels in a light golden caramel glaze', 'Crunchy, never sticky', 'A sweet bite you can keep on the shelf'],
                     'FOR: the after-dinner sweet craving', '250 g  ₹499'))

    c = Canvas(S['bg']); c.frame(5, 6, S)
    c.text('Pick in\n5 seconds.', 250, 's', 800, 100, S['ink'], lh=108)
    rows = [('You want a salty snack', 'with 9 g protein a handful', 'Roasted pumpkin', 'seeds-roasted-cutout.webp'),
            ('You like to cook', 'and season it yourself', 'Raw pumpkin', 'seeds-raw-cutout.png'),
            ('You have a', 'sweet tooth', 'Caramel sunflower', 'seeds-sunflower-cutout.webp')]
    for i, (a, b, pick, n) in enumerate(rows):
        y = 470 + i * 220
        c.rr(M, y, W - 2 * M, 196, 28, fill=S['card'], outline=S['line'])
        c.text(a, y + 68, 'm', 600, 30, S['muted'], x=M + 32)
        c.text(b, y + 108, 'm', 600, 30, S['muted'], x=M + 32)
        c.text('→', y + 160, 'm', 800, 38, S['accent'], x=M + 32)
        c.text(pick, y + 160, 's', 800, 40, S['main'], x=M + 84)
        cut(c, n, W - M - 90, y + 98, 176)
    s.append(c)

    c = Canvas(S['main']); c.frame(6, 6, S, dark=True)
    c.text('Can’t choose?\nStack them.', 250, 's', 800, 100, S['cream'], lh=108)
    rows = [('Roasted pumpkin seeds, 2 jars', '₹749'), ('Roasted pumpkin seeds, 3 jars', '₹1,099'),
            ('Ghee 500 ml + roasted seeds combo', '₹1,299')]
    for i, (k, v) in enumerate(rows):
        y = 520 + i * 120
        c.rr(M, y + 40, W - 2 * M, 2, 0, fill=S['cream'], alpha=.2)
        c.text(k, y, 'm', 600, 32, S['cream'], alpha=.9, mw=640)
        c.text(v, y + 4, 's', 800, 48, S['accent'], x=W - M, align='r')
    c.check('Free delivery across India', M, 940, S['accent'], 30, tc=S['cream'])
    c.check('Cash on Delivery available', M, 1000, S['accent'], 30, tc=S['cream'])
    c.text('Send this to your snack partner.', 1110, 'm', 700, 32, S['cream'], alpha=.85)
    c.pill_right('SHOP AT BYBRVE.COM', S['accent'], S['dark2'], 26)
    s.append(c)
    return s


# ---------------------------------------------------------------- reels
def T(c, t, y, size, color, kind='s', weight=800, a=1.0, s=1.0, lh=None, x=RW // 2, align='c'):
    if a <= 0.01 or s <= 0.01:
        return
    from brve import font
    f0 = font(kind, weight, size)
    widest = max(f0.getlength(l) for l in t.split('\n'))
    if widest > 820:
        size = int(size * 820 / widest)
    sz = max(1, int(round(size * s)))
    c.text(t, y, kind, weight, sz, color, x=x, align=align, alpha=a, mw=820, lh=int((lh or size * 1.1) * s))


def wipe(c, t, t0, color):
    if t > t0:
        w = eo(seg(t, t0, t0 + .28)); ImageDraw.Draw(c.im).rectangle([RW * (1 - w), 0, RW, RH], fill=hexa(color))


def kb_photo(c, name, t, t0, t1, box=(90, 300, 900, 1000), keep_top=1.0, fx=.5, fy=.5):
    z = 1.04 + .08 * seg(t, t0, t1)
    x, y, w, h = box
    c.photo(name, x, y, w, h, 44, zoom=z, keep_top=keep_top, fx=fx, fy=fy)


def end_card(c, t, t0, P, jars, line1, line2, bg_pill, fg_pill, ink, muted):
    a = eo(seg(t, t0, t0 + .35))
    for (n, cx, h) in jars:
        cut(c, n, cx, 700 + 30 * (1 - a), h, a=a)
    b = eo(seg(t, t0 + .25, t0 + .6))
    T(c, line1, 1130, 60, ink, a=b)
    T(c, line2, 1210, 40, P, kind='m', weight=800, a=b)
    d = eo(seg(t, t0 + .5, t0 + .85))
    if d > .01:
        c.rr(540 - 170, 1270, 340, 92, 46, fill=bg_pill, alpha=d)
        T(c, 'BYBRVE.COM', 1330, 40, fg_pill, kind='m', a=d)
    T(c, 'Free delivery across India · Cash on Delivery', 1440, 32, muted, kind='m', weight=600, a=d)


def reel_sunflower(t):
    P = S
    if t < 2.2:
        c = Canvas(P['main'], RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        T(c, 'Meetha', 820, 230, P['accent'], s=k)
        T(c, 'khaane ka mann?', 980, 96, P['cream'], s=k)
        T(c, 'Raat ke 10 baje. Phir se.', 1120, 40, P['cream'], kind='m', weight=600, a=.75)
        wipe(c, t, 1.95, P['bg'])
    elif t < 4.4:
        c = Canvas(P['bg'], RW, RH)
        T(c, 'Try this instead.', 420, 72, P['ink'], a=eo(seg(t, 2.2, 2.5)))
        cut(c, 'seeds-sunflower-cutout.webp', 540, 900 + math.sin((t - 2.4) * 2.2) * 10, 760 * eb(seg(t, 2.3, 2.9)))
        T(c, 'SnackSeed Caramel Sunflower Seeds', 1390, 40, P['main'], kind='m', a=eo(seg(t, 2.9, 3.3)))
        wipe(c, t, 4.15, P['main'])
    elif t < 6.5:
        c = Canvas(P['main'], RW, RH)
        a = eb(seg(t, 4.45, 4.85)); T(c, 'Crunchy.', 760, 160, P['accent'], s=a)
        b = eb(seg(t, 4.9, 5.3)); T(c, 'Never sticky.', 940, 120, P['cream'], s=b)
        T(c, 'Sunflower kernels in a light\ngolden caramel glaze', 1130, 40, P['cream'], kind='m', weight=600,
          a=.85 * eo(seg(t, 5.4, 5.8)), lh=54)
        wipe(c, t, 6.25, P['bg'])
    elif t < 8.4:
        c = Canvas(P['bg'], RW, RH)
        a = eo(seg(t, 6.5, 6.85)); b = eo(seg(t, 6.9, 7.25))
        T(c, 'Sweet mood?', 460, 58, P['ink'], x=290, a=a)
        T(c, 'Salty mood?', 460, 58, P['ink'], x=730, a=b)
        cut(c, 'seeds-sunflower-cutout.webp', 290, 860, 560 * eb(seg(t, 6.6, 7.1)))
        cut(c, 'seeds-roasted-cutout.webp', 730, 860, 560 * eb(seg(t, 7.0, 7.5)))
        d = eo(seg(t, 7.5, 7.85))
        T(c, 'Caramel sunflower', 1200, 36, P['main'], kind='m', x=290, a=d)
        T(c, 'Roasted pumpkin', 1200, 36, P['main'], kind='m', x=730, a=d)
        T(c, 'Comment SWEET or SALTY', 1380, 52, P['main'], a=eo(seg(t, 7.8, 8.15)))
    else:
        c = Canvas(P['bg'], RW, RH)
        end_card(c, t, 8.4, P['main'], [('seeds-sunflower-cutout.webp', 540, 680)],
                 'Caramel Sunflower Seeds', '250 g · ₹499', P['main'], '#FFFFFF', P['ink'], P['muted'])
    return c.im.convert('RGB')


def reel_ghee(t):
    P = G; cream = '#F5EFE3'
    if t < 2.2:
        c = Canvas(P['main'], RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        T(c, 'Sardi aa gayi.', 820, 130, P['light'], s=k)
        T(c, 'Garam roti pe\nghee, please.', 1000, 96, cream, s=k, lh=106)
        wipe(c, t, 1.95, P['bg'])
    elif t < 4.5:
        c = Canvas(P['bg'], RW, RH)
        kb_photo(c, 'ghee-thali.webp', t, 2.2, 4.5, box=(90, 300, 900, 900))
        T(c, 'Ek chammach.', 1330, 104, P['main'], a=eo(seg(t, 2.4, 2.75)))
        T(c, 'Har roti.', 1450, 104, P['accent'], a=eo(seg(t, 2.8, 3.15)))
        wipe(c, t, 4.25, P['main'])
    elif t < 6.5:
        c = Canvas(P['main'], RW, RH)
        kb_photo(c, 'ghee-open-jar.webp', t, 4.5, 6.5, box=(90, 300, 900, 900), fy=.35)
        T(c, 'Danedar. Golden.', 1330, 92, cream, a=eo(seg(t, 4.65, 5.0)))
        T(c, 'Made the Bilona way.', 1440, 64, P['light'], a=eo(seg(t, 5.05, 5.4)))
        wipe(c, t, 6.25, P['bg'])
    elif t < 8.5:
        c = Canvas(P['bg'], RW, RH)
        T(c, '25–30 L', 760, 200, P['accent'], s=eb(seg(t, 6.5, 6.95)))
        T(c, 'of A2 Gir cow milk\nfor every 1 litre of ghee', 920, 52, P['ink'], kind='m', weight=700, a=eo(seg(t, 6.9, 7.25)), lh=66)
        d = eo(seg(t, 7.5, 7.85))
        if d > .01:
            c.rr(140, 1130, 800, 230, 36, fill=P['main'], alpha=d)
            T(c, 'Lab-tested', 1205, 36, cream, kind='m', weight=700, a=d * .85)
            T(c, '99.90% milk fat', 1300, 76, P['light'], a=d)
        T(c, 'NABL-accredited lab · Baudouin negative · no added colour', 1430, 28, P['muted'], kind='m', weight=600, a=d)
    else:
        c = Canvas(P['bg'], RW, RH)
        end_card(c, t, 8.5, P['main'], [('ghee-500-cutout.webp', 540, 680)],
                 'Ghrita A2 Gir Cow Bilona Ghee', '500 ml ₹999  ·  1 L ₹1,999', P['main'], '#FFFFFF', P['ink'], P['muted'])
    return c.im.convert('RGB')


def reel_combo(t):
    cream = '#F5EFE3'
    if t < 2.2:
        c = Canvas(G['bg'], RW, RH)
        ImageDraw.Draw(c.im).rectangle([0, 960, RW, RH], fill=hexa(S['main']))
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        T(c, 'Subah ghee.', 800, 132, G['main'], s=k)
        T(c, 'Shaam ko seeds.', 1220, 110, S['accent'], s=k)
        T(c, 'The daily duo', 560, 40, G['accent'], kind='m', weight=800, a=.9)
        wipe(c, t, 1.95, G['bg'])
    elif t < 4.4:
        c = Canvas(G['bg'], RW, RH)
        kb_photo(c, 'ghee-thali.webp', t, 2.2, 4.4, box=(90, 300, 900, 900))
        T(c, 'Subah:', 1320, 56, G['accent'], kind='m', weight=800, a=eo(seg(t, 2.35, 2.7)))
        T(c, 'ek chammach ghee,\ngaram roti pe.', 1420, 76, G['main'], a=eo(seg(t, 2.5, 2.85)), lh=84)
        wipe(c, t, 4.15, S['main'])
    elif t < 6.5:
        c = Canvas(S['main'], RW, RH)
        kb_photo(c, 'review-seeds-hand.jpeg', t, 4.4, 6.5, box=(90, 300, 900, 900), keep_top=.82, fy=.4)
        T(c, '4 PM:', 1320, 56, S['accent'], kind='m', weight=800, a=eo(seg(t, 4.55, 4.9)))
        T(c, 'a handful of roasted\npumpkin seeds.', 1420, 76, S['cream'], a=eo(seg(t, 4.7, 5.05)), lh=84)
        wipe(c, t, 6.25, G['main'])
    elif t < 8.4:
        c = Canvas(G['main'], RW, RH)
        T(c, 'Both, together', 470, 64, cream, a=eo(seg(t, 6.5, 6.8)))
        cut(c, 'ghee-500-cutout.webp', 330, 830, 520 * eb(seg(t, 6.55, 7.05)))
        cut(c, 'seeds-roasted-cutout.webp', 750, 830, 520 * eb(seg(t, 6.75, 7.25)))
        a = eo(seg(t, 7.3, 7.6))
        T(c, '₹1,448', 1180, 56, cream, kind='m', weight=700, a=.6 * a)
        if a > .01:
            c.rr(540 - 105, 1162, 210, 5, 2, fill=G['light'], alpha=a)
        T(c, '₹1,299', 1330, 150, G['light'], s=eb(seg(t, 7.5, 7.95)))
        T(c, 'You save ₹149', 1440, 48, cream, kind='m', weight=800, a=eo(seg(t, 7.8, 8.1)))
    else:
        c = Canvas(G['bg'], RW, RH)
        end_card(c, t, 8.4, G['main'], [('ghee-500-cutout.webp', 360, 600), ('seeds-roasted-cutout.webp', 720, 600)],
                 'Ghee 500 ml + Roasted Seeds', 'Combo ₹1,299  ·  save ₹149', G['main'], '#FFFFFF', G['ink'], G['muted'])
    return c.im.convert('RGB')


REELS = {
    'sunflower-sweet-reel': (reel_sunflower, 10.5, dict(bpm=96, key=2, prog='bright', seed=3)),
    'ghee-winter-roti-reel': (reel_ghee, 10.5, dict(bpm=88, key=0, prog='warm', seed=5)),
    'combo-daily-duo-reel': (reel_combo, 10.5, dict(bpm=92, key=-3, prog='bright', seed=7)),
}


def render_reel(slug):
    fn, dur, mus = REELS[slug]
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(dur * FPS)):
        fn(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'music.wav'; make_bed(wav, dur, **mus)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out)
    return out


if __name__ == '__main__':
    what = sys.argv[1:] or ['carousel', *REELS]
    if 'carousel' in what:
        for i, c in enumerate(seeds_which(), 1):
            c.save(OUT / 'seeds-which-jar' / f'{i:02d}.jpg')
    for slug in REELS:
        if slug in what:
            print(render_reel(slug))
