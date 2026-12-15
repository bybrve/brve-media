"""Week of 14 Dec 2026 (cloud weekly run).
Data (6-12 Dec): local-language Bengaluru reels 135-296 views vs other reels 32-59 and carousels/statics 27-42.
Avg watch ~4.4 s on 12-14 s reels. So this week: 3 reels at ~9 s (everything said by 6 s), 2 of them local
(Bengaluru Kannada seeds, Amdavad Gujarati ghee), 1 combo gift reel, and 1 save-worthy carousel (lab report decoded).
Collab evenings 15/16, 17, 19 Dec kept free."""
import sys, math, subprocess, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw
from brve import Canvas, GHEE as G, SEEDS as S, M, W, H, hexa, font, img
from week2 import RW, RH, FPS, T, wipe, seg, eo, eb, cut, kb_photo
from blr_v3 import logo, pin_pill, KN, song, Y, GR, INK
from blr_week3 import finish, jar

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'media' / '2026-12'
CREAM = '#F5EFE3'


def GJ(c, t, y, size, color, a=1.0, s=1.0, x=RW // 2):
    if a > .01: c.text(t, y, 'g', 800, max(1, int(size * s)), color, x=x, align='c', alpha=a, mw=1000)


# ------------------------------------------------------------------ carousel: lab report decoded (ghee)
def gauge(c, y, lo, hi, val, unit, lim_txt, good_lo, good_hi):
    """Horizontal scale lo..hi, green 'within limit' zone good_lo..good_hi, marker at val."""
    x0, x1 = M + 20, W - M - 20
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    d = ImageDraw.Draw(c.im)
    d.rounded_rectangle([x0, y, x1, y + 26], 13, fill=hexa(G['line']))
    d.rounded_rectangle([X(good_lo), y, X(good_hi), y + 26], 13, fill=hexa('#9CC5B5'))
    mx = X(val)
    d.polygon([(mx - 20, y - 34), (mx + 20, y - 34), (mx, y - 6)], fill=hexa(G['main']))
    c.text(f'{lo}{unit}', y + 70, 'm', 600, 26, G['muted'], x=x0)
    c.text(f'{hi}{unit}', y + 70, 'm', 600, 26, G['muted'], x=x1, align='r')
    c.text(lim_txt, y + 125, 'm', 800, 28, G['main'], x=max(x0 + 160, min(x1 - 160, (X(good_lo) + X(good_hi)) / 2)), align='c')


def stat_slide(n, tot, tag, big, label, what, scale):
    c = Canvas(G['bg']); c.frame(n, tot, G)
    c.pill(tag, M, 150, G['main'], '#FFFFFF', size=22)
    c.text(big, 420, 's', 800, 190, G['main'])
    c.text(label, 500, 'm', 800, 40, G['ink'], mw=W - 2 * M)
    c.rr(M, 580, W - 2 * M, 300, 32, fill=G['card'], outline=G['line'])
    c.text('WHAT IT MEANS', 650, 'm', 800, 22, G['accent'], x=M + 40, ls=3, mw=4000)
    c.text(what, 715, 'm', 600, 36, G['ink'], x=M + 40, mw=W - 2 * M - 80, lh=50)
    if scale: gauge(c, 1000, *scale)
    return c


def lab_decoded():
    tot = 6; s = []
    c = Canvas(G['main']); c.frame(1, tot, G, dark=True)
    c.text('Our ghee’s\nlab report,\ndecoded.', 260, 's', 800, 104, CREAM, lh=112)
    c.text('6 results in plain words. Save this for your next jar.', 640, 'm', 600, 34, CREAM, lh=46, alpha=.85, mw=470)
    c.photo('ghee-open-jar.webp', 600, 170, 392, 560, 36)
    c.rr(M, 780, W - 2 * M, 310, 36, fill='#0B4A41')
    for i, (k, v) in enumerate([('Milk fat', '99.90%'), ('Moisture', '0.10%'), ('FFA', '0.25%'),
                                ('BR at 40°C', '42.1'), ('Baudouin test', 'Negative'), ('Added colour', 'Absent')]):
        cx = M + 40 + (i % 2) * 460; cy = 858 + (i // 2) * 95
        c.text(k, cy, 'm', 600, 28, CREAM, x=cx, alpha=.75)
        c.text(v, cy, 's', 800, 40, G['light'], x=cx + 400, align='r')
    c.pill('NABL-ACCREDITED LAB · SEP 2026', M, 1112, G['accent'], '#1B1B18', size=22)
    s.append(c)
    s.append(stat_slide(2, tot, 'RESULT 1 · MILK FAT', '99.90%', 'milk fat',
                        'Almost the whole jar is milk fat. The FSSAI minimum for ghee is 99.5%.',
                        (99.0, 100.0, 99.9, '%', 'FSSAI: 99.5% or more', 99.5, 100.0)))
    s.append(stat_slide(3, tot, 'RESULT 2 · MOISTURE', '0.10%', 'moisture',
                        'Very little water left after slow cooking. The FSSAI limit is 0.5% at most.',
                        (0.0, 1.0, 0.10, '%', 'FSSAI: up to 0.5%', 0.0, 0.5)))
    s.append(stat_slide(4, tot, 'RESULT 3 · FFA', '0.25%', 'free fatty acids (FFA)',
                        'A freshness marker for fats: lower is better. The FSSAI limit is 2.0% at most.',
                        (0.0, 3.0, 0.25, '%', 'FSSAI: up to 2.0%', 0.0, 2.0)))
    c = Canvas(G['bg']); c.frame(5, tot, G)
    c.pill('RESULTS 4–6 · PURITY CHECKS', M, 150, G['main'], '#FFFFFF', size=22)
    rows = [('42.1', 'BR reading at 40°C', 'Inside the FSSAI range of 40–44.'),
            ('Negative', 'Baudouin test', 'The lab check for vanaspati.'),
            ('Absent', 'Added colour', 'The golden colour is not added.')]
    for i, (v, k, w) in enumerate(rows):
        y = 280 + i * 300
        c.rr(M, y, W - 2 * M, 260, 32, fill=G['card'], outline=G['line'])
        c.text(v, y + 120, 's', 800, 84, G['main'], x=M + 40)
        c.text(k, y + 180, 'm', 800, 32, G['ink'], x=M + 40)
        c.text(w, y + 228, 'm', 600, 28, G['muted'], x=M + 40, mw=W - 2 * M - 80)
    s.append(c)
    c = Canvas(G['main']); c.frame(6, tot, G, dark=True)
    c.text('Tested,\nnot promised.', 270, 's', 800, 110, CREAM, lh=118)
    c.text('Ghrita A2 Gir Cow Bilona Ghee', 475, 'm', 700, 36, G['light'])
    cut(c, 'ghee-500-cutout.webp', W // 2, 760, 520)
    c.rr(M, 1030, W - 2 * M, 150, 36, fill=CREAM)
    c.text('500 ml  ₹999   ·   1 L  ₹1,999', 1100, 's', 800, 50, G['main'], x=W // 2, align='c')
    c.text('Free delivery across India · COD · link in bio', 1150, 'm', 700, 28, G['ink'], x=W // 2, align='c')
    c.text('NABL-accredited lab · Report S/3749/2026/A · 4 Sep 2026', 1268, 'm', 600, 22, CREAM, x=W - M, align='r', alpha=.75)
    s.append(c)
    for i, c in enumerate(s, 1):
        c.save(OUT / 'ghee-lab-decoded' / f'{i:02d}.jpg')


# ------------------------------------------------------------------ reel A: Bengaluru, Kannada, roasted seeds (Wed 16 noon)
def reel_blr(t):
    if t < 2.2:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        logo(c, 540, 380, 190 * k)
        KN(c, 'ಸಂಜೆ ತಿಂಡಿ', 700, 150, P_['main'], s=k)
        T(c, 'Bengaluru, your 4 PM', 850, 76, INK, s=k)
        T(c, 'snack is on Blinkit', 950, 76, GR, s=k)
        jar(c, 'seeds-roasted-cutout.webp', 540, 1260, 420, rot=-5 + 2 * math.sin(t * 3))
        wipe(c, t, 1.95, P_['main'])
    elif t < 4.6:
        c = Canvas(P_['main'], RW, RH)
        kb_photo(c, 'review-seeds-hand.jpeg', t, 2.2, 4.6, box=(90, 300, 900, 900), keep_top=.82, fy=.4)
        T(c, 'Sakkath crunchy.', 1380, 110, Y, s=eb(seg(t, 2.3, 2.7)))
        T(c, 'Just pumpkin seeds + salt', 1480, 46, P_['cream'], kind='m', weight=800, a=eo(seg(t, 2.6, 2.9)))
        wipe(c, t, 4.35, P_['bg'])
    elif t < 6.6:
        c = Canvas(P_['bg'], RW, RH)
        jar(c, 'seeds-roasted-cutout.webp', 540, 760 + 8 * math.sin(t * 2), 680, rot=3 * math.sin(t * 1.5))
        T(c, 'Sand-roasted. Never fried.', 1300, 66, P_['main'], s=eb(seg(t, 4.65, 5.0)))
        T(c, '9 g plant protein per 30 g', 1400, 48, INK, kind='m', weight=800, a=eo(seg(t, 4.9, 5.2)))
        T(c, '(typical value)', 1460, 36, P_['muted'], kind='m', weight=600, a=eo(seg(t, 4.9, 5.2)))
        wipe(c, t, 6.35, Y)
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 6.6, 6.9))
        KN(c, 'ಈಗ Blinkit ನಲ್ಲಿ', 460, 96, P_['main'], a=a)
        T(c, 'Now on Blinkit', 570, 64, INK, a=a)
        d = eo(seg(t, 6.8, 7.1))
        if d > .01:
            c.rr(120, 680, 820, 130, 65, fill='#FFFFFF', outline=GR, alpha=d)
            logo(c, 195, 745, 90 * d)
            T(c, 'roasted pumpkin seeds', 765, 50, INK, kind='m', weight=800, x=575, a=d)
        jar(c, 'seeds-roasted-cutout.webp', 540, 1080, 380 * eo(seg(t, 6.9, 7.3)), rot=-4)
        b = eo(seg(t, 7.2, 7.5))
        T(c, 'Comment your area', 1390, 70, P_['main'], a=b)
        pin_pill(c, 'BENGALURU · select areas', 540, 1450, P_['main'], Y, 32, a=b)
    return finish(c.im.convert('RGB'), t)


P_ = S


# ------------------------------------------------------------------ reel B: gift for parents, combo ₹1,299 (Fri 18)
def reel_gift(t):
    if t < 2.3:
        c = Canvas(CREAM, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        T(c, 'Gift for', 560, 120, G['main'], s=k)
        T(c, 'Mummy-Papa?', 700, 120, G['main'], s=k)
        T(c, 'Make it something they use daily.', 820, 46, G['ink'], kind='m', weight=800, s=k)
        jar(c, 'ghee-500-cutout.webp', 400, 1180, 560, rot=-4)
        jar(c, 'seeds-roasted-cutout.webp', 700, 1230, 460, rot=5)
        wipe(c, t, 2.05, G['main'])
    elif t < 4.5:
        c = Canvas(G['main'], RW, RH)
        T(c, 'Morning', 360, 56, G['light'], kind='m', weight=800, a=eo(seg(t, 2.3, 2.6)))
        T(c, 'A2 Gir cow Bilona ghee', 470, 76, CREAM, s=eb(seg(t, 2.35, 2.7)))
        T(c, 'on hot roti', 560, 76, CREAM, s=eb(seg(t, 2.45, 2.8)))
        jar(c, 'ghee-500-cutout.webp', 540, 1010 + 6 * math.sin(t * 2), 620)
        T(c, 'Lab-tested: 99.90% milk fat', 1440, 46, G['light'], kind='m', weight=800, a=eo(seg(t, 2.8, 3.1)))
        wipe(c, t, 4.25, S['main'])
    elif t < 6.5:
        c = Canvas(S['main'], RW, RH)
        T(c, '4 PM', 360, 56, S['accent'], kind='m', weight=800, a=eo(seg(t, 4.5, 4.8)))
        T(c, 'Roasted pumpkin seeds', 470, 76, S['cream'], s=eb(seg(t, 4.55, 4.9)))
        T(c, 'instead of biscuits', 560, 76, S['cream'], s=eb(seg(t, 4.65, 5.0)))
        jar(c, 'seeds-roasted-cutout.webp', 540, 1010 + 6 * math.sin(t * 2), 600)
        T(c, 'Pumpkin seeds + salt. Never fried.', 1440, 46, S['accent'], kind='m', weight=800, a=eo(seg(t, 5.0, 5.3)))
        wipe(c, t, 6.25, CREAM)
    else:
        c = Canvas(CREAM, RW, RH)
        a = eo(seg(t, 6.5, 6.85))
        jar(c, 'ghee-500-cutout.webp', 400, 640 + 30 * (1 - a), 520, a=a, rot=-4)
        jar(c, 'seeds-roasted-cutout.webp', 690, 690 + 30 * (1 - a), 420, a=a, rot=5)
        b = eo(seg(t, 6.75, 7.1))
        T(c, 'The daily duo combo', 1040, 64, G['ink'], a=b)
        T(c, '₹1,299', 1190, 150, G['main'], s=eb(seg(t, 6.85, 7.25)))
        T(c, '₹1,448 separately · you save ₹149', 1280, 40, G['accent'], kind='m', weight=800, a=b)
        d = eo(seg(t, 7.2, 7.5))
        T(c, 'Free delivery across India · COD', 1370, 38, G['ink'], kind='m', weight=700, a=d)
        if d > .01:
            c.rr(540 - 190, 1420, 380, 96, 48, fill=G['main'], alpha=d)
            T(c, 'BYBRVE.COM', 1484, 42, CREAM, kind='m', a=d)
    return finish(c.im.convert('RGB'), t)


# ------------------------------------------------------------------ reel C: Amdavad, Gujarati, ghee on Blinkit (Sun 20)
def reel_amd(t):
    if t < 2.3:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        logo(c, 540, 380, 190 * k)
        GJ(c, 'આપણું અમદાવાદ,', 680, 104, G['main'], s=k)
        GJ(c, 'શિયાળો આવ્યો!', 830, 116, GR, s=k)
        T(c, 'Winter’s here, Amdavad.', 960, 64, INK, s=k)
        jar(c, 'ghee-500-cutout.webp', 540, 1280, 440, rot=-4 + 2 * math.sin(t * 3))
        wipe(c, t, 2.05, G['main'])
    elif t < 4.7:
        c = Canvas(G['main'], RW, RH)
        kb_photo(c, 'ghee-thali.webp', t, 2.3, 4.7, box=(90, 300, 900, 900))
        GJ(c, 'ગરમ રોટલી પર ઘી', 1360, 96, G['light'], s=eb(seg(t, 2.4, 2.8)))
        T(c, 'A spoon of A2 Gir cow Bilona ghee', 1470, 44, CREAM, kind='m', weight=800, a=eo(seg(t, 2.7, 3.0)))
        wipe(c, t, 4.45, CREAM)
    elif t < 6.7:
        c = Canvas(CREAM, RW, RH)
        T(c, '25–30 L', 520, 170, G['main'], s=eb(seg(t, 4.75, 5.1)))
        T(c, 'of A2 Gir cow milk for every 1 L of ghee', 640, 44, G['ink'], kind='m', weight=800, a=eo(seg(t, 4.9, 5.2)))
        T(c, '99.90%', 960, 170, G['accent'], s=eb(seg(t, 5.2, 5.55)))
        T(c, 'milk fat · lab-tested', 1070, 44, G['ink'], kind='m', weight=800, a=eo(seg(t, 5.35, 5.65)))
        T(c, 'No vanaspati · no added colour', 1260, 44, G['main'], kind='m', weight=800, a=eo(seg(t, 5.6, 5.9)))
        wipe(c, t, 6.45, Y)
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 6.7, 7.0))
        GJ(c, 'હવે Blinkit પર', 450, 100, G['main'], a=a)
        T(c, 'On Blinkit in Ahmedabad', 560, 60, INK, a=a)
        d = eo(seg(t, 6.9, 7.2))
        if d > .01:
            c.rr(120, 660, 820, 130, 65, fill='#FFFFFF', outline=GR, alpha=d)
            logo(c, 195, 725, 90 * d)
            T(c, 'brve ghee', 745, 52, INK, kind='m', weight=800, x=575, a=d)
        jar(c, 'ghee-500-cutout.webp', 540, 1080, 400 * eo(seg(t, 7.0, 7.4)), rot=-3)
        b = eo(seg(t, 7.3, 7.6))
        T(c, '500 ml ₹999', 1380, 70, G['main'], a=b)
        T(c, 'Rest of India: bybrve.com · free delivery · COD', 1470, 34, INK, kind='m', weight=700, a=b)
    return finish(c.im.convert('RGB'), t)


REELS = {'seeds-blr-4pm-reel': (reel_blr, 9.5, dict(bpm=110, key=2, seed=51)),
         'combo-gift-parents-reel': (reel_gift, 9.5, dict(bpm=100, key=7, seed=61)),
         'ghee-amdavad-winter-reel': (reel_amd, 9.5, dict(bpm=104, key=4, seed=71))}
STILLS = [0.0, 1.5, 3.5, 5.6, 7.0, 9.3]


def render(slug):
    fn, dur, mus = REELS[slug]
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(dur * FPS)):
        fn(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'song.wav'; song(wav, dur, **mus)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '16M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out); return out


if __name__ == '__main__':
    arg = sys.argv[1:]
    if arg == ['carousel']:
        lab_decoded()
    elif arg == ['frames']:
        for slug, (fn, _, _) in REELS.items():
            ims = [fn(x).resize((360, 640)) for x in STILLS]
            sh = Image.new('RGB', (360 * len(ims), 640), 'white'); [sh.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
            d = ImageDraw.Draw(sh)
            for i in range(len(ims)):  # safe-zone guides y 250..1550, x 960
                d.line([(i * 360, 250 / 3), (i * 360 + 360, 250 / 3)], fill='red'); d.line([(i * 360, 1550 / 3), (i * 360 + 360, 1550 / 3)], fill='red')
                d.line([(i * 360 + 320, 0), (i * 360 + 320, 640)], fill='blue')
            sh.save(f'/tmp/claude-0/{slug}.png')
    else:
        for s in (arg or REELS): print(render(s))
