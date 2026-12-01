#!/usr/bin/env python3
"""Build sitemap-images.xml from sitemap.xml and the pages' own <img> tags.

Run from the repo root after adding pages or photos:
    python3 .claude/geo-plan/build_image_sitemap.py
Every page URL in sitemap.xml is listed with the photos that page shows.
The gallery's photo tiles are real <img> tags, written by build_gallery_tiles.py.
"""
import os, re, sys
from urllib.parse import quote, unquote
from xml.sax.saxutils import escape

SITE = 'https://www.redagaveatx.com'
SKIP = ('logo', 'favicon', 'apple-touch', 'data:')

def page_file(url):
    p = url.replace(SITE, '').strip('/')
    if p == '':
        return 'index.html'
    for c in (p + '.html', p + '/index.html', p):
        if os.path.isfile(c):
            return c
    return None

def best(path):
    """Prefer the largest copy of a photo that exists on disk."""
    m = re.match(r'(.*?)-(?:600|640|800|900|1200)(\.webp|\.jpg|\.jpeg|\.png)$', path)
    if m:
        for cand in (m.group(1) + m.group(2), m.group(1) + '-1200' + m.group(2)):
            if os.path.isfile(cand):
                return cand
    return path

def images_for(f):
    h = open(f, encoding='utf-8').read()
    body = h[h.find('<body'):]
    out = []
    for tag in re.findall(r'<img\b[^>]*>', body):
        s = re.search(r'\bsrc="([^"]+)"', tag)
        if not s:
            continue
        src = unquote(s.group(1))   # file names with spaces or brackets are percent-encoded in the HTML
        if any(k in src for k in SKIP) or src.startswith('http') or "'" in src:
            continue
        path = src.lstrip('/') if src.startswith('/') else os.path.normpath(os.path.join(os.path.dirname(f), src))
        if os.path.isfile(path):
            out.append(best(path))
    if f == 'gallery.html':
        m = re.search(r'var IMAGES\s*=\s*\[(.*?)\];', h, re.S)
        if m:
            for name in re.findall(r"['\"]([^'\"]+\.webp)['\"]", m.group(1)):
                path = 'images/gallery/' + name
                if os.path.isfile(path):
                    out.append(path)
    seen, uniq = set(), []
    for p in out:
        if p not in seen:
            seen.add(p); uniq.append(p)
    return uniq

def main():
    urls = re.findall(r'<loc>([^<]+)</loc>', open('sitemap.xml', encoding='utf-8').read())
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    pages = total = 0
    for u in urls:
        f = page_file(u)
        if not f:
            continue
        imgs = images_for(f)
        if not imgs:
            continue
        pages += 1; total += len(imgs)
        lines.append('  <url><loc>%s</loc>' % escape(u))
        for p in imgs:
            lines.append('    <image:image><image:loc>%s/%s</image:loc></image:image>' % (SITE, escape(quote(p))))
        lines.append('  </url>')
    lines.append('</urlset>')
    open('sitemap-images.xml', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('pages with photos: %d, photo entries: %d' % (pages, total))

if __name__ == '__main__':
    main()
