"""Builds projects/dormarion.html (Signature Project 08, Tarrytown, Austin).

Facts: only the owner's words of 2026-12-01 (memory file project_blazyk_riverview_dormarion_facts.md):
"Dormarion had two ugly steel planters that were not level. We leveled it and then I welded a cantilever planter off it
with artichoke agaves. The cantilever planter makes an L. On the top I welded angle iron to make the planter bulkier.
There are COB lights under the angle. Also we had plasma cut address sign with copper and lights behind it."
Plus what the photos in images/projects/dormarion/ show (each one was looked at), and the company's standing steel fact
(CLAUDE.md: 1/4-inch steel only).

Not given, so never stated: the finish on the steel, the names of the large agaves, grasses and trailing plant, who set the
river rock, boulders, concrete step pads and path lights, any size or year, and the steel wall and pool in the two backyard
photos (IMG_6225, IMG_6231, not used). The address sign is "plasma cut" (the older page said CNC-cut and laser-cut).

House number: IMG_6319, IMG_6347, IMG_6350 and IMG_6359 show the address on the planter, and IMG_6363 shows it small on the
far planter. They are allowed on this page only (Jensen, 2026-11-25). The share image and the page data images do not show it,
and the house number is never typed in text or in a photo description.

THE SHELL: proj_lib.build() takes its head CSS, header, footer and scripts from projects/dormarion.html, which is this page.
So after the build this script moves the builder's added CSS into a second <style> block and checks that the first block is
unchanged. Every other project page keeps building from the same shell. Do not hand-edit the first <style> block.

The page is already registered (featured.html card, sitemap, netlify, llms.txt), so there is no register step.
Run:  python3 .claude/service-pages/make_dormarion.py .          (builds the page)
      python3 .claude/service-pages/make_dormarion.py . --cut    (first cuts the 800-wide copies, zoom bands and share image; needs Pillow)
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM

ROOT = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
D = "images/projects/dormarion/"
BLZ = "images/projects/blazyk/"

# (source, crop box x0 y0 x1 y1, output name without size suffix): bands are 1125 by 640 and 800 by 455
BANDS = [
 ("IMG_6350.webp", (0, 330, 1200, 1013), "zoom-plasma-cut-address-sign-copper"),
 ("IMG_6356.webp", (0, 900, 1200, 1583), "zoom-angle-iron-rim-cob-light"),
 ("IMG_6295.webp", (0, 60, 1200, 743), "zoom-cantilevered-planter-corner"),
]
RESIZE = ["IMG_6350", "IMG_6356", "IMG_6347"]          # 800-wide copies that did not exist yet
SHARE = ("IMG_6295.webp", (0, 90, 1200, 720), "cantilevered-steel-planter-artichoke-agaves-share.webp")   # no address in it


def cut():
    from PIL import Image
    def save(im, name, q=82):
        im.convert("RGB").save(os.path.join(ROOT, D, name), "WEBP", quality=q, method=6)
    for src, box, out in BANDS:
        im = Image.open(os.path.join(ROOT, D, src)).convert("RGB").crop(box)
        assert abs(im.width / im.height - 1125 / 640) < 0.01, (src, im.size)
        save(im.resize((1125, 640), Image.LANCZOS), out + "-1125.webp")
        save(im.resize((800, 455), Image.LANCZOS), out + "-800.webp")
    for name in RESIZE:
        im = Image.open(os.path.join(ROOT, D, name + ".webp")).convert("RGB")
        save(im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS), name + "-800.webp", q=80)
    src, box, out = SHARE
    im = Image.open(os.path.join(ROOT, D, src)).convert("RGB").crop(box)
    assert abs(im.width / im.height - 1200 / 630) < 0.01, im.size
    save(im.resize((1200, 630), Image.LANCZOS), out)
    print("cut: bands", len(BANDS), "| 800-wide copies", len(RESIZE), "| share 1")


if "--cut" in sys.argv:
    cut()

# "Dormarion" is this page's public name (the street), and the next-project link keeps the name "Blazyk".
# proj_lib refuses both as internal job names, so they are allowed for this page only.
proj_lib.BANNED = [w for w in proj_lib.BANNED if w not in ("Dormarion", "Blazyk")]
# A one-word name takes the large hero title, as on Madison. The hero photo is a daylight shot with pale river rock
# under the title, so the scrim is stronger at the bottom.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(72px,16vw,250px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.6) 0%,rgba(10,10,10,.28) 20%,rgba(10,10,10,.08) 38%,rgba(10,10,10,.2) 54%,rgba(10,10,10,.8) 80%,rgba(10,10,10,.94) 100%)}
"""


def im(alt, name, big=None):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{big or name}.webp", 1200))


def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))


FAQS = [
 ("What was in this Tarrytown front yard before Red Agave worked on it?",
  "Two steel planters that were not level. Red Agave leveled them first, then built onto them."),
 ("What is a cantilevered planter?",
  "A planter that hangs off its support with open air under it. On this project the owner of Red Agave welded a lower planter off the existing steel planter. It makes an L, and it holds artichoke agaves."),
 ("Why is angle iron welded to the top of the planter?",
  "It makes the planter bulkier. COB lights sit under the angle, so at dusk the light falls on the rock and the plants inside the planter."),
 ("How was the address sign made?",
  "It is plasma cut through the steel, with copper and lights behind it. At dusk the house number and the street name glow."),
 ("What is planted in the cantilevered planter?",
  "Artichoke agaves. It is a compact agave, so it fits a narrow planter."),
 ("Who built it?",
  "Red Agave Landscape. The owner of Red Agave welded the cantilevered planter, and the project was built by our own crew. Red Agave welds 1/4-inch steel only. Every project starts with a free consultation, and the CAD plan is included."),
]

SPEC = {
 "slug": "dormarion",
 "num": "08",
 "date": "2026-06-28",
 "modified": "2026-12-05",
 "title": "Dormarion: Cantilevered Planters, Tarrytown | Red Agave",
 "desc": "Tarrytown, Austin front yard by Red Agave: two steel planters leveled, a cantilevered L planter of artichoke agaves, COB lights, a copper address sign.",
 "og_title": "Dormarion: Cantilevered Steel Planters and a Copper Address Sign | Red Agave",
 "headline": "Dormarion: Cantilevered Steel Planter, Angle Iron Light Rim, and Plasma Cut Address Sign in Tarrytown, Austin, TX",
 "schema_desc": "A front yard in Tarrytown, Austin that had two steel planters that were not level. Red Agave Landscape leveled them, and the owner of Red Agave welded a cantilevered planter off the existing steel. The cantilevered planter makes an L and holds artichoke agaves. Angle iron welded on top makes the planter bulkier, with COB lights under the angle. The address sign is plasma cut through the steel, with copper and lights behind it. Built by Red Agave Landscape's own crew.",
 "schema_images": [D + SHARE[2], D + "IMG_6356.webp", D + "IMG_6345.webp"],
 "share": D + SHARE[2],
 "area": "Tarrytown, Austin, TX",
 "place": "Tarrytown, Austin, Texas",
 "crumb": "Dormarion",
 "h1": "Dormarion",
 "meta_a": "Residence &middot; Tarrytown, Austin, TX",
 "kicker": "Cantilevered steel planter &middot; Angle iron rim &middot; COB lights &middot; Plasma cut address sign",
 "hero": IM("Black steel planter in a front yard in Tarrytown, Austin, with large agaves and grasses in river rock on its upper level, a lower cantilevered planter of small artichoke agaves, and the house number and street name cut through the steel and glowing orange, above a bed of pale river rock and dark boulders",
            (D + "IMG_6319-tall-800.webp", 800), (D + "IMG_6319-tall-1200.webp", 1200)),
 "hero_wide": IM("Black steel planter in a front yard in Tarrytown, Austin, with large agaves and grasses in river rock on its upper level, a lower cantilevered planter of small artichoke agaves, and the house number and street name cut through the steel and glowing orange, above a bed of pale river rock and dark boulders",
                 (D + "IMG_6319-wide-1600.webp", 1600), (D + "IMG_6319-wide-2400.webp", 2400)),
 "hero_pos": "50% 46%",
 "nar_eb": "Design Intent &middot; Tarrytown, Austin",
 "h2": "Two steel planters, out of level. Now a cantilever, copper, and light.",
 "pulse": "Steel &middot; Angle Iron &middot; Copper &middot; Light",
 "paras": [
  'Red Agave Landscape rebuilt the front of this Tarrytown, Austin yard around two steel planters that were already there. The planters were not level, so we leveled them first. Then the owner of Red Agave welded a cantilevered planter off the steel, welded angle iron on top with COB lights under it, and added an address sign that is plasma cut, with copper and lights behind it. See how a project like this starts on our <a href="../services/landscape-design-austin-tx">landscape design</a> page.',
  'The <a href="../services/custom-planters-austin-tx">cantilevered planter</a> hangs off the existing steel planter, with open air under it. It makes an L: it runs along the front of the planter and turns the corner at the end. It is planted with <a href="../blog/artichoke-agave-austin-tx">artichoke agaves</a>. Red Agave welds 1/4-inch steel only.',
  'On the top, the owner welded angle iron to make the planter bulkier. <a href="../blog/cob-vs-led-landscape-lighting-austin-tx">COB lights</a> sit under the angle. At dusk the light falls on the rock and the agaves inside the planter, and the lights themselves stay out of sight under the rim. More of this work is on our <a href="../services/landscape-lighting-austin-tx">landscape lighting</a> page.',
  'The address sign is plasma cut through the steel on the end of the cantilevered planter, with copper and lights behind it. At dusk the house number and the street name glow. Dormarion is one of our projects in <a href="../locations/tarrytown-tx">Tarrytown</a>, and it was built by our own crew.',
 ],
 "figs": [
  {"im": im("Address sign cut through the end of a black cantilevered steel planter and glowing orange at dusk, with the planter overhanging its base above river rock and a strip of dark pebbles beside a concrete walk, in Tarrytown, Austin",
            "IMG_6350"),
   "cap_a": "01 &middot; Address Sign", "cap_b": "Plasma cut / copper / lights behind it"},
  {"im": im("Lower steel planter wrapping the corner of a taller black steel planter and overhanging its base, holding artichoke agaves and a trailing plant, with a dark boulder, grasses, river rock, and concrete step pads in front, in Tarrytown, Austin",
            "IMG_6295"),
   "cap_a": "02 &middot; Cantilever", "cap_b": "Welded off the steel / makes an L"},
  {"im": im("Large agave in a black steel planter filled with white river rock, seen from above at dusk, with amber light glowing from under the steel rim along the inside edges, in Tarrytown, Austin",
            "IMG_6356"),
   "cap_a": "03 &middot; Angle Iron Rim", "cap_b": "COB lights under the angle"},
  {"im": im("View along a black steel planter at dusk, with a large agave and grasses in white river rock and, beside them, a narrow lower planter of artichoke agaves in dark mulch, a boulder, path lights, and concrete step pads beyond, in Tarrytown, Austin",
            "IMG_6345"),
   "cap_a": "04 &middot; Artichoke Agaves", "cap_b": "In the cantilevered planter"},
 ],
 "build": {
  "eb": "The Build",
  "h2": "Two planters, leveled. <em>Tarrytown.</em>",
  "stacks": [
   {"base": IM("Front yard at dusk in Tarrytown, Austin, with two black steel planters, each with a lower planter cantilevered off it, on either side of concrete step pads with path lights glowing, in a bed of pale river rock with large boulders",
               (D + "IMG_6363-800.webp", 800), (D + "IMG_6363-1200.webp", 1200)),
    "top": im("Black steel planter at dusk with a lower L-shaped planter of artichoke agaves and a trailing plant, the address cut through its end and glowing orange, above river rock, in Tarrytown, Austin",
              "IMG_6347"),
    "eb": "Leveled &middot; Welded &middot; Lit", "h": "Two Planters", "pulse": "Not Level Before",
    "text": "This front yard had two steel planters that were not level. We leveled them. Then the owner of Red Agave welded a cantilevered planter off the steel, in the shape of an L, and planted it with artichoke agaves."},
  ],
 },
 "statement": ("Leveled. Then Cantilevered.", "Angle iron on top. <em>COB lights under it.</em>"),
 "pins": [
  {"im": zoom("Close view of an address sign cut through the end of a black cantilevered steel planter, glowing orange at dusk, with the planter overhanging its base and river rock below, in Tarrytown, Austin",
              "zoom-plasma-cut-address-sign-copper"),
   "eb": "Address &middot; 01", "h": "Plasma Cut", "pulse": "Copper &middot; Lights Behind It",
   "text": "The address sign is plasma cut through the steel on the end of the cantilevered planter. Copper and lights sit behind it, so the house number and the street name glow at dusk."},
  {"im": zoom("Close view of the flat steel rim of a black planter at dusk, with amber light glowing from under the rim onto white river rock and the leaves of a large agave, in Tarrytown, Austin",
              "zoom-angle-iron-rim-cob-light"),
   "eb": "Light &middot; 02", "h": "Under the Angle", "pulse": "Angle Iron &middot; COB Lights",
   "text": "Angle iron is welded on top of the planter, which makes the planter bulkier. COB lights sit under the angle and light the rock and the agaves from the rim."},
  {"im": zoom("Close view of a lower black steel planter welded to a taller one and overhanging its base at the corner, holding artichoke agaves and a trailing plant, with a dark boulder and grasses in front, in Tarrytown, Austin",
              "zoom-cantilevered-planter-corner"),
   "eb": "Steel &middot; 03", "h": "Cantilevered", "pulse": "Welded Off the Planter &middot; An L",
   "text": "The owner of Red Agave welded this lower planter off the existing steel planter. It hangs past the base and turns the corner, which makes the L. It holds artichoke agaves."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "chapters": [
   ("01 / Before", "Two Planters", ["Two steel planters already in the yard", "Not level", "Leveled first"]),
   ("02 / Steel", "Cantilevered Planter", ["Welded off the existing steel", "Welded by the owner of Red Agave", "Cantilevered", "Makes an L", "Planted with artichoke agaves"]),
   ("03 / Rim + Light", "Angle Iron", ["Angle iron welded on top", "Makes the planter bulkier", "COB lights under the angle"]),
   ("04 / Address", "Plasma Cut Sign", ["Plasma cut address sign", "Copper behind it", "Lights behind it"]),
  ],
  "meta": [("Steel", "Cantilevered"), ("Planter", "L Shape"), ("Light", "COB &middot; Under the Angle"), ("Address", "Plasma Cut &middot; Copper")],
 },
 "faqs": FAQS,
 "links": [
  ("../services/landscape-design-austin-tx", "Landscape design in Austin"),
  ("../locations/tarrytown-tx", "Landscaping in Tarrytown"),
  ("../services/custom-planters-austin-tx", "Custom steel planters"),
  ("../services/landscape-lighting-austin-tx", "Landscape lighting"),
  ("../blog/artichoke-agave-austin-tx", "Artichoke agave"),
  ("../blog/cob-vs-led-landscape-lighting-austin-tx", "COB vs LED lighting"),
  ("../blog/steel-planter-ideas", "Steel planter ideas"),
  ("../designs", "Our design plans"),
  ("../services/luxury-landscaping-austin-tx", "High-end landscaping"),
  ("../featured", "Signature Projects"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "blazyk", "eb": "Next / 07", "title": "Blazyk <em>Build.</em>",
          "im": IM("Terraced black steel beds of dark gravel with boulders and grasses, stepping up to a gravel court where a fire burns in front of a wood bench, under trees in Southwest Austin",
                   (BLZ + "hero-800.webp", 800), (BLZ + "hero.webp", 1200))},
}

# The first <style> block of this file is the shell every project page is built from. Keep a copy to compare after the build.
_p = os.path.join(ROOT, "projects", "dormarion.html")
_shell_css = re.search(r"<style>(.*?)</style>", open(_p, encoding="utf-8").read(), re.S).group(1)
assert "thr-title-x" not in _shell_css and "pn-inner" not in _shell_css, "the shell CSS already holds builder additions: restore projects/dormarion.html from git first"

# build() writes the page itself. Other project scripts read this file as their shell, so the builder's output is caught here
# first, and the file on disk is replaced once, already in its final form.
_caught = []
class _Catch:
    def write(self, s): _caught.append(s); return len(s)
    def close(self): pass
    def __enter__(self): return self
    def __exit__(self, *a): pass
_open = open
def _shell_safe_open(path, mode="r", *a, **k):
    if "w" in mode and os.path.abspath(path) == os.path.abspath(_p):
        return _Catch()
    return _open(path, mode, *a, **k)
proj_lib.open = _shell_safe_open
try:
    build(ROOT, SPEC)
finally:
    del proj_lib.open

# Move the builder's added CSS (CSS_ADD and the hero position rule) out of the shell block into a second <style> block.
_h = "".join(_caught)
_added = proj_lib.CSS_ADD + f'.thr-img{{object-position:{SPEC["hero_pos"]}}}\n' + ".thr-media picture{display:contents}\n"
assert _h.count("<style>") == 1 and _h.count(_added + "</style>") == 1
_h = _h.replace(_added + "</style>", "</style>\n<style>" + _added + "</style>")
assert re.search(r"<style>(.*?)</style>", _h, re.S).group(1) == _shell_css, "shell CSS changed"
_tmp = _p + ".tmp"
_open(_tmp, "w", encoding="utf-8").write(_h)
os.replace(_tmp, _p)
print("dormarion: shell CSS kept in the first style block; page CSS moved to a second block")
