"""Builds projects/blazyk.html (Signature Project 06, Overlook at Lewis Mountain, Southwest Austin; never Circle C).

Facts: only the owner's words of 2026-12-01 (memory file project_blazyk_riverview_dormarion_facts.md):
  "Blazyk was a sloped yard with a sloped patio so it was unusable. It has a beautiful oak tree. We built a 2 level deck.
   Then we have the main seating area. The theme was cantilever. We have a custom welded fire pit pan anchored into a
   boulder. We have 2 LED light boxes that light up at night that cantilever 2 plus ft. To save space we also cantilevered
   the custom built bench."
plus what the design plans page (designs.html, Plan 01) states about the owner's plan for this yard (two deck levels off the
house, three gravel terraces stepping down the slope, steel edges marked 4 to 8 inches and 1 to 2 feet), the standing steel
fact (1/4 inch, welded), and what the photos in images/projects/blazyk/ show (every photo was opened and looked at).

Dropped from the older page because no owner source could be found: the 13-plant list and every plant name, "turquoise
glass planters" as a name for the boxes, "dual fire features" as a built claim, decomposed granite, hanging lanterns as
something we installed, LED strips "on all edges", decks "cantilevered off the house", "five planes".
Which two boxes are the LED light boxes is not confirmed, so captions describe the boxes and the text states the owner's fact.

Cuts its own zoom-in bands and share image (new files only) so cut_project_zooms.py stays untouched.
The page is already registered (featured.html card, sitemap, netlify, llms.txt), so there is no register step.
Run: /Library/Frameworks/Python.framework/Versions/3.14/bin/python3 -I .claude/service-pages/make_blazyk.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM

# "Blazyk" is this page's public name (the street), and the next-project link carries the public name "Fly Catcher".
# proj_lib refuses both as internal job names, so they are allowed for this page only.
proj_lib.BANNED = [w for w in proj_lib.BANNED if w not in ("Blazyk", "Fly Catcher", "Flycatcher")]
# A one-word name takes the large hero title, as on Madison and Chrysler Bend.
# The hero photo has pale gravel in the lower half, so the scrim is a little stronger under the title lines.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(96px,17vw,260px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.62) 0%,rgba(10,10,10,.34) 20%,rgba(10,10,10,.1) 36%,rgba(10,10,10,.14) 50%,rgba(10,10,10,.76) 78%,rgba(10,10,10,.92) 100%)}
"""

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
D = "images/projects/blazyk/"
FLY = "images/projects/flycatcher/"
PLAN = "images/designs/circle-c-steel-terraces-plan"   # file name only; the yard is at Lewis Mountain
AT = "at the Overlook at Lewis Mountain, Southwest Austin"

# ---- zoom-in bands (1125 by 640 and 800 by 455) and the share image (1200 by 630), cut from this folder's photos ----
BANDS = [
 ("Frame-08-06-2026-05-48-24.webp", (475, 190, 1600, 830), "zoom-steel-fire-pan-anchored-in-boulder"),
 ("Frame-08-06-2026-05-47-23.webp", (0, 380, 1080, 994), "zoom-cantilevered-steel-box-over-terraces"),
 ("Frame-08-06-2026-05-48-24.webp", (0, 150, 1125, 790), "zoom-slatted-bench-black-steel-frame"),
 ("IMG_8693-1200.webp", (0, 190, 1200, 873), "zoom-light-strips-benches-fire-night"),
]
SHARE = ("Frame-08-06-2026-05-48-52.webp", (0, 30, 1600, 870), "two-level-deck-seating-area-fire-share.webp")


def cut():
    from PIL import Image
    def save(im, path):
        im.convert("RGB").save(path, "WEBP", quality=82, method=6)
    base = os.path.join(ROOT, D)
    for src, box, out in BANDS:
        im = Image.open(base + src).convert("RGB").crop(box)
        assert abs(im.width / im.height - 1125 / 640) < 0.01, (src, im.size)
        save(im.resize((1125, 640), Image.LANCZOS), base + out + "-1125.webp")
        save(im.resize((800, 455), Image.LANCZOS), base + out + "-800.webp")
    src, box, out = SHARE
    im = Image.open(base + src).convert("RGB").crop(box)
    assert abs(im.width / im.height - 1200 / 630) < 0.01, im.size
    save(im.resize((1200, 630), Image.LANCZOS), base + out)


cut()


def im(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}.webp", 1200))

def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))


FAQS = [
 ("What was this yard before Red Agave built it?",
  "A sloped yard with a sloped patio, so it was unusable. It has a beautiful oak tree. Red Agave Landscape built a two-level deck off the house and the main seating area below it, and the oak stayed."),
 ("What does the cantilever theme mean on this project?",
  "Cantilever was the theme of the build. Two LED light boxes cantilever more than 2 feet and light up at night. To save space, the custom built bench is cantilevered as well."),
 ("How is the fire pit built?",
  "It is a custom welded steel fire pit pan anchored into a boulder."),
 ("How was the slope made usable?",
  "With levels. A two-level deck steps off the house to the main seating area, and three steel terraces step down the slope below it. The steel is 1/4 inch and welded."),
 ("Was this yard built from a plan?",
  "Yes. The owner of Red Agave drew the plan: two deck levels off the house and three gravel terraces stepping down the slope, with each steel edge marked by height. Our own crew built the yard from it."),
 ("Who designed and built it?",
  "Red Agave Landscape designed it, and it was built by our own crew. Every project starts with a free consultation, and the CAD plan is included."),
]

SPEC = {
 "slug": "blazyk",
 "num": "06",
 "date": "2026-06-09",
 "modified": "2026-12-01",
 "title": "Blazyk: Steel Terraces at Lewis Mountain | Red Agave",
 "desc": "Overlook at Lewis Mountain, Southwest Austin: a sloped yard rebuilt as a two-level deck, a seating area with fire, steel terraces, and LED light boxes.",
 "og_title": "Blazyk: Two-Level Deck, Steel Terraces, and a Cantilever Theme | Red Agave",
 "headline": "Blazyk: Two-Level Deck, Steel Terraces, and Cantilevered LED Light Boxes at the Overlook at Lewis Mountain, Southwest Austin, TX",
 "schema_desc": "A sloped yard with a sloped patio at the Overlook at Lewis Mountain in Southwest Austin, rebuilt by Red Agave Landscape around its oak tree. A two-level deck steps off the house to the main seating area, and three terraces of 1/4 inch welded steel step down the slope. The theme of the build is cantilever: two LED light boxes cantilever more than 2 feet and light up at night, and the custom built bench is cantilevered to save space. The fire pit is a custom welded steel pan anchored into a boulder. Built from the owner's plan by our own crew.",
 "schema_images": [D + "two-level-deck-seating-area-fire-share.webp", D + "IMG_3193.webp", D + "IMG_8699.webp"],
 "share": D + "two-level-deck-seating-area-fire-share.webp",
 "area": "Overlook at Lewis Mountain, Southwest Austin, TX",
 "place": "Overlook at Lewis Mountain, Southwest Austin, Texas",
 "crumb": "Blazyk",
 "h1": "Blazyk",
 "meta_a": "Residence &middot; Overlook at Lewis Mountain, Southwest Austin, TX",
 "kicker": "Two-level deck &middot; Steel terraces &middot; Cantilevered LED light boxes &middot; Fire pan in a boulder",
 "hero": IM("Two deck levels stepping down from a house to a gravel seating area edged in black steel, where flames rise from a steel fire pan anchored into a boulder and from a low boulder beside it, with ferns, grasses, and a slatted wood bench against a stone wall, " + AT,
            (D + "Frame-08-06-2026-05-48-52-640.webp", 640), (D + "Frame-08-06-2026-05-48-52-800.webp", 800),
            (D + "Frame-08-06-2026-05-48-52-1200.webp", 1200), (D + "Frame-08-06-2026-05-48-52.webp", 1600)),
 "hero_pos": "60% 50%",
 "nar_eb": "Design Intent &middot; Lewis Mountain, SW Austin",
 "h2": "A slope no one could use. Now levels, steel, and fire.",
 "pulse": "Deck &middot; Steel &middot; Cantilever &middot; Fire",
 "paras": [
  'Red Agave Landscape designed and built this backyard on Blazyk, at the Overlook at Lewis Mountain in Southwest Austin. It was a sloped yard with a sloped patio, so it was unusable. It has a beautiful oak tree. We built a two-level <a href="../services/custom-decks-austin-tx">deck</a> off the house, and then the main seating area below it.',
  'The theme was cantilever. Two LED light boxes cantilever more than 2 feet, and they light up at night. To save space, we cantilevered the custom built bench as well. See our <a href="../services/landscape-lighting-austin-tx">landscape lighting</a> page.',
  'The <a href="../services/fire-pits-austin-tx">fire pit</a> is a custom welded steel pan anchored into a boulder. In the photos a second flame burns in a low boulder beside it, and ferns grow between the rocks.',
  'Below the seating area, three <a href="../services/steel-retaining-walls-austin-tx">steel terraces</a> step down the slope. Each one is a level bed of dark gravel with boulders and grasses. The steel is 1/4 inch and welded. The yard was built from <a href="../designs">the owner&rsquo;s plan</a>, which shows two deck levels off the house and three gravel terraces, with each steel edge marked by height. See <a href="../services/landscape-design-austin-tx">how our landscape designer works</a>.',
 ],
 "figs": [
  {"im": im("Three bands of black steel holding dark gravel, boulders, and clumps of grass, stepping up a slope to a gravel seating area with fire burning in a steel pan on a boulder, a slatted wood bench, and a raised steel box of blue-green glass holding a young tree, behind a house " + AT,
            "IMG_3193"),
   "cap_a": "01 &middot; Terraces", "cap_b": "Three steel terraces / 1/4 inch steel"},
  {"im": im("View from the deck over a slatted wood bench to a gravel seating area, where flames rise from a square steel fire pan anchored into a boulder and from a low boulder beside it, with a second slatted bench on a black steel frame and a steel box holding a young tree, " + AT,
            "IMG_3161"),
   "cap_a": "02 &middot; Fire", "cap_b": "Welded steel pan / anchored into a boulder"},
  {"im": im("Black steel box filled with blue-green glass, tufts of grass, and a young tree, standing out past its narrower steel base above dark gravel and boulders, with the fire, the deck, and the house behind it under the branches of an oak, " + AT,
            "IMG_3241"),
   "cap_a": "03 &middot; Cantilever", "cap_b": "Steel box / blue-green glass"},
  {"im": im("Deck and gravel seating area at dusk with lines of light along the deck edges and the steel edge of the gravel, fire burning in a steel pan on a boulder, slatted benches, a box of glass glowing green at the corner of the deck, and lanterns hanging in the trees, " + AT,
            "IMG_8699"),
   "cap_a": "04 &middot; After Dark", "cap_b": "Light on the deck edges / glowing glass"},
 ],
 "build": {
  "eb": "The Build",
  "h2": "A sloped yard, then levels. <em>Lewis Mountain.</em>",
  "stacks": [
   {"base": IM("Finished backyard with three black steel terraces of dark gravel, boulders, and grasses stepping up to a gravel seating area with fire burning on boulders, a slatted bench, and a raised steel box holding a young tree, " + AT,
               (D + "hero-800.webp", 800), (D + "hero.webp", 1200)),
    "top": IM("Sloped lawn of thin grass under a large oak tree beside a concrete patio, before the build, " + AT,
              (D + "before-800.webp", 800), (D + "before.webp", 1200)),
    "eb": "Before &middot; After", "h": "Sloped Yard", "pulse": "Sloped Patio",
    "text": "Before the build, this was a sloped yard with a sloped patio, so it was unusable. It has a beautiful oak tree. Now a two-level deck steps off the house to the main seating area, and three steel terraces step down the slope."},
  ],
 },
 "statement": ("The Theme Was Cantilever", "Light boxes. <em>The bench.</em>"),
 "pins": [
  {"im": zoom("Close view of a square steel fire pan full of flames, anchored into the side of a large boulder above a pile of dark rock, with a second flame in a low boulder beside it and ferns and a steel box behind, " + AT,
              "zoom-steel-fire-pan-anchored-in-boulder"),
   "eb": "Fire &middot; 01", "h": "Pan in a Boulder", "pulse": "Custom Welded &middot; Anchored",
   "text": "The fire pit is a custom welded steel pan anchored into a boulder. In the photo a second flame burns in a low boulder beside it."},
  {"im": zoom("Black steel box standing out past its narrower steel base above three steel terraces of dark gravel and boulders, with pale grass in front and fire burning on boulders behind, " + AT,
              "zoom-cantilevered-steel-box-over-terraces"),
   "eb": "Cantilever &middot; 02", "h": "Past Its Base", "pulse": "Steel Box &middot; Steel Terraces",
   "text": "The theme of this build was cantilever. This steel box stands out past its base above the terraces. Two LED light boxes in the yard cantilever more than 2 feet, and they light up at night."},
  {"im": zoom("Slatted wood bench with a slatted back on a black steel frame beside a gravel seating area, with a steel box of ferns, grasses, and a young tree at its end and a flame in a low boulder to the right, " + AT,
              "zoom-slatted-bench-black-steel-frame"),
   "eb": "Bench &middot; 03", "h": "Custom Built", "pulse": "Cantilevered &middot; To Save Space",
   "text": "The bench is custom built. To save space, we cantilevered it as well."},
  {"im": zoom("Night view from the deck with lines of light along the deck edges and the steel edge of a gravel seating area, slatted benches, fire burning in a steel pan on a boulder, and a box of glass glowing green beside the deck, " + AT,
              "zoom-light-strips-benches-fire-night"),
   "eb": "Night &middot; 04", "h": "After Dark", "pulse": "LED Light Boxes &middot; Lit Edges",
   "text": "The two LED light boxes light up at night. In the photo, light also runs along the deck edges and the steel edge of the seating area, and a box of glass glows green beside the deck."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "sketch": {
   "im": IM("Landscape design plan for a sloped backyard at the Overlook at Lewis Mountain in Southwest Austin with two deck levels, three gravel terraces, boulders, a fire pit, and steel edging marked by height",
            (PLAN + "-900.webp", 900), (PLAN + ".webp", 1017)),
   "w": 1017, "h": 910, "eb": "Design Plan", "title": "Drawn First",
   "text": "The owner of Red Agave drew this plan for the yard: two deck levels off the house and three gravel terraces stepping down the slope. It gives the square footage of every surface and marks each steel edge by height: orange dashes for steel 4 to 8 inches tall, blue for 1 to 2 feet. Our own crew built the yard from it.",
   "href": "../designs", "link": "More design plans"},
  "chapters": [
   ("01 / Ground", "Slope to Levels", ["Sloped yard", "Sloped patio that could not be used", "Two-level deck off the house", "Main seating area below the deck", "Three steel terraces down the slope", "The oak tree stayed"]),
   ("02 / Cantilever", "The Theme", ["Two LED light boxes", "Each one cantilevers more than 2 feet", "Lit at night", "Custom built bench", "Cantilevered to save space"]),
   ("03 / Fire", "Pan in a Boulder", ["Custom welded steel fire pit pan", "Anchored into a boulder"]),
   ("04 / Steel", "1/4 Inch, Welded", ["1/4 inch welded steel", "A steel edge on every terrace", "A steel edge around the seating area", "On the plan: edges 4 to 8 inches tall", "On the plan: edges 1 to 2 feet tall"]),
  ],
  "meta": [("Deck", "Two Levels"), ("Theme", "Cantilever"), ("Fire", "Pan in a Boulder"), ("Light Boxes", "Two &middot; LED")],
 },
 "faqs": FAQS,
 "links": [
  ("../services/landscape-design-austin-tx", "Landscape design in Austin"),
  ("../designs", "Our design plans"),
  ("../services/custom-decks-austin-tx", "Custom decks"),
  ("../services/steel-retaining-walls-austin-tx", "Steel retaining walls"),
  ("../services/steel-edging-austin-tx", "Steel edging"),
  ("../services/fire-pits-austin-tx", "Custom fire pits"),
  ("../services/landscape-lighting-austin-tx", "Landscape lighting"),
  ("../blog/landscape-design-build-austin-tx", "This yard, from plan to night"),
  ("../blog/retaining-wall-contractor-austin-tx", "Why three low steel walls"),
  ("../featured", "All signature projects"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "flycatcher", "eb": "Next / 07", "title": "Fly Catcher <em>Build.</em>",
          "im": IM("Pool at dusk with white loungers in the water, large pale concrete pads set in artificial turf above steel-edged steps, and two fire features burning among the trees beyond, in Cedar Creek, TX",
                   (FLY + "hero-800.webp", 800), (FLY + "hero.webp", 1200))},
}

build(ROOT, SPEC)
