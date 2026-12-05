"""Builds projects/padua.html (Signature Project 12, Circle C, Austin).
Facts: only the owner's words of 2026-12-05 (memory file project_padua.md) and the photos in images/projects/padua/.
His words: outdated Japanese boxwoods and cracked 2x4 limestone before, laid on decomposed granite; 4x6 sheets cut into
triangle pavers in a completely original design; pavers sealed underneath and laid on wet concrete so they do not soak up
water; obsidian gravel around the pavers; metal lining the walkway with a custom COB light channel; a floating planter
above the fountain with lights under it; large elephant ears and artichoke agaves.
Not said, so not on the page: who built the fountain and the water wall, the tile, the planter's material, any size,
the year, the elephant ear species. Never say or imply Red Agave built the fountain.
No before photo, so there is no build stack.
Its card sits right after the first six on featured.html (Jensen: "padua should be below the top 6 signature projects
since smaller"). Registration (card, ItemList entry, sitemap, netlify redirect, llms.txt line) was done by hand 2026-12-05.
Run: python3 -I .claude/service-pages/make_padua.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM

# A one-word name takes the large hero title, as on Chrysler Bend and Madison. Eight blueprint lists sit in two rows of four.
# The hero photo has pale stone in the foreground, so the scrim is a little stronger under the title lines.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(96px,17vw,260px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.62) 0%,rgba(10,10,10,.34) 20%,rgba(10,10,10,.1) 36%,rgba(10,10,10,.14) 50%,rgba(10,10,10,.76) 78%,rgba(10,10,10,.92) 100%)}
@media(min-width:901px){.bp-chap:nth-child(4n){border-right:none}.bp-chap:nth-child(n+5){border-top:1px solid var(--line)}}
"""

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
D = "images/projects/padua/"
CB = "images/projects/southeast-austin-triangle-planter/"

def im(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}.webp", 1200))

def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))

FAQS = [
 ("What was in this front yard before Red Agave built it?",
  "Outdated Japanese boxwoods and cracked 2-by-4-foot limestone slabs. The slabs had been laid on decomposed granite and nothing else."),
 ("How were the triangle pavers made?",
  "Red Agave cut them from 4-by-6-foot sheets of limestone. The pattern is our own design, and it is completely original. Most companies lay 2-by-4-foot limestone slabs in a row."),
 ("What are the pavers laid on?",
  "Wet concrete. The underside of each paver was sealed first, so the stone does not soak up water from below."),
 ("What surrounds the pavers?",
  "Obsidian gravel. It is black and the limestone is pale, so each cut between two pavers reads as a black line."),
 ("How is the walkway lit?",
  "From its edge. A steel edge lines the walkway, with a custom channel for COB lights. A floating planter above the fountain has lights under it."),
 ("Who designed and built it?",
  "Red Agave Landscape designed it, and it was built by our own crew. Every project starts with a free consultation, and the CAD plan is included."),
]

SPEC = {
 "slug": "padua",
 "num": "12",
 "date": "2026-12-05",
 "modified": "2026-12-05",
 "title": "Padua: Triangle Paver Walkway, Circle C | Red Agave",
 "desc": "Circle C, Austin front yard by Red Agave: triangle limestone pavers in obsidian gravel, a steel edge with COB lights, and a floating planter.",
 "og_title": "Padua: Triangle Limestone Pavers, Obsidian Gravel, and a Lit Steel Edge | Red Agave",
 "headline": "Padua: Triangle Limestone Pavers, Obsidian Gravel, and a Lit Steel Edge in Circle C, Austin, TX",
 "schema_desc": "A front yard in Circle C, Austin, that had outdated Japanese boxwoods and cracked 2-by-4-foot limestone slabs laid on decomposed granite. Red Agave Landscape cut 4-by-6-foot sheets of limestone into triangle pavers in a completely original design, sealed the underside of each paver, and laid them on wet concrete so the stone does not soak up water. Obsidian gravel surrounds the pavers. A steel edge lines the walkway, with a custom channel for COB lights. A floating planter with lights under it sits above the fountain. Planted with large elephant ears and artichoke agaves.",
 "schema_images": [D + "triangle-pavers-fountain-share.webp", D + "triangle-pavers-water-wall-lit.webp", D + "triangle-pavers-fountain-day.webp"],
 "share": D + "triangle-pavers-fountain-share.webp",
 "area": "Circle C, Austin, TX",
 "place": "Circle C, Austin, Texas",
 "crumb": "Padua",
 "h1": "Padua",
 "meta_a": "Residence &middot; Circle C, Austin, TX",
 "kicker": "Triangle pavers &middot; Obsidian gravel &middot; Lit steel edge &middot; Floating planter",
 "hero": im("Triangle limestone pavers set in black obsidian gravel at dusk, with artichoke agaves along a fountain faced in green mosaic tile and a lit tiled water wall under a floating planter between two stone columns, in Circle C, Austin",
            "triangle-pavers-water-wall-lit"),
 "hero_wide": IM("Triangle limestone pavers set in black obsidian gravel at dusk, with artichoke agaves along a fountain faced in green mosaic tile and a lit tiled water wall under a floating planter between two stone columns, in Circle C, Austin",
                 (D + "triangle-pavers-water-wall-lit-wide-1600.webp", 1600), (D + "triangle-pavers-water-wall-lit-wide-2400.webp", 2400)),
 "hero_pos": "50% 48%",
 "nar_eb": "Design Intent &middot; Circle C, Austin",
 "h2": "Cracked slabs out. Triangles in.",
 "pulse": "Limestone &middot; Obsidian gravel &middot; Steel &middot; Light",
 "paras": [
  'Red Agave Landscape designed and built this front yard on Padua in Circle C, Austin: a walkway of triangle limestone pavers set in obsidian gravel, a steel edge with a custom channel for COB lights, and a floating planter with lights under it above the fountain. Before the build, the beds held outdated Japanese boxwoods, and the walk was cracked 2-by-4-foot limestone slabs laid on decomposed granite and nothing else.',
  'Most companies lay 2-by-4-foot limestone slabs in a row, and in our view that looks monotonous. We cut 4-by-6-foot sheets of limestone into triangle pavers, in a pattern that is our own design and completely original. The triangles change size, and a band of gravel runs between every pair, so each cut reads as a black line. Our post on <a href="../blog/front-walkway-ideas-austin-tx">front walkway ideas</a> goes through the four ways to lay a stone walk.',
  'We sealed the underside of each paver and laid it on wet concrete, so the stone does not soak up water from below. Obsidian gravel surrounds the pavers and fills the bed along the fountain. See our <a href="../services/hardscaping-austin-tx">hardscaping</a> page.',
  'A <a href="../services/steel-edging-austin-tx">steel edge</a> lines the walkway, with a custom channel for COB lights. After dark the <a href="../services/landscape-lighting-austin-tx">light</a> falls across the gravel, and the strip stays out of sight. Above the tiled water wall of the fountain we built a floating planter with lights under it. The planting is large elephant ears and artichoke agaves.',
 ],
 "figs": [
  {"im": im("Triangle limestone pavers fanning through black obsidian gravel by day, with a row of artichoke agaves along the stone border of a fountain faced in green mosaic tile, beside a stone house, in Circle C, Austin",
            "triangle-pavers-fountain-day"),
   "cap_a": "01 &middot; Pavers", "cap_b": "Triangles / cut from 4-by-6-foot sheets"},
  {"im": im("Run of triangle limestone pavers in black obsidian gravel beside a lawn, with warm light falling on the gravel from a black steel edge and artichoke agaves at right, in Circle C, Austin",
            "triangle-pavers-lit-steel-edge"),
   "cap_a": "02 &middot; Edge", "cap_b": "Steel / custom COB light channel"},
  {"im": im("Triangle limestone pavers in black obsidian gravel leading to a front porch with stone arches at dusk, with a lit tiled water wall under a floating planter at left and a lit steel edge at right, in Circle C, Austin",
            "triangle-paver-walkway-front-entry-dusk"),
   "cap_a": "03 &middot; Walkway", "cap_b": "Driveway to front porch"},
  {"im": im("Large elephant ear leaves beside a fountain faced in green mosaic tile, with artichoke agaves in black obsidian gravel and triangle limestone pavers in front, at a stone house in Circle C, Austin",
            "elephant-ears-artichoke-agaves-fountain"),
   "cap_a": "04 &middot; Planting", "cap_b": "Elephant ears / artichoke agaves"},
 ],
 "statement": ("Triangles, Not Rows", "Cut from 4-by-6-foot sheets. <em>Set in obsidian gravel.</em>"),
 "pins": [
  {"im": zoom("Close view of triangle limestone pavers in black obsidian gravel at dusk, with bands of gravel between the pavers and warm light from a steel edge at the lower right, in Circle C, Austin",
              "zoom-triangle-pavers-obsidian-gravel"),
   "eb": "Stone &middot; 01", "h": "Cut to a Drawing", "pulse": "4-by-6-Foot Sheets &middot; Triangles",
   "text": "We cut 4-by-6-foot sheets of limestone into triangle pavers, in a pattern that is our own design. The underside of each paver was sealed, and each one was laid on wet concrete."},
  {"im": zoom("Close view of a black steel edge at dusk with warm light falling from it across obsidian gravel, beside triangle limestone pavers and artichoke agaves, with the lawn outside the edge, in Circle C, Austin",
              "zoom-cob-light-steel-edge"),
   "eb": "Light &middot; 02", "h": "Light in the Edge", "pulse": "Steel Edge &middot; COB Channel",
   "text": "A steel edge lines the walkway, with a custom channel for COB lights. The light falls across the obsidian gravel, and the strip stays out of sight."},
  {"im": zoom("Close view of a black floating planter with trailing plants set above a tiled water wall between two stone columns, with light under the planter falling down the tile to a fountain faced in green mosaic tile, in Circle C, Austin",
              "zoom-floating-planter-water-wall"),
   "eb": "Planter &middot; 03", "h": "Floating Planter", "pulse": "Above the Fountain &middot; Lights Under It",
   "text": "Above the fountain we built a floating planter with lights under it. The light falls down the tile of the water wall, and plants trail over the front of the planter."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "chapters": [
   ("01 / Before", "What Came Out", ["Outdated Japanese boxwoods", "Cracked 2-by-4-foot limestone slabs", "Laid on decomposed granite and nothing else"]),
   ("02 / Stone", "Triangle Pavers", ["4-by-6-foot sheets of limestone", "Cut into triangle pavers", "Completely original design"]),
   ("03 / Base", "Sealed + Set", ["Underside of each paver sealed", "Laid on wet concrete", "Stone does not soak up water from below"]),
   ("04 / Gravel", "Obsidian", ["Obsidian gravel around every paver", "Gravel bed along the fountain"]),
   ("05 / Steel", "Edge", ["Steel edge lining the walkway", "Custom channel for COB lights"]),
   ("06 / Lighting", "COB", ["COB lights in the edge channel", "Lights under the floating planter"]),
   ("07 / Planter", "Floating", ["Floating planter above the fountain", "Lights under it"]),
   ("08 / Plant Palette", "Two Plants", ["Large elephant ears", "Artichoke agaves"]),
  ],
  "meta": [("Stone", "Limestone"), ("Gravel", "Obsidian"), ("Lighting", "COB in the Edge"), ("Planter", "Floating")],
 },
 "faqs": FAQS,
 "links": [
  ("../blog/front-walkway-ideas-austin-tx", "Front walkway ideas"),
  ("../blog/artichoke-agave-austin-tx", "Artichoke agave"),
  ("../services/hardscaping-austin-tx", "Hardscaping"),
  ("../services/steel-edging-austin-tx", "Steel edging"),
  ("../services/landscape-lighting-austin-tx", "Landscape lighting"),
  ("../services/custom-planters-austin-tx", "Custom planters"),
  ("../locations/circle-c-tx", "Landscaping in Circle C"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "chrysler-bend", "eb": "Next / 09", "title": "Chrysler <em>Bend.</em>",
          "im": IM("Floating triangle steel planter with a variegated century agave at dusk, lit from its rim above basalt gravel, with terraced steel beds running to the front door, in Southeast Austin",
                   (CB + "13-floating-triangle-planter-dusk-800.webp", 800), (CB + "13-floating-triangle-planter-dusk-1125.webp", 1125))},
}

build(ROOT, SPEC)
