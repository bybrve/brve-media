"""Week of 9 Dec 2026: two Bengaluru reels for the Blinkit seeds trial (Harsh: more local language, interactive, beyond basic).
A) 'Nimma area ideya?' - animated area map of the 10 Blinkit darkstore areas + real customer photo, comment-your-area.
B) 'Sanje tindi' this-or-that game with timers, winner stamp, comment-your-answers.
Realism layer: film grain, vignette, soft handheld drift, real drop shadows under the jar. Blinkit logo read from LOGO (Drive copy)."""
import sys, math, subprocess, shutil
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from PIL import Image, ImageDraw, ImageFilter
from week2 import Canvas, S as P, RW, RH, T, wipe, seg, eo, eb, OUT, FPS, kb_photo
from brve import hexa, img
from blr_v3 import logo, pin_pill, KN, song, Y, GR, INK

RNG = np.random.default_rng(7)
GRAIN = [(RNG.standard_normal((RH // 2, RW // 2)) * 9).astype(np.int16) for _ in range(6)]
yy, xx = np.mgrid[0:RH, 0:RW]
VIG = (1 - 0.28 * (((xx - RW / 2) / (RW / 2)) ** 2 + ((yy - RH / 2) / (RH / 2)) ** 2) / 2).clip(.6, 1)[..., None]


def finish(im, t):
    """Film grain + vignette + gentle handheld drift."""
    dx = int(6 * math.sin(t * 1.7)); dy = int(5 * math.sin(t * 1.3 + 1))
    im = im.transform(im.size, Image.AFFINE, (1.01, 0, dx - 5, 0, 1.01, dy - 9), resample=Image.BILINEAR)
    a = np.asarray(im).astype(np.float32) * VIG
    g = GRAIN[int(t * 12) % len(GRAIN)].repeat(2, 0).repeat(2, 1)[..., None]
    a = (a + g).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a)


def jar(c, name, cx, cy, h, a=1.0, rot=0.0):
    """Product cutout with a soft, realistic contact shadow."""
    if a <= .01 or h < 8: return
    src = img(name); w = int(h * src.width / src.height)
    im = src.resize((w, int(h)), Image.LANCZOS)
    if rot: im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', (int(w * 1.6), int(h * .25)), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([w * .25, h * .06, w * 1.35, h * .19], fill=(20, 10, 40, int(120 * a)))
    sh = sh.filter(ImageFilter.GaussianBlur(h * .03))
    c.im.alpha_composite(sh, (int(cx - sh.width / 2), int(cy + h * .42)))
    if a < 1: im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    c.im.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


AREAS = [  # rough relative positions on a stylised city shape (north up), Blinkit B5 darkstore areas
    ('Yelahanka', .46, .08), ('Thanisandra', .62, .22), ('HBR Layout', .70, .33), ('Frazer Town', .56, .42),
    ('Rajajinagar', .22, .44), ('Whitefield', .93, .50), ('Bellandur side', .84, .60), ('SG Palya', .40, .64),
    ('JP Nagar', .36, .78), ('Hulimavu', .56, .88)]


def reel_area(t):
    if t < 2.6:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        logo(c, 540, 330, 170)
        KN(c, 'ನಿಮ್ಮ ಏರಿಯಾ', 640, 120, P['main'], s=k)
        KN(c, 'ಇದೆಯಾ?', 790, 150, GR, s=k)
        T(c, 'Is your area on the list?', 930, 64, INK, s=k)
        T(c, 'SnackSeed roasted pumpkin seeds are now on Blinkit in these Bengaluru areas', 1040, 36, INK,
          kind='m', weight=700, a=eo(seg(t, .5, .9)), lh=50)
        p = .5 + .5 * math.sin(t * 6)
        pin_pill(c, 'BENGALURU', 540, 1230, P['main'], Y, 36 + 2 * p)
        wipe(c, t, 2.35, P['main'])
    elif t < 8.2:
        c = Canvas(P['main'], RW, RH)
        T(c, 'Now on Blinkit in', 300, 50, P['cream'], kind='m', weight=700)
        n = min(len(AREAS), int((t - 2.7) / .5) + 1) if t > 2.7 else 0
        T(c, f'{n} Bengaluru areas', 390, 76, Y)
        d = ImageDraw.Draw(c.im)
        x0, y0, w, h = 110, 470, 860, 1020
        d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 120, fill=hexa('#47307A'))
        for i in range(-3, 4):  # faint roads
            d.line([x0 + w / 2 + i * 110, y0 + 40, x0 + w / 2 - i * 60, y0 + h - 40], fill=hexa('#5A4391'), width=4)
        d.ellipse([x0 + w * .3, y0 + h * .3, x0 + w * .7, y0 + h * .7], outline=hexa('#5A4391'), width=5)
        for i, (name, ax, ay) in enumerate(AREAS):
            t0 = 2.7 + i * .5
            a = eb(seg(t, t0, t0 + .35))
            if a <= .01: continue
            px, py = x0 + 40 + ax * (w - 80), y0 + 40 + ay * (h - 80)
            ring = seg(t, t0, t0 + .8)
            if ring < 1:
                r = 18 + 50 * ring; d.ellipse([px - r, py - r, px + r, py + r], outline=hexa(Y, 1 - ring), width=5)
            r = 15 * a; d.ellipse([px - r, py - r, px + r, py + r], fill=hexa(GR)); d.ellipse([px - r * .45, py - r * .45, px + r * .45, py + r * .45], fill=hexa(Y))
            al = 'r' if ax > .7 else 'l'
            c.text(name, int(py + 12), 'm', 800, 34, P['cream'], x=int(px - 26 if al == 'r' else px + 26), align=al, alpha=min(1, a))
        T(c, '+ nearby areas', 1580, 40, P['accent'], kind='m', a=eo(seg(t, 7.6, 7.9)))
        wipe(c, t, 7.95, P['bg'])
    elif t < 10.6:
        c = Canvas(P['bg'], RW, RH)
        kb_photo(c, 'review-seeds-hand.jpeg', t, 8.2, 10.6, box=(70, 260, 940, 1080), keep_top=.82, fy=.4)
        T(c, 'Sakkath crunchy.', 1470, 96, P['main'], s=eb(seg(t, 8.4, 8.8)))
        T(c, 'Just pumpkin seeds + salt · sand-roasted, never fried', 1560, 34, INK, kind='m', weight=700, a=eo(seg(t, 8.9, 9.2)))
        wipe(c, t, 10.35, Y)
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 10.6, 10.95))
        logo(c, 300, 560, 220, a=a)
        jar(c, 'seeds-roasted-cutout.webp', 760, 600 + 30 * (1 - a), 560, a=a, rot=-4)
        b = eo(seg(t, 10.85, 11.2))
        T(c, 'Comment your area', 1040, 92, P['main'], a=b)
        T(c, 'We’ll tell you if it delivers there', 1130, 40, INK, kind='m', weight=700, a=b)
        d = eo(seg(t, 11.2, 11.5))
        if d > .01:
            c.rr(90, 1220, 900, 120, 60, fill='#FFFFFF', outline=GR, alpha=d)
            logo(c, 170, 1280, 90 * d)
            T(c, 'roasted pumpkin seeds', 1298, 48, INK, kind='m', weight=800, x=580, a=d)
        T(c, 'Rest of India: bybrve.com · free delivery · COD', 1440, 32, INK, kind='m', weight=700, a=d)
    return finish(c.im.convert('RGB'), t)


QS = [('Filter coffee', 'Chai', '#6B3E26', '#C2742F'), ('Silk Board traffic', 'Hebbal flyover', '#3B2466', '#1F1A2E'),
      ('Fried namkeen', 'Roasted seeds', '#7A6A55', GR)]


def reel_game(t):
    if t < 2.0:
        c = Canvas(P['main'], RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        KN(c, 'ಸಂಜೆ ತಿಂಡಿ', 720, 160, P['accent'], s=k)
        T(c, 'Sanje tindi game', 860, 80, P['cream'], s=k)
        T(c, 'Bengaluru, pick fast. 3 questions.', 980, 46, Y, kind='m', weight=800, s=k)
        wipe(c, t, 1.75, '#FFFFFF')
    elif t < 9.6:
        qi = min(2, int((t - 2.0) / 2.55)); t0 = 2.0 + qi * 2.55; lt = t - t0
        l, r, cl, cr = QS[qi]
        c = Canvas('#FFFFFF', RW, RH)
        d = ImageDraw.Draw(c.im)
        split = RH / 2 + 10 * math.sin(lt * 3)
        d.rectangle([0, 0, RW, split], fill=hexa(cl)); d.rectangle([0, split, RW, RH], fill=hexa(cr))
        T(c, f'Q{qi + 1}', 250, 44, Y, kind='m', weight=800)
        KN(c, 'ಯಾವುದು?', 340, 64, '#FFFFFF')
        T(c, l, split - 260, 96, '#FFFFFF', s=eb(seg(lt, 0, .35)))
        T(c, '1', split - 120, 70, Y, kind='m', weight=800, a=eo(seg(lt, .1, .4)))
        T(c, r, split + 330, 96, '#FFFFFF', s=eb(seg(lt, .15, .5)))
        T(c, '2', split + 190, 70, Y, kind='m', weight=800, a=eo(seg(lt, .25, .55)))
        d.ellipse([RW / 2 - 70, split - 70, RW / 2 + 70, split + 70], fill=hexa(Y))
        T(c, 'OR', split + 18, 50, INK, kind='m', weight=800)
        if qi == 2:
            jar(c, 'seeds-roasted-cutout.webp', 820, split + 520, 330 * eb(seg(lt, .2, .7)), rot=-6)
            s = eb(seg(lt, 1.2, 1.55))
            if s > .01:
                c.rr(140, split + 470, 420, 110, 30, fill=Y, alpha=min(1, s))
                T(c, 'Easy pick!', split + 545, 56, GR, s=s, x=350)
        bar = seg(lt, 0, 2.45)
        d.rectangle([0, RH - 22, RW * (1 - bar), RH], fill=hexa(Y))
        if lt > 2.3: wipe(c, t, t0 + 2.3, P['bg'])
    elif t < 11.8:
        c = Canvas(P['bg'], RW, RH)
        jar(c, 'seeds-roasted-cutout.webp', 540, 820 + 8 * math.sin(t * 2), 760, rot=3 * math.sin(t * 1.5))
        T(c, 'Roasted & Salted Pumpkin Seeds', 300, 56, P['main'], a=eo(seg(t, 9.7, 10.0)))
        T(c, 'Pumpkin seeds + salt. Never fried.', 1380, 44, INK, a=eo(seg(t, 9.9, 10.2)))
        T(c, '9 g plant protein per 30 g (typical value)', 1460, 38, P['main'], kind='m', weight=700, a=eo(seg(t, 10.2, 10.5)))
        wipe(c, t, 11.55, Y)
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 11.8, 12.15))
        T(c, 'Comment your answers', 560, 68, P['main'], a=a)
        T(c, 'like 1 · 2 · 2', 660, 56, GR, kind='m', weight=800, a=a)
        logo(c, 540, 880, 230, a=eo(seg(t, 12.0, 12.35)))
        d = eo(seg(t, 12.3, 12.6))
        if d > .01:
            c.rr(90, 1080, 900, 120, 60, fill='#FFFFFF', outline=GR, alpha=d)
            T(c, 'Search: roasted pumpkin seeds', 1158, 46, INK, kind='m', weight=800, a=d)
        pin_pill(c, 'BENGALURU · select areas', 540, 1260, P['main'], Y, 34, a=d)
    return finish(c.im.convert('RGB'), t)


REELS = {'blr-area-map-reel': (reel_area, 13.0, dict(bpm=104, key=0, seed=31)),
         'blr-sanje-tindi-game-reel': (reel_game, 14.0, dict(bpm=112, key=5, seed=41))}


def render(slug):
    fn, dur, mus = REELS[slug]
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(dur * FPS)):
        fn(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'song.wav'; song(wav, dur, **mus)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out); return out


if __name__ == '__main__':
    if sys.argv[1:] == ['frames']:
        for slug, ts in [('blr-area-map-reel', [0.0, 5.0, 7.9, 9.5, 12.5]), ('blr-sanje-tindi-game-reel', [0.0, 3.5, 8.6, 10.8, 13.5])]:
            fn = REELS[slug][0]; ims = [fn(x).resize((540, 960)) for x in ts]
            sh = Image.new('RGB', (540 * len(ims), 960)); [sh.paste(im, (i * 540, 0)) for i, im in enumerate(ims)]
            sh.save(f'/tmp/claude-0/{slug}.png')
    else:
        for s in (sys.argv[1:] or REELS): print(render(s))
