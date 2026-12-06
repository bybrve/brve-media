"""6 Dec 2026: Bengaluru launch of SnackSeed roasted pumpkin seeds on Blinkit.
Reel (12 s, Kannada + English, Blinkit colours + official logo supplied by Harsh, in-file original song) + static post.
Blinkit logo file is NOT stored in this public repo; it is read from LOGO path at render time."""
import sys, math, wave, subprocess, shutil
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import week2
from week2 import Canvas, S as P, RW, RH, T, wipe, cut, seg, eo, eb, OUT, FPS
from brve import W, H, M, hexa
from music import make_bed, ep, hz, SR
from PIL import Image, ImageDraw

LOGO = Path('/tmp/claude-0/ext/blinkit-logo.png')
Y = '#F8CB46'; GR = '#0C831F'; INK = '#1F1A2E'


def logo(c, cx, cy, size, a=1.0):
    if a <= .01: return
    im = Image.open(LOGO).convert('RGBA').resize((int(size), int(size)), Image.LANCZOS)
    if a < 1: im.putalpha(im.split()[3].point(lambda v: int(v * a)))
    c.im.alpha_composite(im, (int(cx - size / 2), int(cy - size / 2)))


def pin_pill(c, text, cx, y, fill, fg, size=34, a=1.0):
    if a <= .01: return
    from brve import font
    f = font('m', 800, size); w = f.getlength(text) + 110; h = size * 2.1
    x0 = cx - w / 2
    c.rr(x0, y, w, h, h / 2, fill=fill, alpha=a)
    d = ImageDraw.Draw(c.im); px, py, r = x0 + 48, y + h / 2 - 6, size * .32
    col = hexa(fg, a)
    d.ellipse([px - r, py - r, px + r, py + r], fill=col)
    d.polygon([(px - r * .8, py + r * .5), (px + r * .8, py + r * .5), (px, py + r * 2.2)], fill=col)
    d.ellipse([px - r * .4, py - r * .4, px + r * .4, py + r * .4], fill=hexa(fill, a))
    c.text(text, y + h / 2 + size * .36, 'm', 800, size, fg, x=x0 + 82, alpha=a)


def KN(c, t, y, size, color, a=1.0, s=1.0, x=RW // 2):
    if a > .01: c.text(t, y, 'k', 800, max(1, int(size * s)), color, x=x, align='c', alpha=a, mw=1060)


def reel(t):
    if t < 2.4:
        c = Canvas(Y, RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        logo(c, 540, 380, 230 * k)
        KN(c, 'ನಮ್ಮ ಬೆಂಗಳೂರು', 740, 100, P['main'], s=k)
        T(c, 'Namma Bengaluru,', 870, 84, INK, s=k)
        T(c, 'SnackSeed is now', 1010, 70, INK, kind='m', s=k)
        T(c, 'on Blinkit!', 1130, 120, GR, s=k)
        pin_pill(c, 'BENGALURU', 540, 1250, P['main'], Y, 36)
        wipe(c, t, 2.15, P['main'])
    elif t < 4.8:
        c = Canvas(P['main'], RW, RH)
        T(c, 'Silk Board traffic.', 640, 78, P['cream'], a=eo(seg(t, 2.45, 2.75)))
        T(c, '4 PM filter coffee.', 760, 78, P['cream'], a=eo(seg(t, 2.8, 3.1)))
        T(c, 'Snack beku,', 1000, 140, Y, s=eb(seg(t, 3.2, 3.6)))
        T(c, 'guru?', 1150, 140, P['accent'], s=eb(seg(t, 3.45, 3.85)))
        wipe(c, t, 4.55, Y)
    elif t < 7.2:
        c = Canvas(Y, RW, RH)
        T(c, 'Sakkath crunchy.', 420, 100, GR, s=eb(seg(t, 4.85, 5.25)))
        cut(c, 'seeds-roasted-cutout.webp', 540, 880 + math.sin((t - 5) * 2.2) * 10, 700 * eb(seg(t, 4.9, 5.5)))
        T(c, 'Roasted & Salted Pumpkin Seeds', 1330, 50, P['main'], a=eo(seg(t, 5.5, 5.85)))
        T(c, 'Just 2 ingredients · sand-roasted, never fried', 1410, 36, INK, kind='m', weight=700, a=eo(seg(t, 5.8, 6.15)))
        wipe(c, t, 6.95, Y)
    elif t < 9.6:
        c = Canvas(Y, RW, RH)
        KN(c, 'ಈಗ Blinkit ನಲ್ಲಿ', 520, 120, P['main'], s=eb(seg(t, 7.25, 7.65)))
        T(c, 'Open Blinkit and search', 640, 50, INK, kind='m', weight=700, a=eo(seg(t, 7.5, 7.8)))
        d = eb(seg(t, 7.7, 8.1))
        if d > .01:
            c.rr(90, 700, 900, 150, 75, fill='#FFFFFF', outline=GR, alpha=min(1, d))
            logo(c, 175, 775, 104 * min(1, d))
            T(c, 'roasted pumpkin seeds', 795, 54, INK, kind='m', weight=800, x=585, s=d)
        T(c, '9 g plant protein per 30 g', 1000, 60, P['main'], a=eo(seg(t, 8.3, 8.6)))
        T(c, 'handful (typical value)', 1070, 40, INK, kind='m', weight=600, a=eo(seg(t, 8.4, 8.7)))
        T(c, 'Tag your Bengaluru macha', 1280, 64, GR, a=eo(seg(t, 8.8, 9.1)))
    else:
        c = Canvas(Y, RW, RH)
        a = eo(seg(t, 9.6, 9.95))
        logo(c, 330, 660, 260, a=a)
        cut(c, 'seeds-roasted-cutout.webp', 760, 680 + 30 * (1 - a), 560, a=a)
        b = eo(seg(t, 9.85, 10.2))
        T(c, 'Now on Blinkit', 1100, 96, GR, a=b)
        pin_pill(c, 'BENGALURU · select areas', 540, 1160, P['main'], Y, 34, a=b)
        d = eo(seg(t, 10.2, 10.55))
        T(c, 'Rest of India: bybrve.com', 1390, 44, INK, kind='m', weight=800, a=d)
        T(c, 'Free delivery · Cash on Delivery', 1460, 34, INK, kind='m', weight=600, a=d)
    return c.im.convert('RGB')


def static():
    c = Canvas(Y, W, H)
    logo(c, M + 75, 150, 150)
    c.text('SNACKSEED BY BRVE', 165, 'm', 800, 26, P['main'], x=W - M, align='r')
    c.text('ನಮ್ಮ ಬೆಂಗಳೂರು', 350, 'k', 800, 96, P['main'], x=W // 2, align='c', mw=1060)
    c.text('Namma Bengaluru,', 450, 's', 800, 58, INK, x=W // 2, align='c', mw=1000)
    c.text('we’re on Blinkit!', 525, 's', 800, 64, GR, x=W // 2, align='c', mw=1000)
    d = ImageDraw.Draw(c.im); d.ellipse([W / 2 - 280, 570, W / 2 + 280, 1130], fill=hexa(P['main']))
    cut(c, 'seeds-roasted-cutout.webp', W // 2, 850, 560)
    c.rr(M, 1010, 300, 92, 46, fill=GR)
    c.text('Sakkath crunchy', 1068, 'm', 800, 30, '#FFFFFF', x=M + 150, align='c')
    pin_pill(c, 'BENGALURU · select areas', W // 2, 1135, P['main'], Y, 30)
    c.rr(M, 1225, W - 2 * M, 84, 42, fill='#FFFFFF', outline=GR)
    c.text('Search on Blinkit:  roasted pumpkin seeds', 1279, 'm', 800, 32, INK, x=W // 2, align='c')
    return c


def song(path, seconds, bpm=108, key=2, seed=21):
    """Original instrumental song: bed (chords, bass, beat) + a catchy pentatonic hook melody."""
    make_bed(path, seconds, bpm=bpm, key=key, prog='bright', seed=seed)
    with wave.open(str(path)) as w:
        ch = w.getnchannels(); raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    x = raw.reshape(-1, ch)
    beat = 60 / bpm
    # 2-bar hook, repeated; scale degrees in major pentatonic (semitones), None = rest
    hook = [(0, 9), (.5, 7), (1, 4), (1.5, 7), (2.5, 9), (3, 12), (4, 9), (4.5, 7), (5, 4), (5.5, 2), (6, 4), (7, 7)]
    t = 0.0; n = x.shape[0]
    while t < seconds:
        for off, deg in hook:
            st = t + off * beat
            if st >= seconds - .2: break
            f = hz(72 + key + deg)
            tt = np.arange(int(beat * .9 * SR)) / SR
            note = (np.sin(2 * np.pi * f * tt) + .25 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt * 5) * (1 - np.exp(-tt * 300)) * .16
            s0 = int(st * SR); e = min(n, s0 + len(note))
            x[s0:e, 0] += note[:e - s0] * .9; x[s0:e, -1] += note[:e - s0]
        t += 8 * beat
    fade = int(.6 * SR); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
    x = x / max(1e-9, np.abs(x).max()) * 10 ** (-6 / 20)
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())


def render(slug='seeds-blinkit-bengaluru-reel-v3', dur=12.0):
    out = OUT / f'{slug}.mp4'
    tmp = Path('/tmp/claude-0/frames') / slug; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(dur * FPS)):
        reel(i / FPS).save(tmp / f'{i:04d}.png', compress_level=1)
    wav = tmp / 'song.wav'; song(wav, dur)
    part = out.with_suffix('.part.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(wav),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(part)], check=True)
    part.rename(out); return out


if __name__ == '__main__':
    if sys.argv[1:] == ['frames']:
        ts = [0.0, 3.9, 6.0, 8.9, 11.5]
        ims = [reel(x).resize((540, 960)) for x in ts]
        sh = Image.new('RGB', (540 * len(ims), 960)); [sh.paste(im, (i * 540, 0)) for i, im in enumerate(ims)]
        sh.save('/tmp/claude-0/v3_sheet.png'); static().im.convert('RGB').save('/tmp/claude-0/v3_static.jpg', quality=92)
    else:
        (OUT / 'seeds-blinkit-bengaluru-static').mkdir(exist_ok=True)
        static().save(OUT / 'seeds-blinkit-bengaluru-static' / '01.jpg')
        print(render())
