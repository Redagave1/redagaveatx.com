"""Cuts banner files for a project page from one full-size original photo.

    python3 .claude/service-pages/cut_banner.py <original> <out dir> <base name> <x fraction> <y fraction> [--tall]

Writes (WebP, EXIF and GPS dropped):
  <base>-wide-1600.webp, <base>-wide-2400.webp   a 3:2 band across the full width, for wide screens ("hero_wide" in proj_lib)
  with --tall also:
  <base>-tall-800.webp, <base>-tall-1200.webp    an upright 3:4 file for phones (the whole photo if it is upright already,
                                                 or a full-height cut out of a horizontal photo)

x and y are the page's object-position fractions (hero_pos "50% 38%" is 0.5 0.38). The band starts at
(H - W/1.5) * y and the upright cut at (W - H*0.75) * x, so every screen shows the same part of the photo that
object-position would have picked from the uncut photo.

Why: the banner fills the screen and CSS zooms it a further 1.12. A 1200-wide file is stretched about 1.7 times on a
2000-wide screen (Jensen, 2026-12-05: "it still looks grainy"). A 916-wide original is too small to help; ask for a bigger one.
Needs Pillow: /Library/Frameworks/Python.framework/Versions/3.14/bin/python3
"""
import sys, os
from PIL import Image, ImageOps


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    tall = "--tall" in sys.argv
    src, out, base, px, py = args[0], args[1], args[2], float(args[3]), float(args[4])
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")   # new pixels only: no EXIF, no GPS
    W, H = im.size
    assert W >= 2400, f"original is only {W} px wide; a wide banner needs 2400"
    hc = min(H, round(W / 1.5))
    top = round((H - hc) * py)
    band = im.crop((0, top, W, top + hc))
    for w, q in ((2400, 78), (1600, 80)):
        f = os.path.join(out, f"{base}-wide-{w}.webp")
        band.resize((w, round(w * hc / W)), Image.LANCZOS).save(f, "WEBP", quality=q, method=6)
        print(f, os.path.getsize(f) // 1024, "KB")
    if tall:
        wc = min(W, round(H * 0.75))
        left = round((W - wc) * px)
        up = im.crop((left, 0, left + wc, H))
        for w, q in ((1200, 82), (800, 80)):
            f = os.path.join(out, f"{base}-tall-{w}.webp")
            up.resize((w, round(w * H / wc)), Image.LANCZOS).save(f, "WEBP", quality=q, method=6)
            print(f, os.path.getsize(f) // 1024, "KB")


main()
