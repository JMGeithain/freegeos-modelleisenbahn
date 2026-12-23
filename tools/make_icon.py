#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole von Modelleisenbahn, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: ein Gleisoval mit einer roten Dampflok davor.
Dokumentsymbol: ein Gleisoval mit Weiche auf einem Blatt mit Eselsohr und
zwei Blaettern dahinter.
Werkzeuge: 19x15-Bilder, unten als Zeichenbild (ein Buchstabe je Punkt).

Erzeugt Modelleisenbahn/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BROWN, LGRAY, DGRAY, LBLUE, LCYAN, YELLOW, WHITE = 0, 6, 7, 8, 9, 11, 14, 15


def new(w, h):
    return [[T] * w for _ in range(h)]


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(max(0, y0), min(len(img), y1)):
        for x in range(max(0, x0), min(len(img[0]), x1)):
            img[y][x] = c


def oval(img, x0, y0, w, h, t):
    """Gleisoval in das Feld x0,y0,w,h: zwei Schienen im Abstand t auf
    grauer Bettung, mit Schwellen"""
    r = h / 2.0
    for y in range(max(0, y0 - 2), min(len(img), y0 + h + 2)):
        for x in range(max(0, x0 - 2), min(len(img[0]), x0 + w + 2)):
            cx = min(max(x + .5, x0 + r), x0 + w - r)
            d = math.hypot(x + .5 - cx, y + .5 - (y0 + r))
            e = d - (r - t / 2.0 - 1)            # Abstand von der Gleismitte
            if abs(e) > t / 2.0 + 1.2:
                continue
            if t > 1 and t / 2.0 - .5 <= abs(e) < t / 2.0 + .5:
                img[y][x] = BLACK
            elif t <= 1:
                img[y][x] = BLACK if abs(e) < .8 else img[y][x]
            else:
                img[y][x] = LGRAY if (x + y) % 3 else DGRAY


LOK = """
...........................
....rr.....................
....rr.......bbbbbbbbbb....
...rrrr......bbbbbbbbbb....
....##....#...b......b.....
....##...###..b.cccc.b.....
...############.cccc.b.....
..#############.cccc.b.....
..#ggggggggggg########.....
..#ggggggggggg########.....
..#############rrrrrrrr....
.rrrrrrrrrrrrrrrrrrrrrr....
.rr.rrrr.rrrr.rrrr.##......
r..r####r####r####r##r.....
...r#yy#r#yy#r#yy#r..r.....
...r####r####r####r........
....rrrr.rrrr.rrrr.........
###########################"""


def lok(img, x0, y0, f=1.0):
    """Dampflok von der Seite, f = Verkleinerung"""
    rows = LOK.strip('\n').split('\n')
    H, W = len(rows), max(len(r) for r in rows)
    for y in range(int(H * f)):
        for x in range(int(W * f)):
            r = rows[min(H - 1, int(y / f))].ljust(W, '.')
            c = r[min(W - 1, int(x / f))]
            if c != '.' and 0 <= y0 + y < len(img) and 0 <= x0 + x < len(img[0]):
                img[y0 + y][x0 + x] = CH[c]


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    if W >= 64:
        oval(img, 3, 2, 58, 34, 4)
        lok(img, 19, 9)
    elif W >= 48:
        oval(img, 2, 1, 44, 27, 3)
        lok(img, 13, 7, .8)
    elif W >= 32:
        oval(img, 1, 1, 30, 18, 2)
        lok(img, 9, 5, .52)
    else:
        lok(img, 0, 2, .55)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear, t = {
        64: (4, 8, 48, 31, 4, 6, 3), 48: (3, 6, 36, 23, 3, 5, 2),
        32: (2, 4, 25, 15, 2, 4, 1), 15: (0, 4, 11, 11, 2, 3, 1)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    m = ear // 2 + 1
    if W > 15:
        oval(img, fx + m, fy + ear, fw - 2 * m - 1, fh - ear - m + 1, t)
    else:
        oval(img, 1, 8, 9, 6, 1)
    if W >= 48:                                  # Haus und Baum in der Mitte
        cx, cy = fx + fw // 2, fy + ear + (fh - ear) // 2 - 1
        rect(img, cx - 7, cy - 2, cx, cy + 3, 4)
        rect(img, cx + 3, cy - 2, cx + 7, cy + 2, 2)
    return img


# Werkzeugbilder: . durchsichtig, # schwarz, g dunkelgrau, h hellgrau,
# b blau, c hellblau, r rot, o braun, w weiss, y gelb
CH = {'.': T, '#': BLACK, 'n': 2, 'g': DGRAY, 'h': LGRAY, 'b': LBLUE, 'c': LCYAN,
      'r': 4, 'o': BROWN, 'w': WHITE, 'y': YELLOW}
TOOLS = {
 'GToolTrack': """
...................
...................
...................
.o..o..o..o..o..o..
.###############...
.o..o..o..o..o..###
.o..o..o..o..o..o..
.###############.o.
.o..o..o..o..o..###
...................
...................
.......rrrrr.......
........rrr........
.........r.........
...................""",
 'GToolFlex': """
...................
..............o....
............o..###.
...........o.##..o.
...........##..o#..
..........#o..#o...
.........#.o.#.....
.........#o.#......
......o.#..#o......
.....o.#..#.o......
..o..##.o#.........
.o###..##..........
.o..o##.o..........
.###..o............
...................""",
 'GToolBoard': """
...................
.#################.
.#yyyyyyyyyyyyyyy#.
.#yyyyyyyyyyyyyyy#.
.#yyyyyyyyyyyyyyy#.
.#yyyyyyyyyyyyyyy#.
.#yyyyyyyyyyyyyyy#.
.#yyyyyyyyyyyyyyy#.
.#################.
.#ooooooooooooooo#.
.#################.
...o...........o...
...o...........o...
...o...........o...
...................""",
 'GToolSymbol': """
...................
.......r...........
......rrr......n...
.....rrrrr....nnn..
....rrrrrrr...nnn..
...rrrrrrrrr.nnnnn.
..rrrrrrrrrrrnnnnn.
.rrrrrrrrrrrrrnnnn.
...#wwwwwww#...o...
...#wccwccw#...o...
...#wccwccw#...o...
...#wwwwoow#...o...
...#wwwwoow#...o...
.gggggggggggggggggg
...................""",
 'GToolDim': """
...................
.g...............g.
.g...............g.
.g...............g.
.g.....#..###....g.
.g....##..#......g.
.g.....#..##.....g.
.g.....#....#....g.
.g.....#.#.#.....g.
.gr.............rg.
.rrrrrrrrrrrrrrrrr.
rg.............r.g.
.g...............g.
...................
...................""",
 'GToolTurn': """
...................
...................
......bbbbbb.......
....bb......bb.....
...b..........b....
..b............b...
..b..........b.b.b.
..b...........bbb..
.bbb...........b...
b.b.b..........b...
..b............b...
...b..........b....
....bb......bb.....
......bbbbbb.......
...................""",
 'GToolAppend': """
...................
...................
.o..o..o...........
.##########...rr...
.o..o..o......rr...
.o..o..o....rrrrrr.
.##########.rrrrrr.
.o..o..o......rr...
..............rr...
...................
.gggggggggg........
...................
...................
...................
..................."""}


def tool(txt):
    rows = txt.strip('\n').split('\n')
    assert len(rows) == 15 and all(len(r) == 19 for r in rows), [len(r) for r in rows]
    return [[CH[c] if c != '.' else T for c in r] for r in rows]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole von Modelleisenbahn (durchsichtig) */\n\n']
imgs = []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        imgs.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, txt in TOOLS.items():
    img = tool(txt)
    imgs.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'Modelleisenbahn', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))

# Vorschau auf Weiss und Grau, vierfach vergroessert
W = sum(len(i[0]) * 4 + 12 for i in imgs)
prev = Image.new('RGB', (W, 360))
for r, bg in enumerate(((255, 255, 255), (170, 170, 170))):
    prev.paste(bg, (0, r * 180, W, r * 180 + 180))
    x = 6
    for i in imgs:
        im = Image.new('RGB', (len(i[0]), len(i)), bg)
        for yy, rw in enumerate(i):
            for xx, v in enumerate(rw):
                if v != T:
                    im.putpixel((xx, yy), GEOS[v])
        prev.paste(im.resize((im.width * 4, im.height * 4), Image.NEAREST), (x, r * 180 + 8))
        x += im.width * 4 + 12
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in imgs[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'modelleisenbahn-64x40.pcx'))
