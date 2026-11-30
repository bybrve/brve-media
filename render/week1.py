"""Week 1 (2–7 Dec 2026) carousels."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from brve import Canvas, GHEE as G, SEEDS as S, M, W, H

OUT = Path(__file__).resolve().parent.parent / 'media' / '2026-12'


def result(c, y, head, hc, body):
    c.rr(M, y, W - 2 * M, 148, 28, fill=G['card'], outline=G['line'])
    c.text(head, y + 64, 's', 800, 40, hc, x=M + 36)
    c.text(body, y + 112, 'm', 500, 30, G['muted'], x=M + 36, mw=W - 2 * M - 72, lh=40)


def ghee_check():
    s = []
    c = Canvas(G['bg']); c.frame(1, 7, G)
    c.text('Is your ghee\nreally ghee?', 250, 's', 800, 112, G['ink'], lh=118)
    c.text('3 checks that tell you. One you can do tonight.', 520, 'm', 600, 36, G['muted'], lh=48)
    c.photo('ghee-open-jar.webp', M, 600, W - 2 * M, 560, 36, fy=.3)
    c.pill('SAVE THIS FOR YOUR NEXT JAR', M + 28, 628, G['accent'], '#FFFFFF'); s.append(c)

    c = Canvas(G['bg']); c.frame(2, 7, G)
    c.text('01', 340, 's', 800, 190, G['accent'])
    c.text('The starch check', 470, 's', 800, 84, G['ink'])
    c.text('Melt 1 teaspoon of ghee. Add 2–3 drops of tincture of iodine.', 560, 'm', 500, 40, G['ink'], lh=56)
    result(c, 720, 'Turns blue', G['blue'], 'Starch (like mashed potato) has been mixed in.')
    result(c, 896, 'No change', G['main'], 'It passes this check.')
    c.text('Source: FSSAI’s DART home-test booklet', 1120, 'm', 600, 24, G['muted']); s.append(c)

    c = Canvas(G['bg']); c.frame(3, 7, G)
    c.text('02', 340, 's', 800, 190, G['accent'])
    c.text('The grain check', 470, 's', 800, 84, G['ink'])
    c.text('Keep a spoon of ghee in the fridge for 2–3 hours. Bilona ghee sets grainy (danedar), like the top of this jar.', 560, 'm', 500, 38, G['ink'], lh=54)
    c.photo('ghee-open-jar.webp', M, 760, W - 2 * M, 300, 28, fx=.45, fy=.12)
    c.text('A smooth, waxy block is a reason to ask questions. It’s a hint, not proof.', 1120, 'm', 600, 30, G['muted'], lh=42); s.append(c)

    c = Canvas(G['bg']); c.frame(4, 7, G)
    c.text('03', 340, 's', 800, 190, G['accent'])
    c.text('The vanaspati check\nneeds a lab', 470, 's', 800, 80, G['ink'], lh=88)
    c.text('Vanaspati sold in India must contain sesame oil. In the Baudouin test, sesame oil turns the sample pink-red. So a lab can catch vanaspati mixed into ghee.', 650, 'm', 500, 36, G['ink'], lh=52)
    c.rr(M, 830, W - 2 * M, 170, 28, fill='#FBE9E4')
    c.text('It uses strong acid. Don’t try it at home. Ask your brand for its lab result instead.', 892, 'm', 700, 31, G['red'], x=M + 36, mw=W - 2 * M - 72, lh=44); s.append(c)

    c = Canvas(G['bg']); c.frame(5, 7, G)
    c.text('And one myth.', 330, 'm', 700, 34, G['accent'])
    c.text('Golden colour\nproves nothing.', 450, 's', 800, 104, G['ink'], lh=112)
    c.text('Colour can be matched with added dye. A deep yellow jar tells you how it looks, not what’s inside.', 720, 'm', 500, 38, G['ink'], lh=54)
    for i, col in enumerate(['#F6D365', '#EDB93A', '#D6961B']):
        c.circle(M + 80 + i * 190, 1000, 72, col)
        c.text('?', 1022, 's', 800, 64, '#1B1B18', x=M + 80 + i * 190, align='c', alpha=.55)
    c.text('That’s why “added colour” is a line on our lab report.', 1150, 'm', 600, 30, G['muted'], lh=42); s.append(c)

    c = Canvas(G['main']); c.frame(6, 7, G, dark=True)
    c.text('Our ghee, tested\nby an NABL lab', 250, 's', 800, 84, '#F5EFE3', lh=92)
    rows = [('Milk fat', '99.90%'), ('Moisture', '0.10%'), ('Free fatty acids', '0.25%'), ('BR reading at 40°C', '42.1'),
            ('Baudouin test (vanaspati)', 'Negative'), ('Added colour', 'Absent')]
    for i, (k, v) in enumerate(rows):
        y = 470 + i * 100
        c.rr(M, y + 34, W - 2 * M, 2, 0, fill='#F5EFE3', alpha=.18)
        c.text(k, y, 'm', 600, 34, '#F5EFE3', alpha=.85)
        c.text(v, y + 4, 's', 800, 44, G['light'], x=W - M, align='r')
    c.text('NABL-accredited lab · Report S/3749/2026/A · Sep 2026', 1130, 'm', 600, 24, '#F5EFE3', alpha=.8); s.append(c)

    c = Canvas(G['bg']); c.frame(7, 7, G)
    c.text('Send this to\nwhoever buys the\nghee at home.', 240, 's', 800, 92, G['ink'], lh=100)
    c.rr(M, 580, W - 2 * M, 520, 36, fill=G['card'], outline=G['line'])
    c.photo('ghee-500-cutout.webp', M + 24, 604, 400, 472, 24, bg='#FFFFFF', contain=True)
    tx = M + 460
    c.text('Ghrita A2 Gir Cow\nBilona Ghee', 680, 's', 800, 40, G['ink'], x=tx, lh=46, mw=420)
    c.text('500 ml ₹999  ·  1 L ₹1,999', 800, 'm', 800, 30, G['main'], x=tx, mw=440)
    c.check('Free delivery, India', tx, 880, G['main'], 28); c.check('Cash on Delivery', tx, 940, G['main'], 28); c.check('Glass jar, no plastic', tx, 1000, G['main'], 28)
    c.pill_right('SHOP AT BYBRVE.COM', G['main'], '#FFFFFF', 26); s.append(c)
    return s


def ghee_teaspoon():
    s = []
    c = Canvas(G['bg']); c.frame(1, 6, G)
    c.text('₹999 for 500 ml\nof ghee?', 250, 's', 800, 108, G['ink'], lh=116)
    c.text('Here’s what it really costs you, per spoon.', 520, 'm', 600, 36, G['muted'], lh=48)
    c.photo('ghee-thali.webp', M, 600, W - 2 * M, 560, 36); s.append(c)

    c = Canvas(G['bg']); c.frame(2, 6, G)
    c.text('One 500 ml jar holds about', 380, 'm', 600, 40, G['muted'])
    c.text('90', 740, 's', 800, 360, G['accent'])
    c.text('teaspoons', 860, 's', 800, 84, G['ink'])
    c.text('500 ml of ghee ≈ 455 g. One teaspoon ≈ 5 g.', 1080, 'm', 500, 32, G['muted']); s.append(c)

    c = Canvas(G['bg']); c.frame(3, 6, G)
    c.text('₹999 ÷ 90 teaspoons =', 380, 'm', 600, 40, G['muted'])
    c.text('₹11', 740, 's', 800, 360, G['accent'])
    c.text('a teaspoon', 860, 's', 800, 84, G['ink'])
    c.text('On your roti, dal or khichdi. Every day.', 1060, 'm', 500, 36, G['ink']); s.append(c)

    c = Canvas(G['bg']); c.frame(4, 6, G)
    c.text('Why it costs\nmore to make', 260, 's', 800, 96, G['ink'], lh=104)
    for i, (a, b) in enumerate([('25–30 litres', 'of A2 Gir cow milk for every 1 litre of ghee'), ('Curd first', 'then hand-churned the Bilona way'),
                                ('Slow-cooked', 'and packed in glass, never plastic')]):
        y = 540 + i * 190
        c.rr(M, y, W - 2 * M, 160, 28, fill=G['card'], outline=G['line'])
        c.text(a, y + 70, 's', 800, 48, G['main'], x=M + 36)
        c.text(b, y + 120, 'm', 500, 30, G['muted'], x=M + 36)
    s.append(c)

    c = Canvas(G['main']); c.frame(5, 6, G, dark=True)
    c.text('Tested,\nnot promised.', 260, 's', 800, 104, '#F5EFE3', lh=112)
    for i, (a, b) in enumerate([('99.90%', 'milk fat'), ('Negative', 'Baudouin test (no vanaspati)'), ('Absent', 'added colour')]):
        y = 600 + i * 160
        c.text(a, y, 's', 800, 72, G['light'])
        c.text(b, y + 48, 'm', 600, 30, '#F5EFE3', alpha=.85)
    c.text('NABL-accredited lab report', 1150, 'm', 700, 24, '#F5EFE3'); s.append(c)

    c = Canvas(G['bg']); c.frame(6, 6, G)
    c.text('Start with\n500 ml.', 250, 's', 800, 108, G['ink'], lh=116)
    c.rr(M, 470, W - 2 * M, 240, 32, fill=G['card'], outline=G['line'])
    c.photo('ghee-500-cutout.webp', M + 20, 490, 200, 200, 20, bg='#FFFFFF', contain=True)
    c.text('A2 Gir Cow Bilona Ghee', 565, 's', 800, 38, G['ink'], x=M + 250, mw=600)
    c.text('500 ml ₹999  ·  1 L ₹1,999', 625, 'm', 800, 30, G['main'], x=M + 250)
    c.rr(M, 740, W - 2 * M, 200, 32, fill=G['main'])
    c.text('Ghee 500 ml + Roasted Pumpkin Seeds', 815, 's', 800, 34, '#F5EFE3', x=M + 36)
    c.text('Combo ₹1,299  ·  you save ₹149', 880, 'm', 800, 32, G['light'], x=M + 36)
    c.check('Free delivery across India', M, 1010, G['main'], 30); c.check('Cash on Delivery available', M, 1070, G['main'], 30)
    c.pill_right('SHOP AT BYBRVE.COM', G['main'], '#FFFFFF', 26); s.append(c)
    return s


def seeds_4pm():
    s = []
    c = Canvas(S['main']); c.frame(1, 6, S, dark=True)
    c.text('Your 4 PM snack,\nupgraded.', 250, 's', 800, 104, S['cream'], lh=112)
    c.text('What one handful of roasted pumpkin seeds gives you.', 500, 'm', 600, 36, S['cream'], lh=48, alpha=.8)
    c.photo('review-seeds-hand.jpeg', M, 610, W - 2 * M, 560, 36, fy=.45, keep_top=.85)
    c.pill('SAVE FOR YOUR NEXT SNACK BREAK', M + 28, 638, S['accent'], S['dark2']); s.append(c)

    c = Canvas(S['bg']); c.frame(2, 6, S)
    c.text('In one 30 g handful', 340, 'm', 700, 40, S['muted'])
    c.text('9 g', 640, 's', 800, 320, S['main'])
    c.text('plant protein', 820, 's', 800, 84, S['ink'])
    c.rr(M, 880, W - 2 * M, 150, 28, fill=S['card'])
    c.text('About 18% of what an adult needs in a day, from seeds and a pinch of salt.', 942, 'm', 600, 30, S['ink'], x=M + 36, mw=W - 2 * M - 72, lh=42)
    c.text('Typical values per 30 g, from our nutrition page.', 1130, 'm', 600, 24, S['muted']); s.append(c)

    c = Canvas(S['bg']); c.frame(3, 6, S)
    c.text('And in the same handful', 360, 'm', 700, 40, S['muted'])
    c.text('165 mg', 640, 's', 800, 250, S['main'])
    c.text('magnesium', 770, 's', 800, 84, S['ink'])
    c.rr(M, 850, W - 2 * M, 150, 28, fill=S['card'])
    c.text('Around 44% of a day’s magnesium. Pumpkin seeds are one of the richest everyday sources.', 912, 'm', 600, 30, S['ink'], x=M + 36, mw=W - 2 * M - 72, lh=42)
    c.text('Typical values per 30 g, from our nutrition page.', 1130, 'm', 600, 24, S['muted']); s.append(c)

    c = Canvas(S['main']); c.frame(4, 6, S, dark=True)
    c.text('Just 2\ningredients.', 270, 's', 800, 120, S['cream'], lh=128)
    c.rr(M, 470, W - 2 * M, 170, 32, fill='#FFFFFF', alpha=.08)
    c.text('Pumpkin seeds + salt', 575, 's', 800, 60, S['accent'], x=M + 40)
    for i, t in enumerate(['Slow-roasted, never fried', 'No artificial colour or flavour', 'No added preservatives', '0 g trans fat']):
        c.check(t, M, 760 + i * 80, S['accent'], 34, S['cream'])
    s.append(c)

    c = Canvas(S['bg']); c.frame(5, 6, S)
    c.text('4 ways to eat\nthem daily', 260, 's', 800, 100, S['ink'], lh=108)
    for i, (a, b) in enumerate([('At 4 PM', 'a handful with your chai'), ('On top', 'of salad, raita or curd'), ('Stirred in', 'to poha, upma or khichdi'), ('On the go', 'a small dabba in your bag')]):
        y = 470 + i * 165
        c.rr(M, y, W - 2 * M, 140, 28, fill=S['card'])
        c.text(a, y + 62, 's', 800, 44, S['main'], x=M + 36)
        c.text(b, y + 108, 'm', 500, 30, S['muted'], x=M + 36)
    s.append(c)

    c = Canvas(S['bg']); c.frame(6, 6, S)
    c.text('Try a jar.', 240, 's', 800, 112, S['ink'])
    c.rr(M, 320, W - 2 * M, 420, 36, fill=S['card'])
    c.photo('seeds-roasted-cutout.webp', M + 20, 340, 380, 380, 24, bg='#FFFFFF', contain=True)
    tx = M + 430
    c.text('SnackSeed Roasted\nPumpkin Seeds', 420, 's', 800, 40, S['ink'], x=tx, lh=46, mw=440)
    c.text('250 g  ₹449', 540, 'm', 800, 34, S['main'], x=tx)
    c.text('2 jars ₹749  ·  3 jars ₹1,099', 600, 'm', 700, 28, S['muted'], x=tx, mw=460)
    c.rr(M, 780, W - 2 * M, 170, 32, fill=S['main'])
    c.text('With A2 Gir cow ghee 500 ml', 850, 's', 800, 34, S['cream'], x=M + 36)
    c.text('Combo ₹1,299  ·  you save ₹149', 910, 'm', 800, 32, S['accent'], x=M + 36)
    c.check('Free delivery across India', M, 1030, S['main'], 30, S['ink']); c.check('Cash on Delivery available', M, 1090, S['main'], 30, S['ink'])
    c.pill_right('SHOP AT BYBRVE.COM', S['main'], '#FFFFFF', 26); s.append(c)
    return s


if __name__ == '__main__':
    for name, fn in [('ghee-check', ghee_check), ('ghee-teaspoon', ghee_teaspoon), ('seeds-4pm', seeds_4pm)]:
        for i, c in enumerate(fn(), 1):
            print(c.save(OUT / name / f'{i:02d}.jpg'))
