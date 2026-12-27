"""Week of 28 Dec 2026: 4 new voiced city reels (Sarvam Bulbul v3 'neha', tts/sarvam_w5) in the story-reel style
that had our best watch time (4.9 s). 5 beats, one voice line each; all text between y 250 and 1550, x 120-960.
Usage: python3 render/week5.py sheet <key>   -> /tmp/claude-0/w5_<key>.png (6 stills)
       python3 render/week5.py render <key>  -> media/2026-12/<slug>.mp4
keys: blr_biscuit, amd_lab, blr_newyear, mum_hindi"""
import sys, math, shutil, subprocess
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brve import GHEE as G, SEEDS as S, Canvas
from week2 import RW, RH, FPS, seg, eo, eb
from blr_v3 import logo, Y, GR, INK
from story import TX, bg_radial, Cx, rrect, jar_img, offset, shake, wav_read, dhol_song, SR
import wave

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'media' / '2026-12'
GOLD, CREAM, LIME, LILAC, RED = '#E8A317', '#F5EFE3', '#8DC63F', '#F2EEF7', '#C8102E'
MW = 800  # keeps centred text inside x 120-960

BGS = {'purple': ('#4E3285', '#24143F'), 'lilac': ('#FFFFFF', '#E4DDF0'), 'lime': ('#C9EE8F', '#8DC63F'),
       'green': ('#13705F', '#0B3F37'), 'cream': ('#FFF9EE', '#EADFC8'), 'gold': ('#FFE7A8', '#F3C969'),
       'yellow': ('#FFE07A', Y)}
_bg = {}
def canvas(name):
    if name not in _bg:
        _bg[name] = bg_radial(*BGS[name])
    c = Canvas('#000000', RW, RH); c.im = _bg[name].copy(); return c

SEEDJAR, GHEEJAR = 'seeds-roasted-cutout.webp', 'ghee-500-cutout.webp'

# beat: (bg, headline, head_kind, local line, english line, jar, colours (head, local, en), extra)
REELS = {
 'blr_biscuit': dict(slug='seeds-blr-biscuit-voice-reel', vo='kn_a', k='k', beats=[
    ('purple', '4 PM.\nBiscuit again?', 's', 'ನಮ್ಮ ಬೆಂಗಳೂರು', 'Same snack, every day?', SEEDJAR, (CREAM, LIME, CREAM), 'cross'),
    ('lilac', 'Try this.', 's', 'ಸಂಜೆ ತಿಂಡಿ', 'SnackSeed Roasted & Salted\nPumpkin Seeds', SEEDJAR, (S['main'], S['main'], S['muted']), None),
    ('lime', '2 ingredients', 's', None, 'Pumpkin seeds + salt.\nThat is the whole label.', SEEDJAR, (S['dark2'], None, S['ink']), None),
    ('purple', 'Sand-roasted', 's', None, 'Never fried in oil.\nSakkath crunchy.', SEEDJAR, (LIME, None, CREAM), None),
    ('end', dict(city='ನಮ್ಮ ಬೆಂಗಳೂರು', now='ಈಗ Blinkit ನಲ್ಲಿ', search='roasted pumpkin seeds', jar=SEEDJAR,
                 foot='Select areas · Rest of India: bybrve.com', col=S['main'])),
 ]),
 'amd_lab': dict(slug='ghee-amd-lab-voice-reel', vo='gu_a', k='g', beats=[
    ('green', 'Everyone says\n"pure".', 's', 'આપણું અમદાવાદ', 'Pure ghee? Show the numbers.', GHEEJAR, (CREAM, GOLD, CREAM), None),
    ('cream', 'We show\nthe numbers.', 's', None, 'NABL-accredited lab · report S/3749/2026/A', GHEEJAR, (G['main'], None, G['muted']), None),
    ('gold', '99.90%', 's', None, 'milk fat\nFSSAI minimum: 99.5%', GHEEJAR, (G['main'], None, INK), 'count'),
    ('green', 'No vanaspati.\nNo added colour.', 's', None, 'Baudouin test negative · added colour absent\nLab-tested, Sep 2026', GHEEJAR, (CREAM, None, GOLD), None),
    ('end', dict(city='આપણું અમદાવાદ', now='હવે Blinkit પર', search='brve ghee', jar=GHEEJAR,
                 foot='Rest of India: bybrve.com · free delivery · COD', col=G['main'])),
 ]),
 'blr_newyear': dict(slug='seeds-blr-newyear-voice-reel', vo='kn_b', k='k', beats=[
    ('purple', '2027', 's', 'ನಮ್ಮ ಬೆಂಗಳೂರು', 'New year. New 4 PM habit.', SEEDJAR, (LIME, CREAM, CREAM), 'confetti'),
    ('lilac', 'Fried chips?', 's', None, 'Swap them out this year.', SEEDJAR, (S['main'], None, S['muted']), 'cross'),
    ('lime', 'One handful.', 's', 'ಸಂಜೆ ತಿಂಡಿ', 'SnackSeed Roasted & Salted\nPumpkin Seeds', SEEDJAR, (S['dark2'], S['dark2'], S['ink']), None),
    ('purple', '9 g protein', 's', None, 'about, per 30 g handful (typical value)\nJust pumpkin seeds + salt', SEEDJAR, (LIME, None, CREAM), None),
    ('end', dict(city='ನಮ್ಮ ಬೆಂಗಳೂರು', now='ಈಗ Blinkit ನಲ್ಲಿ', search='roasted pumpkin seeds', jar=SEEDJAR,
                 foot='Select areas · Rest of India: bybrve.com', col=S['main'])),
 ]),
 'mum_hindi': dict(slug='ghee-mum-hindi-voice-reel', vo='hi_a', k='d', beats=[
    ('green', 'असली बिलोना घी?', 'd', 'अपनी मुंबई', 'Mumbai, looking for real Bilona ghee?', GHEEJAR, (CREAM, GOLD, CREAM), None),
    ('cream', '25–30 L', 's', 'गीर गाय का दूध', 'A2 Gir cow milk for every 1 litre of ghee', GHEEJAR, (G['main'], INK, G['muted']), 'count'),
    ('green', 'दही, बिलोना,\nधीमी आंच', 'd', None, 'Curd first · churned the Bilona way · slow fire', GHEEJAR, (CREAM, None, GOLD), None),
    ('gold', '99.90%', 's', None, 'milk fat, lab-tested\nNABL-accredited lab, Sep 2026', GHEEJAR, (G['main'], None, INK), 'count'),
    ('end', dict(city='अपनी मुंबई', now='अब Blinkit पर', search='brve ghee', jar=GHEEJAR,
                 foot='Rest of India: bybrve.com · free delivery · COD', col=G['main'])),
 ]),
}


def head_text(h, lt, extra):
    if extra != 'count':
        return h
    k = eo(seg(lt, .1, .9))
    if h.endswith('%'):
        return f'{99.90 * k:.2f}%'
    if 'L' in h:
        return f'{int(round(25 * k))}–{int(round(30 * k))} L' if k < 1 else h
    return h


def beat(lt, d, B, i, k_loc):
    bg, head, hk, loc, en, jar, (ch, cl, ce), extra = B
    c = canvas(bg)
    if i == 0:   # hook: big jar centre, headline on top, all on screen at frame 0
        jar_img(jar, 540, 1010 + 10 * math.sin(lt * 3), 640, c, rot=2 * math.sin(lt * 2))
        hy = 450 if '\n' not in head else 400
        TX(c, head, hy, 128 if hk == 's' else 112, ch, kind=hk, w=800, mw=MW)
        if loc:
            TX(c, loc, 1430, 74, cl, kind=k_loc, w=800, mw=MW)
        TX(c, en, 1520, 42, ce, kind='m', w=700, mw=MW, a=max(.85, eo(seg(lt, 0, .3))))
    else:
        jar_img(jar, 540, 1250 + 8 * math.sin(lt * 2.5), 470 * (.92 + .08 * eb(seg(lt, 0, .4))), c)
        TX(c, head_text(head, lt, extra), 560 if '\n' not in head else 480, 150 if hk == 's' else 120, ch, kind=hk, w=800,
           mw=MW, s=eb(seg(lt, 0, .35)))
        if loc:
            TX(c, loc, 820, 70, cl, kind=k_loc, w=800, mw=MW, a=eo(seg(lt, .15, .45)))
        TX(c, en, 900 if loc else 820, 48, ce, kind='m', w=700, mw=MW, a=eo(seg(lt, .25, .55)))
    if extra == 'cross' and lt > .35:     # red strike across the headline (the thing we swap out)
        x = Cx(c); g = x.g; e = eo(seg(lt, .35, .7))
        yb = 515 if i == 0 else 525
        g.set_line_width(16); g.set_line_cap(1); x.rgb(RED, .92)
        g.move_to(170, yb); g.line_to(170 + 740 * e, yb - 40 * e); g.stroke(); x.done()
    if extra == 'confetti':
        x = Cx(c); g = x.g; rng = np.random.default_rng(7)
        for j in range(40):
            px = 140 + rng.random() * 800; py = 260 + ((lt * 260 + rng.random() * 1200) % 1250)
            g.save(); g.translate(px, py); g.rotate(lt * 3 + j)
            rrect(g, -10, -5, 20, 10, 3); x.rgb([LIME, GOLD, CREAM, '#C9B6F0'][j % 4], .85); g.fill(); g.restore()
        x.done()
    return offset(c.im, *shake(lt, .0, amp=10)) if i == 0 else c.im


def endcard(lt, d, E, k_loc):
    c = canvas('yellow')
    a = eo(seg(lt, 0, .3))
    logo(c, 540, 350, 180, a=a)
    TX(c, E['city'], 580, 116, E['col'], kind=k_loc, w=800, mw=MW, s=eb(seg(lt, .05, .35)))
    TX(c, E['now'], 710, 92, GR, kind=k_loc, w=800, mw=MW, a=eo(seg(lt, .2, .5)))
    jar_img(E['jar'], 540, 1010, 420 * eb(seg(lt, .15, .5)), c)
    b = eo(seg(lt, .4, .7))
    if b > .01:
        c.rr(150, 1270, 780, 120, 60, fill='#FFFFFF', outline=GR, alpha=b)
        logo(c, 225, 1330, 84 * b)
        TX(c, 'Search: ' + E['search'], 1352, 46, INK, kind='m', w=800, a=b, x=575, mw=600)
    TX(c, E['foot'], 1490, 34, INK, kind='m', w=700, mw=MW, a=eo(seg(lt, .6, .9)))
    return c.im


def timing(R):
    vo = [ROOT / 'tts' / 'sarvam_w5' / f"{R['vo']}{i + 1}.wav" for i in range(5)]
    if not all(p.exists() for p in vo):
        return [2.6, 2.4, 2.4, 2.6, 3.4], None
    clips = [wav_read(p) for p in vo]
    clips = [x[np.argmax(np.abs(x) > .01):len(x) - np.argmax(np.abs(x[::-1]) > .01)] for x in clips]
    durs = [max(1.6, len(x) / SR + .4) for x in clips]
    durs[-1] += 1.4
    return durs, clips


def frame(t, durs, R):
    acc = 0.0
    for i, d in enumerate(durs):
        if t < acc + d or i == len(durs) - 1:
            lt = t - acc
            B = R['beats'][i]
            im = endcard(lt, d, B[1], R['k']) if B[0] == 'end' else beat(lt, d, B, i, R['k'])
            if lt < .1 and i > 0:
                im = Image.blend(im.convert('RGB'), Image.new('RGB', im.size, 'white'), .5 * (1 - lt / .1))
            return im.convert('RGB')
        acc += d


def build_audio(durs, clips, path):
    total = sum(durs)
    mus = dhol_song(total + .5)[:int(total * SR)]
    vo = np.zeros(len(mus) + SR, np.float32)
    t = 0.0
    for d, x in zip(durs, clips or []):
        s = int((t + .1) * SR); vo[s:s + len(x)] += x / max(1e-6, np.abs(x).max()) * .9; t += d
    vo = vo[:len(mus)]
    env = np.convolve(np.abs(vo), np.ones(2205) / 2205, mode='same')
    mix = mus / max(1e-6, np.abs(mus).max()) * .42 * (1 - .72 * np.clip(env / .05, 0, 1)) + vo
    f = int(.5 * SR); mix[-f:] *= np.linspace(1, 0, f)
    mix = mix / max(1e-6, np.abs(mix).max()) * .89
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())


def render(key):
    R = REELS[key]; durs, clips = timing(R)
    out = OUT / f"{R['slug']}.mp4"
    tmp = Path('/tmp/claude-0/frames') / key; shutil.rmtree(tmp, ignore_errors=True); tmp.mkdir(parents=True)
    for i in range(int(sum(durs) * FPS)):
        frame(i / FPS, durs, R).save(tmp / f'{i:04d}.png', compress_level=1)
    build_audio(durs, clips, tmp / 'mix.wav')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', str(tmp / '%04d.png'), '-i', str(tmp / 'mix.wav'),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-maxrate', '12M', '-bufsize', '24M', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-shortest', '-movflags', '+faststart', str(out)], check=True)
    print(out, f'{sum(durs):.1f}s', 'voice' if clips else 'NO VOICE', [round(d, 2) for d in durs])


def sheet(key):
    R = REELS[key]; durs, _ = timing(R); acc = 0; ts = [0.0]
    for d in durs:
        ts.append(acc + d * .85); acc += d
    ims = [frame(t, durs, R).resize((360, 640)) for t in ts]
    sh = Image.new('RGB', (360 * len(ims), 640), 'white')
    for i, im in enumerate(ims):
        sh.paste(im, (i * 360, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(sh)
    for i in range(len(ims)):   # safe-zone guides y 250 / 1550, x 960
        d.line([(i * 360, 250 / 3), (i * 360 + 360, 250 / 3)], fill='red'); d.line([(i * 360, 1550 / 3), (i * 360 + 360, 1550 / 3)], fill='red')
        d.line([(i * 360 + 320, 0), (i * 360 + 320, 640)], fill='red')
    sh.save(f'/tmp/claude-0/w5_{key}.png')


if __name__ == '__main__':
    (sheet if sys.argv[1] == 'sheet' else render)(sys.argv[2])
