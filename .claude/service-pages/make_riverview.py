"""Builds projects/riverview.html (Signature Project 05, Holly, East Austin).

Facts: the owner's words of 2026-12-01 (memory file project_blazyk_riverview_dormarion_facts.md):
  "Riverview had an ugly CMU wall in which part of it blocked off the yard. We removed that section. We built another
  section with a walking area between them. The existing wall had a weird gap between the CMU blocks so the idea we came
  up with is filling the CMU blocks with concrete to make them stronger. Then we bolted 2 inch angle iron on the wall and
  used 2x4 pieces of cantera and set them on the angle iron and mortared them. This is first wall of its kind. There are
  COB lights under the angle iron. Also 1/4 inch steel is used to form the concrete so you see 1/4 inch steel between the
  concrete. The concrete was made to look marbled."
Two more owner facts: the fire pit is concrete on hidden legs and looks like it floats (owner correction of 2026-11-07,
memory file project_site_audit_2026_11.md), and the stone is black cantera (his list of real elements, 2026-11-18).
Everything else on the page is what the photos in images/projects/riverview/ show. Each photo was opened before it was described.

Dropped from the older page because the owner did not give it anywhere on record: the sealer brand, what fills the burner,
the plant names, the build year, and "welded" for the ledge (he says the angle iron is bolted on).
Not stated: who put in the turf, what lights the fire pit and the grass bed, any size other than the 2-inch angle iron,
the 2-by-4 cantera pieces and the 1/4-inch steel.

The page is already registered (featured.html card, sitemap, netlify, llms.txt), so there is no register step.
Run: python3 -I .claude/service-pages/make_riverview.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM
from PIL import Image

# "Riverview" is this page's public name (the street), and the next-project link keeps the name "Fly Catcher".
# proj_lib refuses both as internal job names, so they are allowed for this page only.
proj_lib.BANNED = [w for w in proj_lib.BANNED if w not in ("Riverview", "Fly Catcher", "Flycatcher")]
# A one-word name takes the large hero title, as on Chrysler Bend. The hero photo has pale concrete in the foreground,
# so the scrim is a little stronger under the title lines.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(72px,22vw,240px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.62) 0%,rgba(10,10,10,.34) 20%,rgba(10,10,10,.1) 36%,rgba(10,10,10,.14) 50%,rgba(10,10,10,.76) 78%,rgba(10,10,10,.92) 100%)}
"""

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
D = "images/projects/riverview/"
FLY = "images/projects/flycatcher/"
AREA = "in Holly, East Austin"


# ---------- photos: zoom-in bands (1125 by 640 and 800 by 455), the share image, and 800-wide copies ----------
# Sources are this project's own photos (1200 by 1600). Files are written once and then left alone.
BANDS = [
    ("IMG_9912.webp", (0, 470, 1200, 1153), "zoom-black-cantera-wall-cob-light"),
    ("IMG_9839.webp", (0, 880, 1200, 1563), "zoom-marbled-concrete-steel-between-pads"),
    ("hero.webp", (0, 430, 1200, 1113), "zoom-floating-fire-pit-light-on-turf"),
]
SHARE = ("IMG_9912.webp", (0, 480, 1200, 1110), "black-cantera-wall-cob-light-share.webp")
SMALL = ["hero", "IMG_0001", "before"]


def _save(im, name, q=82):
    p = os.path.join(ROOT, D, name)
    if not os.path.exists(p):
        im.convert("RGB").save(p, "WEBP", quality=q, method=6)


def cut():
    for src, box, out in BANDS:
        im = Image.open(os.path.join(ROOT, D, src)).convert("RGB").crop(box)
        assert abs(im.width / im.height - 1125 / 640) < 0.01, (src, im.size)
        _save(im.resize((1125, 640), Image.LANCZOS), out + "-1125.webp")
        _save(im.resize((800, 455), Image.LANCZOS), out + "-800.webp")
    src, box, out = SHARE
    im = Image.open(os.path.join(ROOT, D, src)).convert("RGB").crop(box)
    assert abs(im.width / im.height - 1200 / 630) < 0.01, im.size
    _save(im.resize((1200, 630), Image.LANCZOS), out)
    for name in SMALL:
        im = Image.open(os.path.join(ROOT, D, name + ".webp")).convert("RGB")
        _save(im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS), name + "-800.webp", q=80)


def im(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}.webp", 1200))


def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))


FAQS = [
 ("What was this yard before Red Agave built it?",
  "It had an ugly CMU block wall, and part of that wall blocked off the yard. Red Agave removed that section and built another section, with a walking area between the two."),
 ("How is the black cantera wall built?",
  "The existing wall had a gap between its CMU blocks, so we filled the blocks with concrete to make them stronger. Then we bolted 2-inch angle iron onto the wall, set 2-by-4-foot pieces of black cantera on the angle iron, and mortared them. It is the first wall we have built this way, and we have not seen another like it."),
 ("How is the wall lit?",
  "COB lights run under the angle iron. After dark the light falls down the face of the wall, below the cantera."),
 ("How was the concrete formed?",
  "With 1/4-inch steel. The steel stays in place, so you see 1/4-inch steel between the concrete. The concrete was made to look marbled."),
 ("How does the fire pit float?",
  "It is a concrete fire pit that sits on hidden legs, so it looks like it floats. Light under it falls on a square of turf."),
 ("Who designed and built it?",
  "Red Agave Landscape designed it, and it was built by our own crew. Every project starts with a free consultation, and the CAD plan is included."),
]

SPEC = {
 "slug": "riverview",
 "num": "05",
 "date": "2026-05-10",
 "modified": "2026-12-05",
 "title": "Riverview: Cantera Wall and Fire Pit, Holly | Red Agave",
 "desc": "Holly, East Austin yard by Red Agave: black cantera on an angle iron ledge with COB lights, marbled concrete formed in steel, and a floating fire pit.",
 "og_title": "Riverview: Black Cantera Wall, Marbled Concrete, and a Floating Fire Pit | Red Agave",
 "headline": "Riverview: Black Cantera Wall on an Angle Iron Ledge, Marbled Concrete, and a Floating Fire Pit in Holly, East Austin, TX",
 "schema_desc": "A yard in Holly, East Austin that had an ugly CMU block wall, part of which blocked off the yard. Red Agave Landscape removed that section and built another section, with a walking area between the two. The existing wall had a gap between its CMU blocks, so the blocks were filled with concrete to make them stronger. 2-inch angle iron is bolted onto the wall, and 2-by-4-foot pieces of black cantera are set on the angle iron and mortared, with COB lights under the angle iron. It is the first wall Red Agave has built this way. The concrete was made to look marbled and is formed with 1/4-inch steel, so 1/4-inch steel shows between the concrete. The fire pit is concrete and sits on hidden legs, so it looks like it floats. Designed by Red Agave Landscape and built by our own crew.",
 "schema_images": [D + "black-cantera-wall-cob-light-share.webp", D + "hero.webp", D + "IMG_9912.webp"],
 "share": D + "black-cantera-wall-cob-light-share.webp",
 "area": "Holly, East Austin, TX",
 "place": "Holly, East Austin, Texas",
 "crumb": "Riverview",
 "h1": "Riverview",
 "meta_a": "Residence &middot; Holly, East Austin, TX",
 "kicker": "Black cantera wall &middot; Marbled concrete &middot; Floating fire pit",
 "hero": im("Black rectangular fire pit burning above a square of artificial turf that is lit from underneath, set among marbled concrete pads edged in steel, with two wall sections faced in black cantera and a walkway between them behind, " + AREA,
            "hero"),
 "hero_wide": IM("Black rectangular fire pit burning above a square of artificial turf that is lit from underneath, set among marbled concrete pads edged in steel, with wall sections faced in black cantera behind it, in Holly, East Austin",
                 (D + "hero-wide-1600.webp", 1600), (D + "hero-wide-2400.webp", 2400)),
 "hero_pos": "50% 27%",
 "nar_eb": "Design Intent &middot; Holly, East Austin",
 "h2": "A block wall, opened up. Stone set on a steel ledge.",
 "pulse": "Cantera &middot; Steel &middot; Concrete &middot; Fire",
 "paras": [
  'Red Agave Landscape <a href="../services/landscape-design-austin-tx">designed</a> and built this yard on Riverview in Holly, East Austin: a CMU block wall faced in black cantera that sits on an angle iron ledge with COB lights under it, <a href="../services/marbled-concrete-patios-austin-tx">marbled concrete</a> formed in 1/4-inch steel, and a fire pit that looks like it floats. It started with an ugly CMU wall. Part of that wall blocked off the yard, so we removed that section. Then we built another section, with a walking area between the two.',
  'The existing wall had a gap between its CMU blocks. Our idea was to fill the blocks with concrete, which makes the wall stronger. Then we bolted 2-inch angle iron onto the wall, set 2-by-4-foot pieces of black cantera on the angle iron, and mortared them. It is the first wall we have built this way, and we have not seen another like it. See our <a href="../services/masonry-concrete-austin-tx">masonry and concrete</a> work.',
  'COB lights run under the angle iron. After dark the <a href="../services/landscape-lighting-austin-tx">light</a> falls down the face of the wall, below the stone. Our post on <a href="../blog/how-to-light-a-stone-wall-austin-tx">how to light a stone wall</a> goes through the ledge and the light step by step.',
  'The concrete was made to look marbled. It is formed with 1/4-inch steel, and the steel stays in place, so you see 1/4-inch steel between the concrete. The pads sit in artificial turf. The <a href="../services/fire-pits-austin-tx">fire pit</a> is concrete and sits on hidden legs, so it looks like it floats above a square of turf.',
 ],
 "figs": [
  {"im": im("Two marbled concrete pads framed in steel and set in artificial turf outside a sliding glass door, with a bed of dark gravel, boulders, and plume grasses beside a wall faced in black cantera pieces above a smooth pale base, " + AREA,
            "IMG_9899"),
   "cap_a": "01 &middot; Wall", "cap_b": "Black cantera / angle iron ledge"},
  {"im": im("Wet marbled concrete pads with dark lines of steel between them, set in artificial turf around a black rectangular fire pit burning on a square of turf, with plume grasses in a steel-edged bed along a wood fence, " + AREA,
            "IMG_9839"),
   "cap_a": "02 &middot; Concrete", "cap_b": "Marbled / formed in 1/4-inch steel"},
  {"im": im("Black rectangular fire pit at dusk with flames over dark rock and warm light glowing under it onto a square of turf, on marbled concrete pads edged in steel, with grasses lit from a steel-edged bed along the fence, " + AREA,
            "IMG_9999"),
   "cap_a": "03 &middot; Fire Pit", "cap_b": "Concrete / hidden legs"},
  {"im": im("Plume grasses at dusk in a black steel-edged bed of gravel, lit from inside the steel edge, beside artificial turf and a horizontal wood fence, " + AREA,
            "IMG_0011"),
   "cap_a": "04 &middot; Grasses", "cap_b": "Steel-edged bed / lit from the edge"},
 ],
 "build": {
  "eb": "The Build",
  "h2": "One section out. <em>One section built.</em>",
  "stacks": [
   {"base": im("Two wall sections at dusk, each faced in black cantera above a smooth pale base and lit from under the stone, with a walkway of concrete pads between them leading to a glass door, beside a curved concrete walk in artificial turf, " + AREA,
               "IMG_9912"),
    "top": im("CMU block wall with open gaps between the blocks in its top courses, running beside a concrete walk and a strip of gravel along a modern house, before the build, " + AREA,
              "before"),
    "eb": "Before &middot; After", "h": "CMU Wall", "pulse": "Opened Up &middot; Faced in Cantera",
    "text": "Before the build, a CMU block wall ran along the walk, and part of it blocked off the yard. We removed that section and built another, with a walking area between the two. The blocks were filled with concrete, and black cantera now sits on an angle iron ledge bolted onto the wall."},
   {"base": im("Marbled concrete pads framed in black steel stepping across artificial turf at dusk to a fire pit burning above a lit square of turf, with grasses lit along a wood fence, " + AREA,
               "IMG_0001"),
    "top": im("The same marbled concrete pads by day, wet and framed in steel, stepping across artificial turf to a black rectangular fire pit, with plume grasses in a steel-edged bed along the fence, " + AREA,
              "IMG_9840"),
    "eb": "Day &middot; Dusk", "h": "Marbled Concrete", "pulse": "Formed in 1/4-Inch Steel",
    "text": "The same pads by day and at dusk. The concrete was made to look marbled, and the 1/4-inch steel that formed it shows between the pads. After dark, light under the fire pit falls on the turf and the concrete."},
  ],
 },
 "statement": ("Stone on a Steel Ledge", "Angle iron. <em>Light below.</em>"),
 "pins": [
  {"im": zoom("Close view of two wall sections at dusk, faced in black cantera pieces that sit on a steel ledge, with warm light falling down the pale wall under the stone and concrete pads leading between the sections to a glass door, " + AREA,
              "zoom-black-cantera-wall-cob-light"),
   "eb": "Wall &middot; 01", "h": "Cantera Ledge", "pulse": "2-Inch Angle Iron &middot; COB Lights",
   "text": "We bolted 2-inch angle iron onto the wall, set 2-by-4-foot pieces of black cantera on it, and mortared them. COB lights run under the angle iron. A walking area passes between the two wall sections."},
  {"im": zoom("Close view of wet marbled concrete pads with thin dark lines of steel between them and artificial turf at one corner, " + AREA,
              "zoom-marbled-concrete-steel-between-pads"),
   "eb": "Concrete &middot; 02", "h": "Steel Between", "pulse": "Marbled &middot; 1/4-Inch Steel",
   "text": "The concrete was made to look marbled. It is formed with 1/4-inch steel, so you see 1/4-inch steel between the concrete."},
  {"im": zoom("Close view of a black rectangular fire pit with flames along a row of black spheres on dark rock, raised above a square of turf that glows from the light under it, between marbled concrete pads, " + AREA,
              "zoom-floating-fire-pit-light-on-turf"),
   "eb": "Fire &middot; 03", "h": "Looks Like It Floats", "pulse": "Concrete &middot; Hidden Legs",
   "text": "The fire pit is concrete and sits on hidden legs, so it looks like it floats. Light under it falls on a square of turf."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "chapters": [
   ("01 / Wall", "Two Sections", ["Existing CMU block wall", "Section that blocked off the yard removed", "Another section built", "Walking area between the two", "CMU blocks filled with concrete"]),
   ("02 / Stone", "Black Cantera", ["2-inch angle iron bolted onto the wall", "2-by-4-foot pieces of black cantera", "Set on the angle iron and mortared", "COB lights under the angle iron"]),
   ("03 / Concrete", "Marbled", ["Made to look marbled", "Formed with 1/4-inch steel", "1/4-inch steel shows between the concrete", "Pads set in artificial turf"]),
   ("04 / Fire", "Floating Fire Pit", ["Concrete fire pit", "Sits on hidden legs", "Looks like it floats", "Light under the fire pit"]),
  ],
  "meta": [("Wall", "Black Cantera"), ("Ledge", "2-Inch Angle Iron"), ("Concrete", "Formed in Steel"), ("Fire", "Looks Like It Floats")],
 },
 "faqs": FAQS,
 "links": [
  ("../services/landscape-design-austin-tx", "Landscape design"),
  ("../designs", "Our design plans"),
  ("../services/masonry-concrete-austin-tx", "Masonry and concrete"),
  ("../services/marbled-concrete-patios-austin-tx", "Marbled concrete patios"),
  ("../services/hardscaping-austin-tx", "Hardscaping"),
  ("../services/fire-pits-austin-tx", "Custom fire pits"),
  ("../services/landscape-lighting-austin-tx", "Landscape lighting"),
  ("../services/luxury-landscaping-austin-tx", "High-end landscaping"),
  ("../blog/concrete-patio-austin-tx", "Concrete patios in Austin"),
  ("../blog/welded-steel-fire-pits-austin-tx", "Welded steel fire pits"),
  ("../blog/cob-vs-led-landscape-lighting-austin-tx", "COB and LED lighting"),
  ("../featured", "All signature projects"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "flycatcher", "eb": "Next / 04", "title": "Fly Catcher <em>Build.</em>",
          "im": IM("Pool at night with white loungers in the water, concrete pavers set in artificial turf and steel-edged steps in front, and two fire pits burning under the trees beyond, in Cedar Creek, TX",
                   (FLY + "hero-800.webp", 800), (FLY + "hero.webp", 1200))},
}

cut()
build(ROOT, SPEC)
