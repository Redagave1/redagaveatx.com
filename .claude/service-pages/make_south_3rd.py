"""Builds projects/south-3rd.html (Signature Project 13, South Austin).
Jensen, 2026-12-08: "Boulder stream is s 3rd. We need to make that a signature project. we took down a shed and made a
patio area with welded steel. There is a fire pit suspended between 2 boulders. We made the fire pit of steel. There are
lights and water under the fire pit. One of the boulders is a fountain. We also have a fog machine."
Facts: those words and what the photos plainly show (ferns, grasses, lava rock, dark rock and river pebbles, gravel,
lighting along the inside of the steel, a line of light around the gravel, uplights along the fence).
Not said, so not on the page: gas or wood, any size, the year, the plant names, the stone of the boulders, the neighborhood
(South 3rd runs through more than one, so the page says South Austin).
Until 2026-12-08 this was a regular page at /projects/boulder-stream-steel-fire-trough (301 redirect in netlify.toml).
The image folder kept its name. Photos are gallery originals: IMG_5466 (hero), 5474, 8177, 8168, 8191;
zoom-ins from IMG_5466, 8186, 8182, 5451.
Registration (card and ItemList entry in featured.html, sitemap, netlify redirects, llms.txt line) was done by hand 2026-12-08.
Run: python3 -I .claude/service-pages/make_south_3rd.py .
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import proj_lib
from proj_lib import build, IM

# A short name takes the large hero title, as on Padua and Chrysler Bend. Six blueprint lists sit in two rows of three.
proj_lib.CSS_ADD += """.thr-title-x{font-size:clamp(84px,15vw,236px);line-height:.88;padding-top:0}
.thr-scrim{background:linear-gradient(180deg,rgba(10,10,10,.6) 0%,rgba(10,10,10,.3) 20%,rgba(10,10,10,.08) 38%,rgba(10,10,10,.14) 52%,rgba(10,10,10,.76) 78%,rgba(10,10,10,.92) 100%)}
@media(min-width:901px){.bp-chapters{grid-template-columns:repeat(3,1fr)}.bp-chap:nth-child(3n){border-right:none}.bp-chap:nth-child(n+4){border-top:1px solid var(--line)}}
"""

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
D = "images/projects/boulder-stream-steel-fire-trough/"
G = "images/gallery/"
NX = "images/projects/pool-ipe-deck-bamboo-screen/"

def zoom(alt, name):
    return IM(alt, (f"{D}{name}-800.webp", 800), (f"{D}{name}-1125.webp", 1125))

FAQS = [
 ("What was in this yard before Red Agave built it?",
  "A shed. Red Agave Landscape took the shed down and built a patio area with welded steel in its place."),
 ("How is the fire pit held up?",
  "It is suspended between two boulders. We made the fire pit of steel, and it spans from one boulder to the other, with lights and water under it."),
 ("Where does the water come from?",
  "From a boulder. One of the boulders is a fountain. Water rises in the top of the stone, pours off its side beside the fire pit, and runs down through the rocks as a stream."),
 ("What makes the fog over the water?",
  "A fog machine. The fog drifts over the water and between the boulders."),
 ("How is it lit?",
  "Lights under the fire pit light the water below it. Lighting also runs along the inside of the welded steel and washes the ferns, the grasses, and the boulders, and a line of light traces the gravel behind the fire."),
 ("Who designed and built it?",
  "Red Agave Landscape designed it, and it was built by our own crew. Every project starts with a free consultation, and the CAD plan is included."),
]

HERO_ALT = ("Steel fire pit suspended between two boulders and burning over lava rock, with lit water running under it and dark rock along the water, "
            "on a gravel patio area in South Austin")

SPEC = {
 "slug": "south-3rd",
 "num": "13",
 "date": "2026-11-20",
 "modified": "2026-12-08",
 "title": "South 3rd: Steel Fire Pit Between Two Boulders | Red Agave",
 "desc": "South Austin backyard by Red Agave: a steel fire pit suspended between two boulders over lit water, a boulder fountain, a fog machine, and welded steel.",
 "og_title": "South 3rd: A Steel Fire Pit Suspended Between Two Boulders Over Lit Water | Red Agave",
 "headline": "South 3rd: A Steel Fire Pit Suspended Between Two Boulders, a Boulder Fountain, and Fog in South Austin, TX",
 "schema_desc": "A backyard on South 3rd in South Austin where a shed stood. Red Agave Landscape took the shed down and built a patio area with welded steel. A steel fire pit made by Red Agave is suspended between two boulders, with lights and water under it. One of the boulders is a fountain, and a fog machine sends fog over the water. Lighting runs along the inside of the steel, and ferns and grasses fill the beds between the boulders.",
 "schema_images": [D + "boulder-stream-fire-trough-share.webp", G + "IMG_5466.webp", G + "IMG_8177.webp"],
 "share": D + "boulder-stream-fire-trough-share.webp",
 "area": "South Austin, TX",
 "place": "South Austin, Texas",
 "crumb": "South 3rd",
 "h1": "South 3rd",
 "meta_a": "Residence &middot; South Austin, TX",
 "kicker": "Suspended steel fire pit &middot; Boulder fountain &middot; Fog &middot; Welded steel",
 "hero": IM(HERO_ALT, (D + "steel-fire-pit-suspended-between-two-boulders-800.webp", 800),
            (D + "steel-fire-pit-suspended-between-two-boulders-1200.webp", 1200), (G + "IMG_5466.webp", 1600)),
 "hero_pos": "50% 55%",
 "nar_eb": "Design Intent &middot; South Austin",
 "h2": "A shed came down. Fire went up between two boulders.",
 "pulse": "Steel &middot; Boulders &middot; Water &middot; Fog &middot; Light",
 "paras": [
  'Red Agave Landscape designed and built this backyard on South 3rd in South Austin. A shed stood here. We took it down and built a patio area with welded <a href="../services/steel-edging-austin-tx">steel</a>. At its center, a steel <a href="../services/fire-pits-austin-tx">fire pit</a> is suspended between two boulders, with lights and water under it.',
  'We made the fire pit of steel. It spans from one boulder to the other and burns over lava rock. The water runs under it, and the lights under the fire pit light that water, so after dark there is flame above the steel and a glow below it.',
  'One of the boulders is a <a href="../services/water-features-austin-tx">fountain</a>. Water rises in the top of the stone, pours off its side beside the fire pit, and runs down through the rocks as a stream, over dark rock and river pebbles. We also put in a fog machine, and the fog drifts over the water and between the boulders.',
  'Welded steel holds the beds, and gravel covers the patio area around them. <a href="../services/landscape-lighting-austin-tx">Lighting</a> runs along the inside of the steel and washes the ferns, the grasses, and the boulders. A line of light traces the gravel behind the fire, and uplights pick out the planting along the fence.',
 ],
 "figs": [
  {"im": IM("Steel fire pit burning over lava rock at dusk, suspended above a stream with water pouring from a boulder beside it, dark rock and river pebbles along the water, and a steel edge in front, in South Austin",
            (D + "steel-fire-trough-boulder-stream-dusk-800.webp", 800), (D + "steel-fire-trough-boulder-stream-dusk-1200.webp", 1200), (G + "IMG_5474.webp", 1600)),
   "ratio": "4/3", "cap_a": "01 &middot; Fountain", "cap_b": "Water from a boulder"},
  {"im": IM("Welded steel beds stepping at angles through gravel at dusk, seen from above, with ferns and grasses lit from inside the steel, boulders around a lit stream with fog on the water, a boulder fountain, and a steel fire pit burning between two boulders, in South Austin",
            (D + "welded-steel-beds-boulder-stream-from-above-800.webp", 800), (G + "IMG_8177.webp", 1200)),
   "cap_a": "02 &middot; Steel", "cap_b": "Patio area / welded steel"},
  {"im": IM("Bed of welded steel with a boulder stream, ferns, and grasses at dusk, lit along the inside of the steel, with a steel fire pit burning behind and gravel beside it, in South Austin",
            (D + "lit-steel-edged-bed-stream-gravel-800.webp", 800), (G + "IMG_8168.webp", 1600)),
   "ratio": "4/3", "cap_a": "03 &middot; Light", "cap_b": "Lit steel / gravel"},
  {"im": IM("Boulder stream after dark with fog over the water, ferns and grasses lit from the welded steel, and a steel fire pit burning inside a line of light, in South Austin",
            (D + "boulder-stream-mist-lit-edging-night-800.webp", 800), (G + "IMG_8191.webp", 1600)),
   "ratio": "4/3", "cap_a": "04 &middot; Fog", "cap_b": "Fog over the water"},
 ],
 "statement": ("Fire Over Water", "Two boulders. <em>One steel fire pit between them.</em>"),
 "pins": [
  {"im": zoom("Close view of a steel fire pit suspended between two boulders, burning over lava rock, with lit water running under it and a line of light across the gravel behind, in South Austin",
              "zoom-steel-fire-pit-between-two-boulders-lit-water"),
   "eb": "Fire &middot; 01", "h": "Suspended", "pulse": "Steel &middot; Between Two Boulders",
   "text": "We made the fire pit of steel. It is suspended between two boulders, with lights and water under it, and it burns over lava rock."},
  {"im": zoom("Close view at night of a boulder fountain with water rising in the top of the stone and pouring off its side into a lit stream, with a steel fire pit burning between two boulders behind, in South Austin",
              "zoom-water-pouring-from-boulder-fire-trough"),
   "eb": "Water &middot; 02", "h": "Boulder Fountain", "pulse": "One Boulder &middot; Lit Water",
   "text": "One of the boulders is a fountain. Water rises in the top of the stone and pours off its side, and lights under the fire pit light the water as it runs past."},
  {"im": zoom("Close view of fog drifting over a boulder stream at dusk, with ferns and grasses in a bed of lit welded steel and a steel fire pit burning behind, in South Austin",
              "zoom-boulder-stream-ferns-steel-bed"),
   "eb": "Fog &middot; 03", "h": "Fog Machine", "pulse": "Over the Water",
   "text": "A fog machine sends fog over the water. It drifts between the boulders and through the ferns."},
  {"im": zoom("Boulder stream, ferns, and grasses in an angled bed of welded steel lit from inside at dusk, with a steel fire pit burning behind and a line of light around the gravel, in South Austin",
              "zoom-lit-steel-edging-stream-dusk"),
   "eb": "Steel &middot; 04", "h": "Welded Steel", "pulse": "Lit From Inside",
   "text": "Welded steel holds the beds of the patio area. Light runs along the inside of the steel and washes the ferns, the grasses, and the boulders."},
 ],
 "bp": {
  "title": "The <em>blueprint</em>.",
  "chapters": [
   ("01 / Before", "What Came Out", ["A shed", "Taken down by Red Agave"]),
   ("02 / Fire", "Suspended Fire Pit", ["Fire pit made of steel by Red Agave", "Suspended between two boulders", "Lights and water under it", "Lava rock"]),
   ("03 / Water", "Boulder Fountain", ["One of the boulders is a fountain", "Stream through the rocks", "Dark rock and river pebbles"]),
   ("04 / Fog", "Fog Machine", ["Fog machine", "Fog over the water", "Fog between the boulders"]),
   ("05 / Steel", "Patio Area", ["Patio area with welded steel", "Welded steel around the beds", "Gravel"]),
   ("06 / Light + Planting", "Lit Steel", ["Lighting along the inside of the steel", "Line of light around the gravel", "Uplights along the fence", "Ferns and grasses"]),
  ],
  "meta": [("Fire", "Suspended Steel Pit"), ("Water", "Boulder Fountain"), ("Effect", "Fog Machine"), ("Steel", "Welded")],
 },
 "faqs": FAQS,
 "links": [
  ("../services/fire-pits-austin-tx", "Custom fire pits"),
  ("../blog/welded-steel-fire-pits-austin-tx", "Welded steel fire pits"),
  ("../services/water-features-austin-tx", "Water features"),
  ("../services/steel-edging-austin-tx", "Steel edging"),
  ("../services/landscape-lighting-austin-tx", "Landscape lighting"),
  ("../blog/backyard-fire-pit-area-ideas-austin-tx", "Fire pit area ideas"),
  ("../services/landscape-design-austin-tx", "Landscape design in Austin"),
  ("../contact", "Free consultation"),
 ],
 "next": {"href": "rebel", "eb": "Next / 14", "title": "<em>Rebel.</em>",
          "im": IM("Ipe deck around a dark pool with a row of loungers and a bamboo screen along the fence in Travis Heights, Austin",
                   (NX + "ipe-deck-dark-pool-loungers-bamboo-800.webp", 800), (NX + "ipe-deck-dark-pool-loungers-bamboo-1200.webp", 1200))},
}

build(ROOT, SPEC)
