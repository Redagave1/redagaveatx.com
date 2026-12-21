"""Fire pits service page, rebuilt 2026-12-02.

Why: an AI visibility benchmark (2026-12-01) found ChatGPT and Gemini already cite this page for fire pit searches,
while Google's AI answers do not. Its advice was to improve this address, lead with real builds, and treat the
floating fire pits as the signature example under the plain search words (custom fire pits, fire pit installation).

FACT NOTE: every build detail is the owner's, taken from the project pages and posts built on his facts
(Crestview floating boulder, Lewis Mountain fire pan in a boulder, Holly floating concrete fire pit, Circle C boulder
in a deck step, Pearson Ranch steel fire pit, Cedar Creek, Southeast Austin). Owner, 2026-11-28: we weld fire pits from
1/4 inch steel, the designs cannot be bought online, boulder fire pits are granite, limestone and basalt, and the
burners are made custom. The City's wood fire rules were read on austintexas.gov on 2026-11-22.
Owner, 2026-12-02: "we also do wood burning fire pits." and "they need fire brick". Owner, 2026-12-02: "fire pits 2-5 days. Yes wood fire ones need fire brick".
Dropped from the old page because no owner source exists: bowl sizes, "3 to 7 days", HOA claims, the permit answer,
price tiers. No prices on service pages.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from svc_lib import build, fig, step, sec
from svc_extra import check, AREAS, STANDING

ROOT = sys.argv[1]
SLUG = "fire-pits-austin-tx"
P = "images/projects/"


def I(path, alt):
    with Image.open(os.path.join(ROOT, path)) as im:
        w, h = im.size
    return (path, w, h, alt)


FAQS = [
    ("Who builds custom fire pits in Austin, TX?",
     "Red Agave Landscape designs and builds custom fire pits in Austin, TX. We weld 1/4 inch steel, set fire into granite, limestone, and basalt boulders, pour concrete fire pits, and make our own burners. The fire pit, the seating area, the lighting, and the planting are drawn on one plan and built by our own crew."),
    ("What kinds of fire pits do you build?",
     "Welded steel fire pits, boulder fire pits, concrete fire pits, and fire pits that look like they float, gas or wood-burning. Built examples include a boulder that floats on a steel pipe in Crestview, a steel fire pan anchored into a boulder in Southwest Austin, and a concrete fire pit on hidden legs in East Austin."),
    ("Do you make your own fire pits and burners?",
     "Yes. We cut and weld the steel and make the burners ourselves, so each fire pit is made for its spot. These are not catalog fire pits, and the designs cannot be bought online."),
    ("What is a floating fire pit?",
     "A fire pit built so that what holds it up is hidden. In Crestview a boulder sits on a steel pipe over mirrors, with the gas line inside the pipe. In East Austin a concrete fire pit stands on hidden legs with light under it."),
    ("Do you build wood-burning fire pits?",
     "Yes. We build wood-burning fire pits as well as gas fire pits, and we line them with fire brick. Austin Fire's rules for a recreational wood fire at a single-family home: no more than 3 feet across and 2 feet high, at least 25 feet from structures and other combustible materials, with dry grass and leaves cleared for 10 feet around it."),
    ("How long does it take to build a fire pit?",
     "Most fire pits take 2 to 5 days to build. The drawing and the itemized quote come first, and the gas connection is made by a licensed plumber."),
    ("Who connects the gas line for a gas fire pit?",
     "A licensed plumber makes the gas connection. We plan the route of the gas line on the drawing, build the fire pit and its burner, and bring in the plumber for the connection."),
    ("How much does a custom fire pit cost in Austin?",
     "Every fire pit is priced from its own plan, in an itemized written quote. The price follows the material, the size, the burner, the length of the gas line, and the ground and seating built around it. The consultation is free, and the CAD plan is included."),
    ("Can you add a fire pit to an existing patio or deck?",
     "Yes. In Circle C we set a boulder fire pit into the lower step of a new deck that was laid over an old flagstone patio."),
    ("Do you design the area around the fire pit?",
     "Yes. The owner draws the fire pit, the hard ground around it, the seating, the lighting, and the planting on one CAD plan, and our own crew builds all of it."),
]

S = ""

S += sec("Built Work", "What Kinds of Fire Pits Does Red Agave Build?", f"""    <p>These are fire pits we have built in the Austin area. Each one was drawn for its yard, welded or set by our own crew, and fitted with a burner we made.</p>
    <table class="cost-table">
      <thead><tr><th>Fire Pit</th><th>How It Is Built</th><th>Where</th></tr></thead><tbody>
      <tr><td>Floating boulder fire pit</td><td>A black diamond boulder mounted on a steel pipe, with mirrors under it, so the boulder looks like it floats. The gas line runs through the pipe.</td><td><a href="../projects/madison">Crestview, Austin</a></td></tr>
      <tr><td>Fire pan in a boulder</td><td>A custom welded steel pan anchored into a boulder, in a gravel seating area below a two-level deck.</td><td><a href="../projects/blazyk">Lewis Mountain, Southwest Austin</a></td></tr>
      <tr><td>Floating concrete fire pit</td><td>A concrete fire pit on hidden legs, with light under it, set among marbled concrete pads.</td><td><a href="../projects/riverview">Holly, East Austin</a></td></tr>
      <tr><td>Boulder fire pit in a deck</td><td>A boulder fire pit set into the lower step of a composite deck.</td><td><a href="../projects/hopeland">Circle C</a></td></tr>
      <tr><td>Welded steel fire pit</td><td>A square steel frame turned like a diamond, with rounded volcanic rock in the burner bed, set among boulders and ferns.</td><td><a href="../projects/axehandle">Pearson Ranch, Northwest Austin</a></td></tr>
      <tr><td>Steel fire pit beside a pool</td><td>A floating steel fire pit filled with aqua fire glass, at the edge of a pool.</td><td><a href="../projects/flycatcher">Cedar Creek</a></td></tr>
      <tr><td>Two steel fire pits at a water feature</td><td>A curved steel fire pit that follows a round water feature, with a custom burner, and a square steel pan resting between two boulders.</td><td><a href="../projects/southeast-austin-water-feature">Southeast Austin</a></td></tr>
      </tbody></table>
    {fig([I(P + "madison/IMG_9007-800.webp", "Black diamond boulder fire pit burning over dark fire glass above a square of turf framed in concrete, with a fern frond beside it and a tapered steel planter behind, in Crestview, Austin"),
          I(P + "riverview/IMG_9999-800.webp", "Black rectangular fire pit at dusk with flames over dark rock and warm light glowing under it onto a square of turf, on marbled concrete pads edged in steel, in Holly, East Austin")],
         "Left: the floating boulder fire pit in Crestview. Right: the floating concrete fire pit in East Austin, lit from under.")}
    {fig([I(P + "blazyk/zoom-steel-fire-pan-anchored-in-boulder-800.webp", "Close view of a square steel fire pan full of flames, anchored into the side of a large boulder above dark rock, with a second flame in a low boulder beside it and ferns behind, in Southwest Austin"),
          I(P + "blazyk/court-fire-pit-benches-1200.webp", "Gravel fire court in a backyard in Southwest Austin with a steel fire pan on boulders, slatted wood benches on two sides, and lawn beyond")],
         "Southwest Austin: a welded steel fire pan anchored into a boulder, and the seating area built around it.", wide=True)}
    {fig([I(P + "hopeland/IMG_9652-800.webp", "Low deck platform with a boulder fire pit and light under its edge, with small lights set in river rock, in Circle C, Austin"),
          I(P + "axehandle/IMG_8512.webp", "Square steel fire pit turned like a diamond, seen from above with flames over volcanic rock, among granite boulders, ferns, and river rock beside concrete pads, in Pearson Ranch, Northwest Austin")],
         "Left: a boulder fire pit on a deck platform in Circle C. Right: a welded steel fire pit among boulders in Pearson Ranch.")}
    <p>All of them are in one place in <a href="../blog/fire-pits-we-built-austin-tx">19 fire pits we built around Austin</a>. More on how these are made is in our post on <a href="../blog/welded-steel-fire-pits-austin-tx">welded steel and boulder fire pits</a>, the Crestview boulder is taken part by part in <a href="../blog/floating-boulder-fire-pit-austin-tx">how a floating boulder fire pit is built</a>, and one yard is shown from plan to finish in <a href="../blog/custom-fire-pits-austin-tx">custom fire pits in Austin</a>.</p>""")

S += sec("Materials", "What Are Our Fire Pits Made Of?", f"""    <p>Steel, stone, and concrete, with a burner made for each one.</p>
    <ul>
      <li><strong>Steel:</strong> 1/4 inch steel, cut and welded by our own crew. A pan, a tray, a trough, or a curve is made to the size the drawing calls for.</li>
      <li><strong>Boulders:</strong> granite, limestone, and basalt. The fire burns in the boulder itself or in a steel pan anchored into it.</li>
      <li><strong>Concrete:</strong> poured for the yard, as in the floating fire pit in East Austin.</li>
      <li><strong>Burners:</strong> made by us for each fire pit, so the flame fits the shape.</li>
      <li><strong>Fill:</strong> volcanic rock or fire glass over the burner.</li>
      <li><strong>Fire brick:</strong> the lining of a wood-burning fire pit.</li>
    </ul>
    <p>A fire pit from a catalog comes in the sizes the catalog has. Ours is made for the spot, and the designs cannot be bought online. The same 1/4 inch steel goes into our <a href="steel-edging-austin-tx">steel edging</a> and <a href="custom-planters-austin-tx">custom planters</a>, so the fire pit matches the rest of the yard.</p>
    {fig([I(P + "flycatcher/IMG_8855-800.webp", "Artificial grass running up to the stone coping of a pool, beside a floating steel fire pit filled with aqua fire glass, in Cedar Creek, TX"),
          I(P + "se-austin-fire-water/17-fire-pit-burner-pan-boulders-800.webp", "Square steel fire pit pan with a ring burner resting between two boulders in Southeast Austin")],
         "Left: a steel fire pit with aqua fire glass beside a pool in Cedar Creek. Right: a steel pan and its ring burner set between two boulders in Southeast Austin.", wide=True)}""", alt=True)

S += sec("Fuel", "Gas or Wood?", f"""    <p>We build both. For a gas fire pit we make the burner ourselves, and a licensed plumber makes the gas connection. Gas lights at once and leaves no ash, which suits a fire pit on a deck, by a pool, or close to the house.</p>
    <p>We also build wood-burning fire pits. A wood-burning fire pit needs fire brick, so we line ours with it. Wood has its own rules in Austin. Austin Fire's page on <a href="https://www.austintexas.gov/fire/recreational-fire-safety-single-family-homes-and-duplexes" target="_blank" rel="noopener">recreational fire safety</a> sets them for single-family homes and duplexes:</p>
    <ul>
      <li>A recreational fire is no more than 3 feet across and 2 feet high.</li>
      <li>It is at least 25 feet from structures and other combustible materials.</li>
      <li>Dry grass, leaves, and other combustibles are cleared for at least 10 feet around it.</li>
    </ul>
    <p>Our guide to <a href="../blog/gas-vs-wood-fire-pit-austin-tx">gas and wood fire pits</a> compares the two. If your home is in an HOA, read its rules first: we have guides for <a href="../blog/circle-c-hoa-landscape-approval-austin-tx">Circle C</a>, <a href="../blog/steiner-ranch-hoa-landscape-approval-austin-tx">Steiner Ranch</a>, and <a href="../blog/mueller-hoa-landscape-approval-austin-tx">Mueller</a>.</p>""")

S += sec("Process", "How Is a Fire Pit Designed and Installed?", f"""    <p>On one plan, by one crew.</p>
      {step(1, "Free Consultation", "We walk the yard with you and look at where the fire goes, where people sit, and where the gas comes from.")}
      {step(2, "CAD Plan", "The owner of Red Agave draws the fire pit, the ground around it, the seating, the lighting, and the planting on one plan. The plan is included.")}
      {step(3, "Itemized Quote", "You get an itemized written quote and approve the materials in writing before we build.")}
      {step(4, "Build", "Our own crew cuts and welds the steel, sets the boulder, or pours the concrete, and makes the burner. A licensed plumber makes the gas connection.")}
      {step(5, "First Fire", "We light it with you and walk through how it runs.")}
    <p>Most fire pits take 2 to 5 days to build.</p>
    <p>See how a project runs on our <a href="../process">process</a> page, how the drawing is made on our <a href="landscape-design-austin-tx">landscape design</a> page, and finished drawings on our <a href="../designs">design plans</a> page.</p>""", alt=True)

S += sec("The Setting", "What Goes Around a Fire Pit?", f"""    <p>A fire pit is the center of a seating area, so we design the two together.</p>
    <ul>
      <li><strong>Hard ground:</strong> gravel, concrete, or pavers at the fire. See our <a href="patios-austin-tx">patios</a> page and our post on <a href="../blog/backyard-fire-pit-area-ideas-austin-tx">designing a fire pit area</a>.</li>
      <li><strong>Seating:</strong> benches built for the space. In Southwest Austin we cantilevered the custom built bench to save room.</li>
      <li><strong>Shape:</strong> our post on <a href="../blog/round-vs-square-fire-pit-austin-tx">round and square fire pits</a> shows how the shape sets the seating.</li>
      <li><strong>Light:</strong> light under the fire pit or along a steel edge. See our <a href="landscape-lighting-austin-tx">landscape lighting</a> page.</li>
      <li><strong>Planting:</strong> our post on <a href="../blog/plants-around-a-fire-pit-austin-tx">plants around a fire pit</a> shows what we planted beside three of ours, with the City's guidance on plants near a flame.</li>
      <li><strong>Water:</strong> fire beside a pool or a fountain. See our <a href="water-features-austin-tx">water features</a> page.</li>
    </ul>
    {fig([I(P + "se-austin-fire-water/21-water-feature-curved-fire-pit-dusk-800.webp", "Curved steel fire pit burning at the foot of a round raised water feature at dusk, with a steel planter behind, in Southeast Austin")],
         "Southeast Austin: a curved steel fire pit that follows the edge of a round water feature.")}""")

S += sec("Cost", "What Drives the Cost of a Fire Pit?", f"""    <p>Every fire pit is priced from its own plan, in an itemized written quote. These are the things that move the number:</p>
    <ul>
      <li><strong>The material:</strong> welded steel, a boulder, or poured concrete.</li>
      <li><strong>The size and shape:</strong> a pan, a long trough, or a curve.</li>
      <li><strong>The burner:</strong> each one is made for its fire pit.</li>
      <li><strong>The gas line:</strong> how far the fire pit sits from the gas supply.</li>
      <li><strong>The setting:</strong> the patio, seating, lighting, and planting built around it.</li>
    </ul>
    <p>Our <a href="../blog/landscaping-cost-austin-tx">landscaping cost guide</a> gives published ranges for outdoor projects in Austin. The consultation is free, and the CAD plan is included.</p>""", alt=True)

S += sec("Fire Pit or Fireplace", "Fire Pit or Outdoor Fireplace?", f"""    <p>A fire pit is open on every side, so people sit around it. An outdoor fireplace is a wall with a firebox, so it faces one way and gives a covered patio a back wall. We build both.</p>
    <p>A fire pit is one part of a finished yard. See our <a href="luxury-landscaping-austin-tx">high-end landscaping</a>, <a href="outdoor-kitchens-austin-tx">outdoor kitchens</a>, <a href="pergolas-austin-tx">pergolas</a>, and <a href="xeriscape-austin-tx">xeriscape</a> pages, and our <a href="../featured">Signature Projects</a>.</p>
    {AREAS}
    {STANDING}""")

ANSWER = ("Red Agave Landscape designs and builds custom fire pits in Austin, TX: welded 1/4 inch steel fire pits, boulder fire pits in granite, limestone, and basalt, "
          "concrete fire pits, and fire pits that look like they float, for gas or for wood. We weld the steel and make the burners ourselves, so the designs are not ones you can buy online. "
          "The fire pit, the seating area, the lighting, and the planting are drawn on one plan by the owner and built by our own crew. "
          "We have built more than 750 projects in the Austin area since 2009. Text 512-695-7566.")

check(S, ANSWER, *[q + " " + a for q, a in FAQS])

build(ROOT, dict(
    slug=SLUG, crumb="Fire Pits", h1="Custom Fire Pits",
    title="Custom Fire Pits Austin TX | Fire Pit Builder & Installation",
    desc="Custom fire pits in Austin, TX, gas or wood-burning: welded steel, boulder, concrete, and floating fire pits built by our own crew. Free consultation.",
    og_img="https://www.redagaveatx.com/images/projects/madison/floating-boulder-fire-pit-tapered-planter-share.webp",
    bg_l="../images/gallery/IMG_5491.webp",
    bg_s="../images/gallery/IMG_5491-640.webp",
    answer_h2="Who Builds Custom Fire Pits in Austin, TX?",
    answer=ANSWER,
    sections=S, faqs=FAQS, cta="Design Your Fire Pit",
    service_name="Custom Fire Pits", service_type="Fire pit design and installation",
    service_desc="Custom fire pit design and installation in Austin, TX from Red Agave Landscape: welded 1/4 inch steel fire pits, boulder fire pits in granite, limestone, and basalt, concrete fire pits, floating fire pits, gas and wood-burning, with burners made in-house, drawn on one plan and built by our own crew."))
