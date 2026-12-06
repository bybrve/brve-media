"""One-off reel 6 Dec 2026: SnackSeed roasted pumpkin seeds now on Blinkit in Bengaluru (select areas)."""
import sys, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import week2
from week2 import Canvas, S as P, RW, RH, T, wipe, cut, seg, eo, eb, kb_photo, end_card

def reel(t):
    if t < 2.2:
        c = Canvas(P['main'], RW, RH)
        k = 1.06 - .06 * eo(seg(t, 0, .6))
        T(c, 'Bengaluru,', 800, 170, P['accent'], s=k)
        T(c, 'SnackSeed is on\nBlinkit now.', 990, 100, P['cream'], s=k, lh=112)
        wipe(c, t, 1.95, P['bg'])
    elif t < 4.4:
        c = Canvas(P['bg'], RW, RH)
        T(c, 'Roasted & Salted', 400, 72, P['ink'], a=eo(seg(t, 2.2, 2.5)))
        T(c, 'Pumpkin Seeds', 490, 72, P['main'], a=eo(seg(t, 2.3, 2.6)))
        cut(c, 'seeds-roasted-cutout.webp', 540, 960 + math.sin((t - 2.4) * 2.2) * 10, 720 * eb(seg(t, 2.3, 2.9)))
        T(c, 'Order on Blinkit, eat today.', 1420, 48, P['main'], kind='m', a=eo(seg(t, 2.9, 3.3)))
        wipe(c, t, 4.15, P['main'])
    elif t < 6.5:
        c = Canvas(P['main'], RW, RH)
        T(c, 'Just 2', 720, 170, P['accent'], s=eb(seg(t, 4.45, 4.85)))
        T(c, 'ingredients.', 880, 110, P['cream'], s=eb(seg(t, 4.8, 5.2)))
        T(c, 'Pumpkin seeds + salt.\nSand-roasted, never fried.', 1090, 44, P['cream'], kind='m', weight=600,
          a=.85 * eo(seg(t, 5.3, 5.7)), lh=60)
        wipe(c, t, 6.25, P['bg'])
    elif t < 8.4:
        c = Canvas(P['bg'], RW, RH)
        T(c, 'Search on Blinkit:', 600, 64, P['ink'], a=eo(seg(t, 6.5, 6.8)))
        d = eb(seg(t, 6.7, 7.1))
        if d > .01:
            c.rr(110, 680, 860, 130, 65, fill=P['card'], outline=P['main'], alpha=min(1, d))
            T(c, '🔍  roasted pumpkin seeds' if False else 'roasted pumpkin seeds', 765, 56, P['main'], kind='m', weight=800, s=d)
        T(c, '9 g protein per 30 g handful\n(typical value)', 980, 42, P['muted'], kind='m', weight=600, a=eo(seg(t, 7.2, 7.5)), lh=56)
        T(c, 'Tag a Bengaluru friend', 1260, 60, P['main'], a=eo(seg(t, 7.6, 7.95)))
    else:
        c = Canvas(P['bg'], RW, RH)
        a = eo(seg(t, 8.4, 8.75))
        cut(c, 'seeds-roasted-cutout.webp', 540, 700 + 30 * (1 - a), 680, a=a)
        b = eo(seg(t, 8.65, 9.0))
        T(c, 'Now on Blinkit · Bengaluru', 1130, 58, P['ink'], a=b)
        T(c, 'select areas', 1200, 36, P['main'], kind='m', weight=700, a=b)
        d = eo(seg(t, 8.9, 9.25))
        T(c, 'Rest of India:', 1300, 34, P['muted'], kind='m', weight=600, a=d)
        if d > .01:
            c.rr(540 - 170, 1340, 340, 92, 46, fill=P['main'], alpha=d)
            T(c, 'BYBRVE.COM', 1400, 40, '#FFFFFF', kind='m', a=d)
        T(c, 'Free delivery · Cash on Delivery', 1500, 32, P['muted'], kind='m', weight=600, a=d)
    return c.im.convert('RGB')

week2.REELS['seeds-blinkit-bengaluru-reel'] = (reel, 10.5, dict(bpm=96, key=2, prog='bright', seed=11))
if __name__ == '__main__':
    if sys.argv[1:] == ['frames']:
        for tt in [0.0, 1.0, 3.4, 5.9, 7.9, 10.0]:
            reel(tt).resize((540, 960)).save(f'/tmp/claude-0/blr_{tt}.png')
    else:
        print(week2.render_reel('seeds-blinkit-bengaluru-reel'))
