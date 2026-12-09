"""Builds projects/rebel.html (Signature Project 14, Travis Heights, Austin).
Jensen, 2026-12-08: "pool with ipe deck and bamboo screen is actually rebel rd so rebel it should be a signture project you
have it as the desert glass garden We did 2 ipe decks, put this one towards the end". Rebel Rd is in 78704; listing sites
call the area Travis Heights or South River City (looked up), and the page says Travis Heights.
Facts: the approved name and description (Houzz gallery project 13) and what the five photos plainly show.
The description says "Built by Red Agave Landscape" (not "designed and built"), and it does not say who built the pool,
so the page only says we built the ipe deck around it.
Two ipe decks: he wrote "We did 2 ipe decks", and when asked said "there is another deck at rebel but pics are not great"
(2026-12-08). So the page says Red Agave built two ipe decks here and shows the one around the pool. No photo of the second
deck is on the site. DSC04001 (a small deck with white chairs) and DSC04110 (steel planters at a gray house) come from the
same camera roll but are other yards: do not add them here.
Until 2026-12-08 this was a regular page at /projects/pool-ipe-deck-bamboo-screen (301 redirect in netlify.toml), and
featured.html carried an old unlinked card for it called "The Desert Glass Garden". The image folder kept its name.
Photos are the gallery originals DSC04039 to DSC04042 and DSC04049; 800-wide copies and zoom-ins come from cut_project_zooms.py.
Its card is the last one on featured.html. Registration was done by hand 2026-12-08.
Run: python3 -I .claude/service-pages/make_rebel.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM

# The next block names Madison, which the shared word list still refuses on other pages.
proj_lib.BANNED = [w for w in proj_lib.BANNED if w != "Madison"]
# A one-word name takes the large hero title, as on Padua and Madison.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(96px,17vw,260px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.62) 0%,rgba(10,10,10,.34) 20%,rgba(10,10,10,.1) 36%,rgba(10,10,10,.14) 50%,rgba(10,10,10,.76) 78%,rgba(10,10,10,.92) 100%)}
"""

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
D = "images/projects/pool-ipe-deck-bamboo-screen/"
G = "images/gallery/"
NX = "images/projects/madison/"

def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))

FAQS = [
 ("What wood is this pool deck?",
  "Ipe. Red Agave Landscape built two ipe decks at this house on Rebel in Travis Heights, Austin. The one in these photos wraps a dark pool."),
 ("What screens the pool?",
  "Bamboo. A bamboo screen runs along the fence, behind the row of loungers."),
 ("How does the deck meet the pool?",
  "At a band of pale coping. The deck runs along two sides of the pool, and at the corner the boards turn and meet on a diagonal."),
 ("What grows along the pool?",
  "Bamboo and broad-leaved plants. A steel edge holds the planting bed along the coping, with the bamboo behind it."),
 ("Does Red Agave build ipe decks in Austin?",
  "Yes. Red Agave Landscape builds custom decks in ipe across the Austin area, and every deck is built by our own crew. Every project starts with a free consultation, and the CAD plan is included."),
]

SPEC = {
 "slug": "rebel",
 "num": "14",
 "date": "2026-11-20",
 "modified": "2026-12-08",
 "title": "Rebel: Ipe Pool Deck, Travis Heights, Austin | Red Agave",
 "desc": "Travis Heights, Austin backyard by Red Agave: two ipe decks, one built around a dark pool, with a row of loungers and a bamboo screen.",
 "og_title": "Rebel: Ipe Deck Around a Dark Pool With a Bamboo Screen, Travis Heights | Red Agave",
 "headline": "Rebel: Ipe Deck Around a Dark Pool With a Bamboo Screen in Travis Heights, Austin, TX",
 "schema_desc": "Two ipe decks built by Red Agave Landscape at a house on Rebel in Travis Heights, Austin. The one shown wraps a dark pool, with a row of loungers and a bamboo screen along the fence. That deck runs along two sides of the pool, meets a band of pale coping, and turns the corner on a diagonal. Bamboo and broad-leaved plants grow along the pool behind a steel edge.",
 "schema_images": [D + "pool-ipe-deck-share.webp", G + "DSC04039.webp", G + "DSC04040.webp"],
 "share": D + "pool-ipe-deck-share.webp",
 "area": "Travis Heights, Austin, TX",
 "place": "Travis Heights, Austin, Texas",
 "crumb": "Rebel",
 "h1": "Rebel",
 "meta_a": "Residence &middot; Travis Heights, Austin, TX",
 "kicker": "Two ipe decks &middot; Dark pool &middot; Bamboo screen",
 "hero": IM("Ipe deck around a dark pool with pale coping in Travis Heights, Austin, with a row of loungers on the deck, a wood rocking chair, and a bamboo screen along the fence",
            (D + "ipe-deck-dark-pool-loungers-bamboo-800.webp", 800), (D + "ipe-deck-dark-pool-loungers-bamboo-1200.webp", 1200), (G + "DSC04039.webp", 1600)),
 "hero_pos": "50% 60%",
 "nar_eb": "The Project &middot; Travis Heights, Austin",
 "h2": "Ipe around dark water. Bamboo along the fence.",
 "pulse": "Ipe &middot; Dark Pool &middot; Bamboo",
 "paras": [
  'Red Agave Landscape built two ipe <a href="../services/custom-decks-austin-tx">decks</a> at this house on Rebel in Travis Heights, Austin. This one wraps a dark pool. A row of loungers sits on the deck, and a bamboo screen runs along the fence behind them.',
  'The deck runs along two sides of the pool and meets a band of pale coping at the water. At the corner of the pool the boards turn, and the two runs meet on a diagonal.',
  'The bamboo grows above the fence line. Along the far side of the pool a steel edge holds the planting bed, with broad-leaved plants in front of the bamboo and the coping below them. See our guide to <a href="../blog/pool-landscaping-ideas-austin-tx">pool landscaping</a>.',
  'Our guide to <a href="../blog/ipe-vs-composite-decking-austin-tx">ipe and composite decking</a> compares the two for Austin yards.',
 ],
 "figs": [
  {"im": IM("Ipe deck boards meeting on a diagonal at the corner of a dark pool, with loungers and a bamboo screen along the fence behind, in Travis Heights, Austin",
            (D + "ipe-deck-corner-bamboo-screen-800.webp", 800), (G + "DSC04040.webp", 1600)),
   "ratio": "4/3", "cap_a": "01 &middot; Deck", "cap_b": "Boards meet on a diagonal"},
  {"im": IM("Ipe deck in the foreground beside a dark pool with pale coping, with a row of loungers and tall bamboo along the fence under trees, in Travis Heights, Austin",
            (D + "ipe-deck-pool-loungers-under-trees-800.webp", 800), (G + "DSC04041.webp", 1200)),
   "cap_a": "02 &middot; Pool", "cap_b": "Dark water / pale coping"},
  {"im": IM("Wood rocking chair on an ipe deck beside a dark pool with pale coping, with loungers and a bamboo screen behind, in Travis Heights, Austin",
            (D + "ipe-deck-rocking-chair-pool-coping-800.webp", 800), (G + "DSC04042.webp", 1600)),
   "ratio": "4/3", "cap_a": "03 &middot; Screen", "cap_b": "Bamboo along the fence"},
  {"im": IM("Tall bamboo against a wood fence behind a steel edge, with broad-leaved plants in mulch along the pale coping of a dark pool, in Travis Heights, Austin",
            (D + "bamboo-steel-edge-plants-pool-coping-800.webp", 800), (G + "DSC04049.webp", 1200)),
   "cap_a": "04 &middot; Planting", "cap_b": "Bamboo / steel edge / broad leaves"},
 ],
 "statement": ("Ipe and Dark Water", "Deck. Pool. <em>Bamboo.</em>"),
 "pins": [
  {"im": zoom("Close view of ipe deck boards and pale pool coping, with a wood rocking chair at the edge of a dark pool, in Travis Heights, Austin",
              "zoom-ipe-deck-boards-rocking-chair"),
   "eb": "Deck &middot; 01", "h": "Ipe", "pulse": "Two Sides of the Pool",
   "text": "The ipe deck runs along two sides of the pool and meets the coping in a straight line. At the corner the boards turn and meet on a diagonal."},
  {"im": zoom("Close view of a dark pool with pale coping and an ipe deck with loungers beside it, in Travis Heights, Austin",
              "zoom-dark-pool-pale-coping-ipe-deck"),
   "eb": "Water &middot; 02", "h": "Dark Pool", "pulse": "Pale Coping",
   "text": "The pool is dark, with a band of pale coping around it. The water reflects the trees and the bamboo above it."},
  {"im": zoom("Close view of tall bamboo and a panel of bamboo poles along a wood fence, with broad-leaved plants below, behind an ipe deck and a dark pool in Travis Heights, Austin",
              "zoom-bamboo-screen-along-fence"),
   "eb": "Screen &middot; 03", "h": "Bamboo", "pulse": "Along the Fence",
   "text": "Bamboo runs along the fence behind the loungers and grows above the fence line. A panel of bamboo poles covers part of the fence, with broad-leaved plants at its foot."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "chapters": [
   ("01 / Decks", "Ipe", ["Two ipe decks on the property", "Pool deck on two sides of the pool", "Boards meet on a diagonal at the corner", "Deck meets the pale pool coping"]),
   ("02 / Screen", "Bamboo", ["Bamboo screen along the fence", "Bamboo above the fence line", "Panel of bamboo poles on the fence"]),
   ("03 / Planting", "Along the Pool", ["Steel edge along the planting bed", "Broad-leaved plants", "Bamboo behind them"]),
  ],
  "meta": [("Area", "Travis Heights"), ("Decks", "Two, in Ipe"), ("Water", "Dark Pool"), ("Screen", "Bamboo")],
 },
 "faqs": FAQS,
 "links": [
  ("../services/custom-decks-austin-tx", "Custom decks"),
  ("../services/pools-austin-tx", "Pools"),
  ("../blog/ipe-vs-composite-decking-austin-tx", "Ipe vs composite decking"),
  ("../blog/pool-landscaping-ideas-austin-tx", "Pool landscaping ideas"),
  ("../services/landscape-design-austin-tx", "Landscape design in Austin"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "madison", "eb": "Next / 02", "title": "<em>Madison.</em>",
          "im": IM("Black tapered steel planter on two turf steps with light under its upper rim, a second planter behind it, and a boulder fire pit burning on a square of turf at dusk, in Crestview, Austin",
                   (NX + "IMG_8949-600.webp", 600), (NX + "IMG_8949.webp", 1200))},
}

build(ROOT, SPEC)
