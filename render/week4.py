"""Week of 21 Dec 2026 (cloud weekly run, 20 Dec).
Data 6-18 Dec: city-local reels at 7:30 PM = 130-299 views; the one noon reel (Wed 16, Bengaluru) = 31 views;
non-local posts 27-65. Gujarati Amdavad ghee reel (18 Dec): 130 views, 4.7 s avg watch, 1 share.
So: all posts 7:30 PM, every reel city-local (2 Bengaluru seeds reels in the trial's last week, 1 Amdavad
ghee reel), 1 save-worthy ghee carousel, Marathi Mumbai reel moved to Sun 27. Music only (no voiceover)."""
import sys, math, subprocess, shutil
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw
from brve import Canvas, GHEE as G, SEEDS as S, M, W, H, hexa, font, img
from week2 import RW, RH, FPS, T, wipe, seg, eo, eb, cut, kb_photo
from blr_v3 import logo, pin_pill, KN, song, Y, GR, INK
from blr_week3 import finish, jar
from week3 import GJ, stat_slide

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'media' / '2026-12'
CREAM = '#F5EFE3'


def search_pill(c, term, y, a):
    if a <= .01: return
    c.rr(120, y, 820, 130, 65, fill='#FFFFFF', outline=GR, alpha=a)
    logo(c, 195, y + 65, 90 * a)
    T(c, term, y + 85, 50, INK, kind='m', weight=800, x=575, a=a)


def tick(c, x, y, color, a=1.0):
    if a <= .01: return
    d = ImageDraw.Draw(c.im)
    d.line([(x, y - 12), (x + 12, y), (x + 34, y - 26)], fill=hexa(color, a), width=7, joint='curve')


# ------------------------------------------------------------------ reel A: Amdavad, 4 winter dishes that need ghee (Mon 21)
DISHES = [('બાજરીનો રોટલો', 'Bajra rotlo'), ('ખીચડી', 'Khichdi'), ('થેપલા', 'Thepla'), ('અડદિયા', 'Adadiya')]


def reel_dishes(t):
    if t < 2.4:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        GJ(c, 'આપણું અમદાવાદ', 400, 64, G['main'], s=k)
        GJ(c, 'આ 4 વાનગી', 590, 130, G['main'], s=k)
        GJ(c, 'ઘી વગર અધૂરી!', 760, 120, GR, s=k)
        T(c, '4 winter dishes that need ghee', 880, 48, INK, kind='m', weight=800, s=k)
        jar(c, 'ghee-500-cutout.webp', 540, 1300, 460, rot=-4 + 2 * math.sin(t * 3))
        wipe(c, t, 2.15, G['main'])
    elif t < 6.6:
        i = min(3, int((t - 2.4) / 1.05)); t0 = 2.4 + i * 1.05
        c = Canvas(G['main'] if i % 2 == 0 else '#0B4A41', RW, RH)
        p = eb(seg(t, t0, t0 + .3))
        T(c, f'{i + 1}', 470, 200, G['accent'], s=p)
        GJ(c, DISHES[i][0], 720, 120 if len(DISHES[i][0]) < 9 else 100, CREAM, s=p)
        T(c, DISHES[i][1], 830, 56, G['light'], kind='m', weight=800, a=eo(seg(t, t0 + .1, t0 + .35)))
        T(c, '+ a spoon of A2 Gir cow ghee', 920, 42, CREAM, kind='m', weight=700, a=eo(seg(t, t0 + .15, t0 + .4)))
        jar(c, 'ghee-500-cutout.webp', 540, 1330 + 6 * math.sin(t * 2), 460, rot=-3 + i * 2)
        for j in range(4):  # progress dots
            c.circle(540 - 60 + j * 40, 1520, 10, G['light'] if j <= i else '#3E7D72')
        wipe(c, t, 6.35, Y)
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 6.6, 6.9))
        GJ(c, 'હવે Blinkit પર', 450, 100, G['main'], a=a)
        T(c, 'On Blinkit in Ahmedabad', 560, 60, INK, a=a)
        search_pill(c, 'brve ghee', 660, eo(seg(t, 6.8, 7.1)))
        jar(c, 'ghee-500-cutout.webp', 540, 1110, 400 * eo(seg(t, 6.9, 7.3)), rot=-3)
        b = eo(seg(t, 7.2, 7.5))
        T(c, 'Send this to your Amdavadi friend', 1370, 46, G['main'], kind='m', weight=800, a=b)
        T(c, 'Rest of India: bybrve.com · free delivery · COD', 1460, 34, INK, kind='m', weight=700, a=b)
    return finish(c.im.convert('RGB'), t)


# ------------------------------------------------------------------ reel B: Bengaluru desk-drawer snack (Tue 22)
def blinkit_end(c, t, t0, line):
    a = eo(seg(t, t0, t0 + .3))
    KN(c, 'ಈಗ Blinkit ನಲ್ಲಿ', 450, 96, S['main'], a=a)
    T(c, 'Now on Blinkit, Bengaluru', 560, 60, INK, a=a)
    search_pill(c, 'roasted pumpkin seeds', 660, eo(seg(t, t0 + .2, t0 + .5)))
    jar(c, 'seeds-roasted-cutout.webp', 540, 1110, 380 * eo(seg(t, t0 + .3, t0 + .7)), rot=-4)
    b = eo(seg(t, t0 + .6, t0 + .9))
    T(c, line, 1370, 50, S['main'], kind='m', weight=800, a=b)
    pin_pill(c, 'BENGALURU · select areas', 540, 1430, S['main'], Y, 32, a=b)


def reel_desk(t):
    if t < 2.3:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        KN(c, 'ನಮ್ಮ ಬೆಂಗಳೂರು', 420, 80, S['main'], s=k)
        T(c, 'Desk drawer', 620, 130, INK, s=k)
        T(c, 'snack, sorted.', 760, 130, GR, s=k)
        jar(c, 'seeds-roasted-cutout.webp', 540, 1260, 520, rot=-5 + 2 * math.sin(t * 3))
        wipe(c, t, 2.05, S['main'])
    elif t < 4.6:
        c = Canvas(S['main'], RW, RH)
        T(c, '4 PM meeting slump?', 400, 72, S['accent'], s=eb(seg(t, 2.3, 2.65)))
        kb_photo(c, 'review-seeds-hand.jpeg', t, 2.3, 4.6, box=(150, 480, 780, 820), keep_top=.82, fy=.4)
        T(c, 'Sakkath crunchy.', 1440, 100, Y, s=eb(seg(t, 2.6, 3.0)))
        wipe(c, t, 4.35, S['bg'])
    elif t < 6.7:
        c = Canvas(S['bg'], RW, RH)
        jar(c, 'seeds-roasted-cutout.webp', 540, 700 + 6 * math.sin(t * 2), 560, rot=3 * math.sin(t * 1.5))
        rows = [('2 ingredients:', 'pumpkin seeds + salt'), ('Sand-roasted,', 'never fried'),
                ('9 g plant protein', 'per 30 g (typical value)')]
        for j, (a1, a2) in enumerate(rows):
            a = eo(seg(t, 4.7 + j * .3, 5.0 + j * .3)); y = 1060 + j * 160
            tick(c, 150, y - 14, S['accent'], a)
            if a > .01:
                c.text(a1, y - 20, 's', 800, 54, S['main'], x=210, alpha=a, mw=760)
                c.text(a2, y + 34, 'm', 700, 38, INK, x=210, alpha=a, mw=760)
        wipe(c, t, 6.45, Y)
    else:
        c = Canvas(Y, RW, RH)
        blinkit_end(c, t, 6.7, 'Send this to your office group')
    return finish(c.im.convert('RGB'), t)


# ------------------------------------------------------------------ reel C: Bengaluru Christmas party bowl (Fri 25)
def reel_party(t):
    if t < 2.3:
        c = Canvas(S['main'], RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .5))
        KN(c, 'ನಮ್ಮ ಬೆಂಗಳೂರು', 420, 76, Y, s=k)
        T(c, 'Christmas', 600, 150, S['accent'], s=k)
        T(c, 'party bowl?', 750, 130, S['cream'], s=k)
        T(c, 'Make it the one that’s never fried.', 860, 44, S['cream'], kind='m', weight=800, s=k)
        jar(c, 'seeds-roasted-cutout.webp', 540, 1290, 500, rot=-5 + 2 * math.sin(t * 3))
        wipe(c, t, 2.05, S['bg'])
    elif t < 5.6:
        c = Canvas(S['bg'], RW, RH)
        T(c, 'Party snack check', 360, 72, S['main'], a=eo(seg(t, 2.3, 2.6)))
        c.text('USUAL', 470, 'm', 800, 30, S['muted'], x=285, align='c', ls=3, mw=4000)
        c.text('SNACKSEED', 470, 'm', 800, 30, S['main'], x=720, align='c', ls=3, mw=4000)
        rows = [('Deep-fried', 'Sand-roasted'), ('Long label', '2 ingredients'), ('Oily fingers', 'Just crunch')]
        for j, (l, r) in enumerate(rows):
            a = eo(seg(t, 2.5 + j * .5, 2.85 + j * .5)); y = 520 + j * 190
            if a > .01:
                c.rr(90, y, 390, 160, 32, fill='#E4DDF0', alpha=a)
                c.rr(510, y, 420, 160, 32, fill=S['main'], alpha=a)
                c.text(l, y + 98, 'm', 700, 40, S['muted'], x=285, align='c', alpha=a, mw=380)
                c.text(r, y + 98, 's', 800, 46, S['accent'], x=720, align='c', alpha=a, mw=400)
        jar(c, 'seeds-roasted-cutout.webp', 540, 1330, 380 * eo(seg(t, 3.9, 4.3)), rot=4)
        wipe(c, t, 5.35, S['main'])
    elif t < 6.8:
        c = Canvas(S['main'], RW, RH)
        jar(c, 'seeds-roasted-cutout.webp', 540, 820 + 6 * math.sin(t * 2), 640)
        T(c, 'Sakkath crunchy.', 1300, 110, Y, s=eb(seg(t, 5.65, 6.0)))
        T(c, 'Pumpkin seeds + salt. That’s it.', 1410, 46, S['cream'], kind='m', weight=800, a=eo(seg(t, 5.9, 6.2)))
        wipe(c, t, 6.55, Y)
    else:
        c = Canvas(Y, RW, RH)
        blinkit_end(c, t, 6.8, 'Send this to the party host')
    return finish(c.im.convert('RGB'), t)


# ------------------------------------------------------------------ carousel: buying ghee online, 5 checks (Thu 24)
def check_slide(n, tot, tag, big, sub, body, photo=None):
    c = Canvas(G['bg']); c.frame(n, tot, G)
    c.pill(tag, M, 150, G['main'], '#FFFFFF', size=22)
    c.text(big, 380, 's', 800, 120, G['main'], lh=124)
    c.text(sub, 470 if '\n' not in big else 600, 'm', 800, 38, G['ink'], mw=W - 2 * M)
    return c


def checklist():
    tot = 7; s = []
    c = Canvas(G['main']); c.frame(1, tot, G, dark=True)
    c.text('Buying ghee online?', 270, 's', 800, 92, CREAM, mw=W - 2 * M)
    c.text('Check these\n5 things first.', 470, 's', 800, 72, G['light'], lh=80)
    c.text('Save this for your next order.', 700, 'm', 600, 34, CREAM, alpha=.85, mw=440, lh=46)
    c.photo('ghee-open-jar.webp', 600, 350, 392, 500, 36, fx=.5)
    c.rr(M, 900, W - 2 * M, 250, 36, fill='#0B4A41')
    for i, k in enumerate(['1  Whose milk', '2  How it’s made', '3  A lab number', '4  The jar', '5  Price per spoon']):
        cx = M + 40 + (i % 2) * 460; cy = 968 + (i // 2) * 70
        c.text(k, cy, 'm', 700, 32, CREAM, x=cx)
    s.append(c)

    # 2 - whose milk
    c = Canvas(G['bg']); c.frame(2, tot, G)
    c.pill('CHECK 1 · WHOSE MILK', M, 150, G['main'], '#FFFFFF', size=22)
    c.text('A2 Gir cow', 400, 's', 800, 130, G['main'])
    c.text('The label should name the cow and the milk, not just say “desi”.', 490, 'm', 700, 38, G['ink'], lh=52, mw=W - 2 * M)
    c.photo('ghee-500-cutout.webp', 250, 620, 580, 520, 36, bg=G['card'], contain=True)
    c.text('Ours: ghee from A2 Gir cow milk.', 1200, 'm', 800, 30, G['main'], x=W // 2, align='c')
    s.append(c)

    # 3 - how it's made
    c = Canvas(G['bg']); c.frame(3, tot, G)
    c.pill('CHECK 2 · HOW IT’S MADE', M, 150, G['main'], '#FFFFFF', size=22)
    c.text('Bilona', 390, 's', 800, 150, G['main'])
    c.text('Curd first, churned, then slow-cooked.', 470, 'm', 700, 38, G['ink'], mw=W - 2 * M)
    steps = ['Milk', 'Curd', 'Churned', 'Makkhan', 'Slow fire']
    for i, st in enumerate(steps):
        x = M + i * 185
        c.circle(x + 70, 610, 58, G['main'] if i < 4 else G['accent'])
        c.text(str(i + 1), 628, 's', 800, 52, CREAM, x=x + 70, align='c')
        c.text(st, 712, 'm', 800, 26, G['ink'], x=x + 70, align='c', mw=4000)
    c.rr(M, 790, W - 2 * M, 380, 36, fill=G['card'], outline=G['line'])
    c.text('25–30 L', 950, 's', 800, 130, G['accent'], x=W // 2, align='c')
    c.text('of A2 Gir cow milk for every 1 litre of ghee', 1040, 'm', 700, 34, G['ink'], x=W // 2, align='c', mw=800)
    c.text('That’s why real Bilona ghee costs more.', 1110, 'm', 600, 30, G['muted'], x=W // 2, align='c', mw=800)
    s.append(c)

    # 4 - lab number
    c = Canvas(G['bg']); c.frame(4, tot, G)
    c.pill('CHECK 3 · A LAB NUMBER', M, 150, G['main'], '#FFFFFF', size=22)
    c.text('“Pure” is a word.\nA lab report is proof.', 330, 's', 800, 76, G['main'], lh=86)
    rows = [('99.90%', 'Milk fat', 'FSSAI minimum: 99.5%'), ('Negative', 'Baudouin test', 'The lab check for vanaspati'),
            ('Absent', 'Added colour', 'The golden colour is not added')]
    for i, (v, k, w) in enumerate(rows):
        y = 500 + i * 220
        c.rr(M, y, W - 2 * M, 190, 32, fill=G['card'], outline=G['line'])
        c.text(v, y + 118, 's', 800, 72, G['main'], x=M + 40)
        c.text(k, y + 82, 'm', 800, 32, G['ink'], x=W - M - 40, align='r')
        c.text(w, y + 130, 'm', 600, 26, G['muted'], x=W - M - 40, align='r')
    c.text('NABL-accredited lab · Report S/3749/2026/A · Sep 2026', 1185, 'm', 600, 24, G['muted'], x=W // 2, align='c')
    s.append(c)

    # 5 - the jar
    c = Canvas(G['bg']); c.frame(5, tot, G)
    c.pill('CHECK 4 · THE JAR', M, 150, G['main'], '#FFFFFF', size=22)
    c.text('See it before\nyou open it.', 330, 's', 800, 96, G['main'], lh=104)
    c.text('A glass jar shows you the colour and grain of the ghee inside.', 510, 'm', 700, 36, G['ink'], lh=50, mw=W - 2 * M)
    c.photo('ghee-thali.webp', M, 640, W - 2 * M, 500, 36, fy=.55)
    s.append(c)

    # 6 - price per spoon
    c = Canvas(G['bg']); c.frame(6, tot, G)
    c.pill('CHECK 5 · PRICE PER SPOON', M, 150, G['main'], '#FFFFFF', size=22)
    c.text('₹999 ÷ 90', 400, 's', 800, 130, G['main'])
    c.text('A 500 ml jar holds about 90 teaspoons.', 480, 'm', 700, 38, G['ink'], mw=W - 2 * M)
    c.rr(M, 580, W - 2 * M, 470, 36, fill=G['main'])
    c.text('about', 690, 'm', 800, 40, CREAM, x=W // 2, align='c', alpha=.85)
    c.text('₹11', 870, 's', 800, 200, G['light'], x=W // 2, align='c')
    c.text('a teaspoon, on your roti, dal or khichdi', 960, 'm', 700, 36, CREAM, x=W // 2, align='c', mw=820)
    c.text('Compare the spoon, not just the jar.', 1140, 'm', 800, 34, G['ink'], x=W // 2, align='c')
    s.append(c)

    # 7 - CTA
    c = Canvas(G['main']); c.frame(7, tot, G, dark=True)
    c.text('Tested,\nnot promised.', 270, 's', 800, 110, CREAM, lh=118)
    c.text('Ghrita A2 Gir Cow Bilona Ghee', 475, 'm', 700, 36, G['light'])
    cut(c, 'ghee-500-cutout.webp', W // 2, 760, 520)
    c.rr(M, 1030, W - 2 * M, 150, 36, fill=CREAM)
    c.text('500 ml  ₹999   ·   1 L  ₹1,999', 1100, 's', 800, 50, G['main'], x=W // 2, align='c')
    c.text('Free delivery across India · COD · link in bio', 1150, 'm', 700, 28, G['ink'], x=W // 2, align='c')
    c.text('Ahmedabad: on Blinkit, search “brve ghee”', 1268, 'm', 600, 24, CREAM, x=W - M, align='r', alpha=.8)
    s.append(c)
    for i, c in enumerate(s, 1):
        c.save(OUT / 'ghee-buy-online-checklist' / f'{i:02d}.jpg')


REELS = {'ghee-amdavad-4-dishes-reel': (reel_dishes, 10.0, dict(bpm=104, key=4, seed=81)),
         'seeds-blr-desk-reel': (reel_desk, 10.0, dict(bpm=112, key=2, seed=91)),
         'seeds-blr-party-bowl-reel': (reel_party, 10.0, dict(bpm=116, key=7, seed=101))}
STILLS = [0.0, 1.5, 3.0, 4.2, 5.6, 6.2, 8.0, 9.8]


def render(slug):
    fn, dur, mus = REELS[slug]
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(dur * FPS)):
        fn(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'song.wav'; song(wav, dur, **mus)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '16M', '-bufsize', '32M', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out); return out


if __name__ == '__main__':
    arg = sys.argv[1:]
    if arg == ['carousel']:
        checklist()
        ims = [Image.open(OUT / 'ghee-buy-online-checklist' / f'{i:02d}.jpg').resize((432, 540)) for i in range(1, 8)]
        sh = Image.new('RGB', (432 * 4, 540 * 2), 'white'); [sh.paste(im, ((i % 4) * 432, (i // 4) * 540)) for i, im in enumerate(ims)]
        sh.save('/tmp/claude-0/checklist.jpg', quality=88)
    elif arg == ['frames']:
        for slug, (fn, _, _) in REELS.items():
            ims = [fn(x).resize((270, 480)) for x in STILLS]
            sh = Image.new('RGB', (270 * len(ims), 480), 'white'); [sh.paste(im, (i * 270, 0)) for i, im in enumerate(ims)]
            d = ImageDraw.Draw(sh)
            for i in range(len(ims)):
                d.line([(i * 270, 250 / 4), (i * 270 + 270, 250 / 4)], fill='red'); d.line([(i * 270, 1550 / 4), (i * 270 + 270, 1550 / 4)], fill='red')
                d.line([(i * 270 + 240, 0), (i * 270 + 240, 480)], fill='blue')
            sh.save(f'/tmp/claude-0/{slug}.jpg', quality=88)
    else:
        for s in (arg or REELS): print(render(s))
