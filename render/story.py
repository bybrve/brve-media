"""Story reel v4 (15 Dec 2026): "Why does our ghee cost Rs 999?" told in 6 beats, local language + English,
voiceover (AI4Bharat Indic-TTS, MIT; sped-up lines in tts/fast) + original dhol-pop music, cairo-drawn animated props.
No film grain (grain made Instagram's re-encode look blurry); encoded at high bitrate.
Usage: python3 render/story.py frames gu|mr   -> preview sheet
       python3 render/story.py render gu|mr   -> media/2026-12/ghee-story-<lang>.mp4"""
import sys, math, json, wave, subprocess, shutil
from pathlib import Path
import numpy as np
import cairocffi as cairo
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brve import Canvas, GHEE as G, hexa, img, font
from week2 import RW, RH, FPS, seg, eo, eb, OUT
from blr_v3 import logo, Y, GR, INK
from music import ep, hz, kick, SR

ROOT = Path(__file__).resolve().parent.parent
GOLD, CREAM, DEEP, RED = '#E8A317', '#F5EFE3', '#0B3F37', '#C8102E'

COPY = {
    'gu': dict(k='g', hook='₹999 નું ઘી?', hook2='મોંઘું લાગે છે?', hook_en='₹999 for ghee? Too pricey?',
               wait='પણ સાંભળો…', wait_en='Wait. Hear this.', milk='લીટર ગીર ગાયનું દૂધ',
               milk_en='litres of A2 Gir cow milk', one='= 1 લીટર ઘી', one_en='= 1 litre of ghee',
               steps=[('દહીં', 'Curd first'), ('બિલોણું', 'Churned the Bilona way'), ('ધીમો તાપ', 'Slow fire')],
               spoon='1 ચમચી = ₹11', spoon_en='per teaspoon · 500 ml ≈ 90 spoons',
               city='આપણું અમદાવાદ', now='હવે Blinkit પર', search='brve ghee',
               tag='#Amdavad'),
    'mr': dict(k='d', hook='₹999 चं तूप?', hook2='महाग वाटतं?', hook_en='₹999 for ghee? Too pricey?',
               wait='पण ऐका…', wait_en='Wait. Hear this.', milk='लिटर गीर गायीचं दूध',
               milk_en='litres of A2 Gir cow milk', one='= 1 लिटर तूप', one_en='= 1 litre of ghee',
               steps=[('दही', 'Curd first'), ('घुसळण', 'Churned the Bilona way'), ('मंद आच', 'Slow fire')],
               spoon='1 चमचा = ₹11', spoon_en='per teaspoon · 500 ml ≈ 90 spoons',
               city='आपली मुंबई', now='आता Blinkit वर', search='brve ghee',
               tag='#Mumbai'),
}

# ------------------------------------------------------------------ helpers
def TX(c, t, y, size, color, kind='s', w=800, a=1.0, s=1.0, x=RW // 2, mw=980):
    """Centred text that shrinks to fit mw."""
    if a <= .01 or s <= .01:
        return
    f0 = font(kind, w, size)
    wid = max(f0.getlength(l) for l in t.split('\n'))
    if wid > mw:
        size = int(size * mw / wid)
    sz = max(2, int(size * s))
    c.text(t, y, kind, w, sz, color, x=x, align='c', alpha=min(1, a), mw=2000, lh=int(sz * 1.15))


def bg_radial(c1, c2):
    yy, xx = np.mgrid[0:RH, 0:RW].astype(np.float32)
    d = np.sqrt(((xx - RW / 2) / RW) ** 2 + ((yy - RH * .45) / RH) ** 2) * 1.9
    d = np.clip(d, 0, 1)[..., None]
    a, b = np.array(hexa(c1)[:3], np.float32), np.array(hexa(c2)[:3], np.float32)
    return Image.fromarray((a * (1 - d) + b * d).astype(np.uint8)).convert('RGBA')


BG = {}
def bg(name):
    if name not in BG:
        BG[name] = {'green': lambda: bg_radial('#13705F', DEEP), 'night': lambda: bg_radial('#1E2A28', '#050807'),
                    'cream': lambda: bg_radial('#FFF9EE', '#EADFC8'), 'gold': lambda: bg_radial('#FFE7A8', '#F3C969'),
                    'yellow': lambda: bg_radial('#FFE07A', Y)}[name]()
    return BG[name].copy()


def canvas(name):
    c = Canvas('#000000', RW, RH)
    c.im = bg(name)
    return c


class Cx:
    """Cairo layer composited onto a Canvas."""
    def __init__(self, c):
        self.c = c
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, RW, RH)
        self.g = cairo.Context(self.s)

    def rgb(self, h, a=1.0):
        r, g, b, _ = hexa(h)
        self.g.set_source_rgba(r / 255, g / 255, b / 255, a)

    def done(self):
        self.s.flush()
        im = Image.frombuffer('RGBA', (RW, RH), bytes(self.s.get_data()), 'raw', 'BGRa', 0, 1)
        self.c.im.alpha_composite(im)


def rrect(g, x, y, w, h, r):
    g.new_sub_path()
    g.arc(x + w - r, y + r, r, -math.pi / 2, 0); g.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    g.arc(x + r, y + h - r, r, math.pi / 2, math.pi); g.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    g.close_path()


def bottle(x, cx, cy, sc, fill=1.0, a=1.0):
    g = x.g; w, h = 70 * sc, 150 * sc
    g.save(); g.translate(cx, cy)
    rrect(g, -w / 2, -h / 2 + 30 * sc, w, h - 30 * sc, 18 * sc); x.rgb('#FFFFFF', .95 * a); g.fill_preserve()
    x.rgb('#C9D6E3', a); g.set_line_width(3 * sc); g.stroke()
    fh = (h - 44 * sc) * fill
    rrect(g, -w / 2 + 6 * sc, h / 2 - 6 * sc - fh, w - 12 * sc, fh, 12 * sc); x.rgb('#FDFBF6', a); g.fill()
    g.rectangle(-w * .22, -h / 2 + 6 * sc, w * .44, 30 * sc); x.rgb('#FFFFFF', a); g.fill()
    rrect(g, -w * .28, -h / 2 - 8 * sc, w * .56, 18 * sc, 5 * sc); x.rgb('#2F6FB5', a); g.fill()
    g.restore()


def shake(t, t0, amp=18, dur=.35):
    k = seg(t, t0, t0 + dur)
    if k <= 0 or k >= 1:
        return 0, 0
    e = (1 - k) * amp
    return int(e * math.sin(t * 90)), int(e * math.cos(t * 77))


def offset(im, dx, dy, zoom=1.0):
    if not dx and not dy and zoom == 1.0:
        return im
    return im.transform(im.size, Image.AFFINE, (1 / zoom, 0, (RW - RW / zoom) / 2 - dx, 0, 1 / zoom, (RH - RH / zoom) / 2 - dy),
                        resample=Image.BILINEAR)


def jar_img(name, cx, cy, h, c, a=1.0, rot=0.0, shadow=True):
    if h < 4:
        return
    src = img(name); w = max(1, int(h * src.width / src.height))
    im = src.resize((w, int(h)), Image.LANCZOS)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if shadow:
        x = Cx(c); g = x.g
        g.save(); g.translate(cx, cy + h * .47); g.scale(1, .16)
        pat = cairo.RadialGradient(0, 0, 0, 0, 0, w * .62)
        pat.add_color_stop_rgba(0, 0, 0, 0, .42 * a); pat.add_color_stop_rgba(1, 0, 0, 0, 0)
        g.set_source(pat); g.arc(0, 0, w * .62, 0, 2 * math.pi); g.fill(); g.restore(); x.done()
    if a < 1:
        im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    c.im.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


# ------------------------------------------------------------------ scenes (lt = local time, d = scene length)
def s_hook(c_, lt, d, L):
    c = canvas('green')
    jar_img('ghee-500-cutout.webp', 540, 1030 + 10 * math.sin(lt * 3), 820 * (1.06 - .06 * eo(seg(lt, 0, .5))), c, rot=2 * math.sin(lt * 2))
    TX(c, L['hook'], 330, 140, CREAM, kind=L['k'])
    s = 2.6 - 1.6 * eb(seg(lt, .15, .45))
    if lt > .15:
        x = Cx(c); g = x.g
        g.save(); g.translate(790, 760); g.rotate(-.22); g.scale(s, s)
        rrect(g, -175, -72, 350, 144, 26); x.rgb(RED); g.fill()
        g.arc(-145, 0, 11, 0, 2 * math.pi); x.rgb('#FFFFFF'); g.fill(); g.restore(); x.done()
        f = font('s', 800, int(88 * s)); im = Image.new('RGBA', (int(600 * s) + 4, int(260 * s) + 4), (0, 0, 0, 0))
        from PIL import ImageDraw
        ImageDraw.Draw(im).text((im.width / 2 + 24 * s, im.height / 2), '₹999', font=f, fill='white', anchor='mm')
        im = im.rotate(12.6, resample=Image.BICUBIC, expand=True)
        c.im.alpha_composite(im, (int(790 - im.width / 2), int(760 - im.height / 2)))
    TX(c, L['hook2'], 1600, 110, GOLD, kind=L['k'], a=eo(seg(lt, .5, .8)))
    TX(c, L['hook_en'], 1700, 44, CREAM, kind='m', w=700, a=eo(seg(lt, .7, 1.0)))
    return offset(c.im, *shake(lt, .3))


def s_wait(c_, lt, d, L):
    c = canvas('night')
    z = 1 + .06 * seg(lt, 0, d)
    TX(c, L['wait'], 900, 170, '#FFFFFF', kind=L['k'], s=eb(seg(lt, 0, .3)))
    TX(c, L['wait_en'], 1050, 52, GOLD, kind='m', w=800, a=eo(seg(lt, .25, .5)))
    return offset(c.im, 0, 0, z)


def s_milk(c_, lt, d, L):
    c = canvas('cream')
    gather = seg(lt, d * .62, d * .86)
    n = int(min(30, max(0, (lt - .15) / (d * .5) * 30))) if gather == 0 else 30
    x = Cx(c)
    for i in range(30):
        if i >= n:
            break
        r, col = divmod(i, 6)
        bx, by = 150 + col * 156, 330 + r * 205
        pop = eb(seg(lt, .15 + i * d * .5 / 30, .15 + i * d * .5 / 30 + .18))
        if gather > 0:
            e = eo(gather)
            bx, by = bx + (540 - bx) * e, by + (1050 - by) * e
            sc = .95 * (1 - .9 * e)
        else:
            sc = .95 * pop
        bottle(x, bx, by, sc, fill=1.0, a=1 - gather * .6)
    x.done()
    if gather > .5:
        jar_img('ghee-500-cutout.webp', 540, 1020, 620 * eb(seg(lt, d * .74, d * .9)), c)
    cnt = '25–30' if n >= 30 else str(n)
    TX(c, cnt + ' L', 1450, 190, G['main'])
    TX(c, L['milk'], 1580, 64, INK, kind=L['k'], w=700)
    TX(c, L['milk_en'], 1660, 40, G['muted'], kind='m', w=700)
    if gather > .7:
        TX(c, L['one'], 250, 96, G['accent'], kind=L['k'], s=eb(seg(lt, d * .82, d * .95)))
        TX(c, L['one_en'], 330, 40, INK, kind='m', w=700, a=eo(seg(lt, d * .86, d * .98)))
    return c.im


def s_steps(c_, lt, d, L):
    c = canvas('green')
    k = min(2, int(lt / (d / 3))); st = lt - k * d / 3; sd = d / 3
    x = Cx(c); g = x.g
    cx, cy = 540, 900
    if k == 0:   # curd bowl
        g.save(); g.translate(cx, cy)
        g.scale(1, .32); g.arc(0, 0, 300, 0, 2 * math.pi); x.rgb('#FFFDF6'); g.fill(); g.restore()
        g.save(); g.translate(cx, cy); g.move_to(-330, 0); g.curve_to(-300, 330, 300, 330, 330, 0); g.close_path()
        x.rgb('#B5562B'); g.fill(); g.restore()
        a = math.sin(st * 6) * .2
        g.save(); g.translate(cx + 120, cy - 40); g.rotate(-.5 + a); rrect(g, -14, -300, 28, 300, 12); x.rgb('#C9A26B'); g.fill()
        g.scale(1, .6); g.arc(0, 0, 50, 0, 2 * math.pi); g.fill(); g.restore()
    elif k == 1:  # bilona: clay pot + spinning churn stick
        g.save(); g.translate(cx, cy + 60)
        g.move_to(-240, -200); g.curve_to(-420, 0, -300, 330, 0, 340); g.curve_to(300, 330, 420, 0, 240, -200)
        g.close_path(); x.rgb('#A4502A'); g.fill()
        g.scale(1, .3); g.arc(0, -680, 240, 0, 2 * math.pi); x.rgb('#6E3218'); g.fill(); g.restore()
        g.save(); g.translate(cx, cy - 560); rrect(g, -12, 0, 24, 700, 10); x.rgb('#D8B07A'); g.fill(); g.restore()
        ph = st * 14
        for j in range(4):
            ang = ph + j * math.pi / 2
            px = math.cos(ang) * 110; depth = math.sin(ang)
            g.save(); g.translate(cx, cy + 20); rrect(g, min(0, px) - 6, -30, abs(px) + 12, 60, 10)
            x.rgb('#C69A62', .55 + .45 * (depth + 1) / 2); g.fill(); g.restore()
        g.save(); g.translate(cx, cy - 470); x.rgb('#E9DCC4'); g.set_line_width(8)
        g.move_to(-200, 40 * math.sin(ph)); g.line_to(200, -40 * math.sin(ph)); g.stroke(); g.restore()
        for j in range(10):   # butter flecks rising
            fy = cy - 150 - ((st * 300 + j * 60) % 300); fx = cx + math.sin(j * 1.7) * 160
            g.arc(fx, fy, 9, 0, 2 * math.pi); x.rgb('#FFF3C4', .8); g.fill()
    else:  # slow fire: kadhai with golden ghee + flames
        for j in range(7):
            fx = cx - 210 + j * 70; hh = 110 + 40 * math.sin(st * 9 + j * 1.3)
            g.save(); g.translate(fx, cy + 330); g.move_to(-30, 0)
            g.curve_to(-34, -hh * .5, -6, -hh * .7, 0, -hh); g.curve_to(6, -hh * .7, 34, -hh * .5, 30, 0); g.close_path()
            pat = cairo.LinearGradient(0, 0, 0, -hh); pat.add_color_stop_rgba(0, 1, .45, .05, .95); pat.add_color_stop_rgba(1, 1, .85, .2, .2)
            g.set_source(pat); g.fill(); g.restore()
        g.save(); g.translate(cx, cy + 80); g.move_to(-380, -120); g.curve_to(-340, 260, 340, 260, 380, -120); g.close_path()
        x.rgb('#3A3A3A'); g.fill(); g.scale(1, .22); g.arc(0, -545, 360, 0, 2 * math.pi)
        e = seg(st, 0, sd * .9); r_, g_, b_ = (1, .93 - .1 * e, .7 - .45 * e)
        g.set_source_rgba(r_, g_, b_, 1); g.fill(); g.restore()
        for j in range(6):
            sy = cy - 120 - ((st * 160 + j * 50) % 260); sx = cx + math.sin(st * 2 + j) * 120
            g.arc(sx, sy, 22, 0, 2 * math.pi); x.rgb('#FFFFFF', .12); g.fill()
    x.done()
    loc, en = L['steps'][k]
    TX(c, f'{k + 1}', 260, 70, GOLD, kind='m', w=800, s=eb(seg(st, 0, .25)))
    TX(c, loc, 1450, 150, '#FFFFFF', kind=L['k'], s=eb(seg(st, .05, .35)))
    TX(c, en, 1590, 52, GOLD, kind='m', w=800, a=eo(seg(st, .2, .45)))
    x2 = Cx(c)
    for j in range(3):
        x2.g.arc(480 + j * 60, 1720, 12, 0, 2 * math.pi); x2.rgb(GOLD if j <= k else '#FFFFFF', 1 if j <= k else .3); x2.g.fill()
    x2.done()
    return offset(c.im, 0, 0, 1 + .03 * seg(st, 0, sd))


def s_spoon(c_, lt, d, L):
    c = canvas('gold')
    jar_img('ghee-500-cutout.webp', 300, 1000, 640, c)
    x = Cx(c); g = x.g
    n = int(min(18, lt / (d * .6) * 18))
    for i in range(n):
        r, col = divmod(i, 3)
        sx, sy = 640 + col * 140, 500 + r * 125
        g.save(); g.translate(sx, sy); g.rotate(-.5)
        g.save(); g.scale(1, .62); g.arc(0, 0, 38, 0, 2 * math.pi); g.restore(); x.rgb('#9AA4AE'); g.fill()
        g.save(); g.scale(1, .5); g.arc(0, -4, 28, 0, 2 * math.pi); g.restore(); x.rgb(GOLD); g.fill()
        rrect(g, 34, -7, 90, 14, 7); x.rgb('#9AA4AE'); g.fill(); g.restore()
    x.done()
    TX(c, L['spoon'], 1480, 150, G['main'], kind=L['k'], s=eb(seg(lt, d * .35, d * .6)))
    TX(c, L['spoon_en'], 1600, 42, INK, kind='m', w=700, a=eo(seg(lt, d * .5, d * .7)))
    return c.im


def s_end(c_, lt, d, L):
    c = canvas('yellow')
    a = eo(seg(lt, 0, .35))
    logo(c, 540, 330, 200, a=a)
    TX(c, L['city'], 610, 130, G['main'], kind=L['k'], s=eb(seg(lt, .05, .4)))
    TX(c, L['now'], 760, 100, GR, kind=L['k'], a=eo(seg(lt, .25, .55)))
    jar_img('ghee-500-cutout.webp', 540, 1170, 560 * eb(seg(lt, .2, .6)), c)
    b = eo(seg(lt, .5, .8))
    if b > .01:
        c.rr(150, 1490, 780, 120, 60, fill='#FFFFFF', outline=GR, alpha=b)
        logo(c, 225, 1550, 84 * b)
        TX(c, 'Search: ' + L['search'], 1572, 50, INK, kind='m', w=800, a=b, x=575, mw=620)
    TX(c, 'Rest of India: bybrve.com · free delivery · COD', 1700, 34, INK, kind='m', w=700, a=eo(seg(lt, .8, 1.1)))
    return c.im


SCENES = [s_hook, s_wait, s_milk, s_steps, s_spoon, s_end]
DEFAULT = [2.6, 1.4, 4.4, 4.8, 2.6, 3.2]


# ------------------------------------------------------------------ audio
def wav_read(p):
    with wave.open(str(p)) as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
        a = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    a = a.reshape(-1, ch).mean(1)
    if sr != SR:
        a = np.interp(np.linspace(0, len(a), int(len(a) * SR / sr), endpoint=False), np.arange(len(a)), a)
    return a


def timing(lang):
    """Scene lengths from voiceover line lengths (+ small gaps); default if voiceover not ready."""
    vo = [ROOT / 'tts' / 'fast' / f'{lang}_{i + 1}.wav' for i in range(6)]
    if not all(p.exists() for p in vo):
        return DEFAULT, None
    clips = [wav_read(p) for p in vo]
    clips = [c[np.argmax(np.abs(c) > .01):len(c) - np.argmax(np.abs(c[::-1]) > .01)] for c in clips]  # trim silence
    durs = [max(DEFAULT[i] * .55, len(c) / SR + .35) for i, c in enumerate(clips)]
    durs[-1] += 1.2
    return durs, clips


def dhol_song(seconds, bpm=104, seed=61):
    """Original music: synth chords/bass (music.py style) + dhol-style percussion + hook melody. Licence-free."""
    from blr_v3 import song
    tmp = Path('/tmp/claude-0/bed.wav'); song(tmp, seconds, bpm=bpm, key=0, seed=seed)
    x = wav_read(tmp) * .55
    n = len(x); beat = 60 / bpm; rng = np.random.default_rng(seed)

    def add(sig, t):
        s = int(t * SR); e = min(n, s + len(sig))
        if s < n: x[s:e] += sig[:e - s]
    tt = np.arange(int(.45 * SR)) / SR
    dhum = np.sin(2 * np.pi * np.cumsum(58 + 60 * np.exp(-tt * 18)) / SR) * np.exp(-tt * 7) * .55
    ts = np.arange(int(.12 * SR)) / SR
    ta = (rng.standard_normal(len(ts)) * .5 + np.sin(2 * np.pi * 520 * ts)) * np.exp(-ts * 40) * .22
    t = 0.0
    while t < seconds:   # kaharwa-ish groove: DHUM . ta DHUM | ta . DHUM ta
        for off, kind in [(0, 'd'), (1, 't'), (1.5, 'd'), (2, 't'), (2.75, 'd'), (3.5, 't')]:
            add(dhum if kind == 'd' else ta, t + off * beat)
        t += 4 * beat
    return x


def build_audio(durs, clips, path):
    total = sum(durs)
    mus = dhol_song(total + .5)[:int(total * SR)]
    vo = np.zeros(int(total * SR) + SR, np.float32)
    if clips:
        t = 0.0
        for d, c in zip(durs, clips):
            s = int((t + .12) * SR); vo[s:s + len(c)] += c / max(1e-6, np.abs(c).max()) * .9
            t += d
    vo = vo[:len(mus)]
    env = np.convolve(np.abs(vo), np.ones(2205) / 2205, mode='same')
    duck = 1 - .72 * np.clip(env / .05, 0, 1)
    mix = mus / max(1e-6, np.abs(mus).max()) * .45 * duck + vo
    fade = int(.5 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix / max(1e-6, np.abs(mix).max()) * .89
    st = np.stack([mix, mix], 1)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())


# ------------------------------------------------------------------ render
def frame(t, durs, L):
    acc = 0.0
    for i, d in enumerate(durs):
        if t < acc + d or i == len(durs) - 1:
            im = SCENES[i](None, t - acc, d, L)
            if t - acc < .12 and i > 0:       # quick white flash cut
                k = 1 - (t - acc) / .12
                im = Image.blend(im.convert('RGB'), Image.new('RGB', im.size, 'white'), .55 * k)
            return im.convert('RGB')
        acc += d


def render(lang):
    L = COPY[lang]; durs, clips = timing(lang)
    slug = f'ghee-story-{lang}'
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    total = sum(durs)
    for i in range(int(total * FPS)):
        frame(i / FPS, durs, L).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'mix.wav'; build_audio(durs, clips, wav)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-maxrate', '16M', '-bufsize', '32M',
                    '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.2', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out)
    print(out, f'{total:.1f}s', 'voiceover' if clips else 'NO VOICEOVER')
    return out


if __name__ == '__main__':
    mode, lang = sys.argv[1], sys.argv[2]
    if mode == 'frames':
        durs, _ = timing(lang); L = COPY[lang]; acc = 0; ts = []
        for d in durs:
            ts.append(acc + d * .8); acc += d
        ts.insert(4, sum(durs[:3]) + durs[3] * .5)
        ims = [frame(t, durs, L).resize((360, 640)) for t in ts]
        sh = Image.new('RGB', (360 * len(ims), 640)); [sh.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
        sh.save(f'/tmp/claude-0/story_{lang}.png')
    else:
        render(lang)
