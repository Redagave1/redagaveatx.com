#!/usr/bin/env python3
"""Write the gallery page's photo tiles as real <img> tags in gallery.html.

Run from the repo root after adding or removing a gallery photo:
    python3 .claude/geo-plan/build_gallery_tiles.py
    python3 .claude/geo-plan/build_image_sitemap.py

The photo list lives in .claude/geo-plan/gallery.json: one entry per photo,
{"file": "IMG_0591.webp", "alt": "what the photo shows, in Austin"}.
To add a photo: put the full-size file and a 600 pixel wide "-600.webp" copy in
images/gallery/, add its entry to gallery.json, then run this script.

Why real tags: the page used to build its tiles by script, 16 at a time in a
random order, so a search engine saw a different 16 photos on every visit and
never the rest. Now every photo is in the HTML with its own description. The
script on the page only decides how many are shown (16, then 16 more per click).

Order: the LEAD photos open the page (one from each signature project), the
rest follow in a fixed shuffled order so photos of one project do not cluster.
"""
import json, os, random, sys
from html import escape
from urllib.parse import quote

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is needed: use /Library/Frameworks/Python.framework/Versions/3.14/bin/python3')

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'gallery.json')
PAGE = 'gallery.html'
START = '<!-- G-TILES:START built by .claude/geo-plan/build_gallery_tiles.py, do not edit by hand -->'
END = '<!-- G-TILES:END -->'
EAGER = 4

LEAD = [
    'triangle-planter-light-rim-5.webp',
    'Frame-08-06-2026-09-37-44.webp',
    'IMG_9683.webp',
    'IMG_6356.webp',
    'IMG_9107.webp',
    '1707 Ulit Ave-031-Kieran Reeves Photography [MLS].webp',
    'IMG_8855.webp',
    'IMG_8512.webp',
    'IMG_9440.webp',
    'IMG_0851.webp',
    'IMG_9999.webp',
    'IMG_8339.webp',
    'IMG_8668.webp',
    'DSC03818.webp',
    'IMG_5344.webp',
    '1707 Ulit Ave-033-Kieran Reeves Photography [MLS] (1).webp',
]


def main():
    photos = json.load(open(DATA, encoding='utf-8'))
    by_file = {p['file']: p for p in photos}
    missing = [f for f in LEAD if f not in by_file]
    if missing:
        sys.exit('LEAD photo not in gallery.json: %s' % missing)
    rest = [p for p in photos if p['file'] not in LEAD]
    random.Random(2026).shuffle(rest)
    ordered = [by_file[f] for f in LEAD] + rest

    tiles, skipped = [], []
    for p in ordered:
        full = os.path.join('images/gallery', p['file'])
        if not os.path.isfile(full):
            skipped.append(p['file'])
            continue
        thumb = full[:-5] + '-600.webp'
        if not os.path.isfile(thumb):
            thumb = full
        with Image.open(thumb) as im:
            w, h = im.size
        n = len(tiles)
        lazy = '' if n < EAGER else ' loading="lazy"'
        tiles.append(
            '<a class="g-item" href="%s"><img src="%s" alt="%s"%s decoding="async" width="%d" height="%d">'
            '<span class="g-item-ov"></span><span class="g-item-gold"></span></a>'
            % (quote(full), quote(thumb), escape(p['alt'], quote=True), lazy, w, h))

    html = open(PAGE, encoding='utf-8').read()
    a, b = html.find(START), html.find(END)
    if a < 0 or b < 0:
        sys.exit('markers not found in gallery.html')
    html = html[:a] + START + '\n' + '\n'.join(tiles) + '\n' + html[b:]
    open(PAGE, 'w', encoding='utf-8').write(html)
    print('gallery.html: %d photo tiles written' % len(tiles))
    if skipped:
        print('skipped, file not found: %s' % ', '.join(skipped))


if __name__ == '__main__':
    main()
