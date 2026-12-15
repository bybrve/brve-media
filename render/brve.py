"""Brve Instagram renderer (Pillow). Same look as bybrve.com: Fraunces 800 + Manrope.
Coordinates match the original canvas designs (1080x1350 posts, 1080x1920 reels)."""
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
IMG = ROOT / "sources" / "img"
W, H, M = 1080, 1350, 88

GHEE = dict(bg='#F5EFE3', card='#FFFDF8', main='#0E5A4F', ink='#1B1B18', accent='#D6961B', muted='#5F5A4F',
            line='#E2D8C4', blue='#2F4FA3', red='#A63A2B', light='#F3C969', label='GHRITA BY BRVE')
SEEDS = dict(bg='#F2EEF7', card='#FFFFFF', main='#3B2466', ink='#21163A', accent='#8DC63F', muted='#5D5370',
             line='#E4DDF0', dark2='#2C1A4F', cream='#F7F3EC', label='SNACKSEED BY BRVE')


@lru_cache(maxsize=256)
def font(kind, weight, size):
    if kind in ('k', 'g', 'd'):
        fn = {'k': 'NotoSansKannada.ttf', 'g': 'NotoSansGujarati.ttf', 'd': 'NotoSansDevanagari.ttf'}[kind]
        f = ImageFont.truetype(str(FONTS / fn), size, layout_engine=ImageFont.Layout.RAQM)
        f.set_variation_by_axes([weight, 100])
        return f
    if kind == 's':
        f = ImageFont.truetype(str(FONTS / 'Fraunces.ttf'), size)
        f.set_variation_by_axes([min(144, max(9, size)), weight, 0, 0])
    else:
        f = ImageFont.truetype(str(FONTS / 'Manrope.ttf'), size)
        f.set_variation_by_axes([weight])
    return f


@lru_cache(maxsize=64)
def img(name):
    im = Image.open(IMG / name)
    im = ImageOps.exif_transpose(im)
    return im.convert('RGBA')


def hexa(c, a=1.0):
    c = c.lstrip('#')
    r, g, b = int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)
    return (r, g, b, int(255 * a))


class Canvas:
    def __init__(self, bg, w=W, h=H):
        self.w, self.h = w, h
        self.im = Image.new('RGBA', (w, h), hexa(bg))

    # ---- text ----
    def wrap(self, text, f, mw):
        out = []
        for para in text.split('\n'):
            line = ''
            for word in para.split(' '):
                t = (line + ' ' + word) if line else word
                if f.getlength(t) > mw and line:
                    out.append(line); line = word
                else:
                    line = t
            out.append(line)
        return out

    def text(self, t, y, kind='m', weight=500, size=30, color='#000', x=M, mw=None, lh=0, align='l', ls=0, alpha=1.0):
        f = font(kind, weight, size)
        mw = mw or (self.w - 2 * M)
        lines = self.wrap(t, f, mw)
        layer = Image.new('RGBA', self.im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        fill = hexa(color, alpha) if color.startswith('#') else color
        anchor = {'l': 'ls', 'r': 'rs', 'c': 'ms'}[align]
        for i, s in enumerate(lines):
            yy = y + i * lh
            if ls:
                # manual tracking
                total = sum(f.getlength(ch) for ch in s) + ls * (len(s) - 1)
                xx = x if align == 'l' else (x - total if align == 'r' else x - total / 2)
                for ch in s:
                    d.text((xx, yy), ch, font=f, fill=fill, anchor='ls')
                    xx += f.getlength(ch) + ls
            else:
                d.text((x, yy), s, font=f, fill=fill, anchor=anchor)
        self.im.alpha_composite(layer)
        return y + (len(lines) - 1) * lh

    # ---- shapes ----
    def rr(self, x, y, w, h, r, fill=None, outline=None, alpha=1.0):
        layer = Image.new('RGBA', self.im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.rounded_rectangle([x, y, x + w, y + h], r, fill=hexa(fill, alpha) if fill else None,
                            outline=hexa(outline) if outline else None, width=2)
        self.im.alpha_composite(layer)

    def circle(self, cx, cy, r, fill):
        d = ImageDraw.Draw(self.im)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=hexa(fill))

    def photo(self, name, x, y, w, h, r=36, fx=.5, fy=.5, bg=None, zoom=1.0, keep_top=1.0, contain=False):
        src = img(name)
        if keep_top < 1:
            src = src.crop((0, 0, src.width, int(src.height * keep_top)))
        if contain:
            s = min(w / src.width, h / src.height) * zoom
            nw, nh = int(src.width * s), int(src.height * s)
            tile = Image.new('RGBA', (w, h), hexa(bg or '#FFFFFF'))
            tile.alpha_composite(src.resize((nw, nh), Image.LANCZOS), ((w - nw) // 2, (h - nh) // 2))
        else:
            s = max(w / src.width, h / src.height) * zoom
            sw, sh = w / s, h / s
            box = ((src.width - sw) * fx, (src.height - sh) * fy, (src.width - sw) * fx + sw, (src.height - sh) * fy + sh)
            tile = src.resize((w, h), Image.LANCZOS, box=box)
            if bg:
                base = Image.new('RGBA', (w, h), hexa(bg)); base.alpha_composite(tile); tile = base
        mask = Image.new('L', (w, h), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
        self.im.paste(tile, (x, y), mask)

    def pill(self, t, x, y, bg, fg, size=22):
        f = font('m', 800, size)
        tw = sum(f.getlength(ch) for ch in t) + 1.5 * (len(t) - 1)
        w = int(tw + 48); h = size + 30
        self.rr(x, y, w, h, h // 2, fill=bg)
        self.text(t, y + size + 8, 'm', 800, size, fg, x=x + 24, ls=1.5, mw=4000)
        return w

    def pill_right(self, t, bg, fg, size=26):
        f = font('m', 800, size)
        tw = sum(f.getlength(ch) for ch in t) + 1.5 * (len(t) - 1)
        w = int(tw + 48)
        self.pill(t, self.w - M - w, self.h - 70 - (size + 30), bg, fg, size)

    def check(self, t, x, y, color, size=30, tc='#1B1B18'):
        d = ImageDraw.Draw(self.im)
        d.line([(x, y - 10), (x + 10, y), (x + 28, y - 22)], fill=hexa(color), width=5, joint='curve')
        self.text(t, y, 'm', 600, size, tc, x=x + 48, mw=self.w)

    def logo(self, x, y, w, dark=False, alpha=1.0, center=False):
        lg = img('logo.webp')
        h = int(w * lg.height / lg.width)
        lg = lg.resize((w, h), Image.LANCZOS)
        if dark:
            r, g, b, a = lg.split()
            inv = Image.merge('RGB', (r, g, b)).point(lambda v: 255 - v)
            lg = Image.merge('RGBA', (*inv.split(), a))
        if alpha < 1:
            a = lg.split()[3].point(lambda v: int(v * alpha)); lg.putalpha(a)
        if center:
            x = (self.w - w) // 2
        self.im.alpha_composite(lg, (int(x), int(y)))
        return h

    def frame(self, n, tot, P, dark=False):
        fg = (P.get('cream', '#F5EFE3') if P is GHEE else P['accent']) if dark else P['main']
        if P is GHEE and dark:
            fg = '#F5EFE3'
        self.text(P['label'], 96, 'm', 800, 22, fg, ls=4, mw=4000)
        self.text(f'{n}/{tot}', 96, 'm', 700, 24, '#F5EFE3' if dark else P['muted'], x=self.w - M, align='r', alpha=.75 if dark else 1)
        lw = 112
        lg = img('logo.webp'); lh = lw * lg.height / lg.width
        self.logo(M, self.h - 70 - lh, lw, dark=dark)
        if n < tot:
            self.text('Swipe →', self.h - 78, 'm', 700, 24, '#F5EFE3' if dark else P['muted'], x=self.w - M, align='r', alpha=.8 if dark else 1)

    def save(self, path, quality=95):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.im.convert('RGB').save(path, 'JPEG', quality=quality, subsampling=0)
        return path
