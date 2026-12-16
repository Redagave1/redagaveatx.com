"""Rebuilds services/xeriscape-austin-tx.html (2026-12-16) in the current service-page format.

    python3.14 .claude/service-pages/make_xeriscape.py .

WHY: DataForSEO, 2026-12-16, phone results from Austin: for "xeriscaping austin" Google showed our
hardscape-vs-xeriscape post at 15 and the how-to post at 28, not this page. The old page named no real project and
carried claims with no source. This one leads with built yards and buyer questions.

FACT NOTE: project details come from the Chrysler Bend, Dormarion and Strass Drive project pages (owner's facts).
Watering days, rebate rules, AgriLife and Property Code facts are the ones already sourced in our rebate guide
(read 2026-11-26) and benefits post (read November 2026). Plant ratings read on wildflower.org 2026-12-16.
Dropped because no source exists: "save 60% on water bills", "50-75% less water", "pays for itself within 2-3 years",
"adds 10-15% to home value", the 90-day plant replacement guarantee, "1-3 weeks", "most need zero irrigation".
Irrigation is not offered as a service here: 30 TAC 344.70 needs a licensed irrigator number on any such ad (see
make_irrigation.py). Rebate amounts are Austin Water's, not our prices, so they stay (owner rule on prices).
"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from svc_lib import build, fig, step, sec
from svc_extra import check, AREAS, STANDING

ROOT = sys.argv[1]
SLUG = "xeriscape-austin-tx"
PAGE = os.path.join(ROOT, "services", SLUG + ".html")
P = "images/projects/"
WF = "https://www.wildflower.org/plants/result.php?id_plant="
OUT = 'target="_blank" rel="noopener"'


def I(path, alt):
    with Image.open(os.path.join(ROOT, path)) as im:
        w, h = im.size
    return (path, w, h, alt)


def plant(name, pid, water, light, note):
    return f'<tr><td><a href="{WF}{pid}" {OUT}>{name}</a></td><td>{water}</td><td>{light}</td><td>{note}</td></tr>'


FAQS = [
    ("Who does xeriscaping in Austin, TX?",
     "Red Agave Landscape designs and builds xeriscapes in Austin, TX. The owner draws the planting, the gravel, the steel edging, and the lighting on one CAD plan, and our own crew builds it. We have built more than 750 projects in the Austin area since 2009."),
    ("How much does xeriscaping cost in Austin?",
     "Every xeriscape is priced from its own plan, in an itemized written quote. The price follows the size of the area, how much lawn comes out, the size of the plants, the gravel and stone, and the steel. The consultation is free, and the CAD plan is included."),
    ("Is xeriscaping just rocks and cactus?",
     "No. Texas A&M AgriLife Extension says a water-saving landscape does not have to be a cactus and rock garden. A xeriscape can be full of grasses, flowering shrubs, and trees. What makes it a xeriscape is that the plan, the soil, the plants, and the irrigation are chosen to need little water."),
    ("Does Austin pay you to replace your lawn?",
     "Austin Water's WaterWise Landscape rebate pays $100 for every 100 square feet of turf grass converted to native plant beds, up to $3,000 per property. At least 200 square feet has to be converted, and Austin Water has to approve the project before any work starts or anything is bought."),
    ("Does a gravel yard qualify for the Austin Water rebate?",
     "No. Austin Water's lawn rebate does not allow gravelscapes or artificial turf. It pays for planted beds that reach at least 50 percent plant coverage at maturity, with 2 to 3 inches of hardwood mulch. If you want the rebate, tell us first, because it changes the design."),
    ("Can my HOA stop me from xeriscaping?",
     "Section 202.007 of the Texas Property Code says a property owners' association cannot prohibit or restrict drought-resistant landscaping. The association can ask for a detailed plan and can regulate gravel, rocks, and cacti, but it cannot unreasonably deny the plan. The section has an exception for some very large developments."),
    ("Does a xeriscape need water?",
     "Yes, most of all at first. Texas A&M AgriLife Extension says trees and shrubs need more frequent watering from planting until they are well rooted, which can take two growing seasons. After that they are watered less often."),
    ("Can I keep some grass?",
     "Yes. A smaller lawn is part of xeriscaping, not a break from it. Our Southeast Austin front yard keeps lawn in front of the steel beds, and our Tarrytown yard keeps lawn beside them."),
    ("When is the best time to plant a xeriscape in Austin?",
     "Austin Water's lawn rebate sets two planting windows: March 1 to May 31, and September 1 to November 30. Planting in those months keeps new roots out of the worst of the summer."),
]

S = ""

S += sec("Built Work", "What Does a Xeriscape in Austin Look Like?", f"""    <p>Like a design, not an empty lot. These are front yards we have built in Austin, with steel to hold the lines and plants that hold their shape in August.</p>
    <table class="cost-table">
      <thead><tr><th>Yard</th><th>What We Built</th><th>What Grows There</th></tr></thead><tbody>
      <tr><td><a href="../projects/chrysler-bend">Southeast Austin</a></td><td>Three terraces of black steel where a slope used to be, filled with basalt gravel, with a floating triangle planter above them.</td><td>Variegated century agave, silver ponyfoot, silver santolina, maiden grass, and artichoke agave</td></tr>
      <tr><td><a href="../projects/dormarion">Tarrytown</a></td><td>A cantilevered steel planter welded off the planters that were already there, over gravel, river rock, and boulders.</td><td>Artichoke agaves in the planter, with grasses and a large agave behind</td></tr>
      <tr><td><a href="../projects/strass-drive">Central Austin</a></td><td>Oversized poured concrete pavers, with welded steel keeping black basalt apart from white marble gravel.</td><td>Barrel cacti in three square steel planters, and sky pencil holly along the house</td></tr>
      </tbody></table>
    {fig([I(P + "southeast-austin-triangle-planter/11-terraced-steel-beds-toward-front-door-1125.webp", "Xeriscape front yard with terraced black steel beds of basalt gravel, a variegated century agave in a floating triangle planter, and silver santolina, in Southeast Austin"),
          I(P + "dormarion/IMG_6295-800.webp", "Cantilevered black steel planters with artichoke agaves above pale gravel, dark river rock, a boulder, and concrete pads in a front yard in Tarrytown, Austin")],
         "Left: steel terraces and a century agave in Southeast Austin. Right: artichoke agaves in a cantilevered planter in Tarrytown.")}
    {fig([I("images/gallery/IMG_0991.webp", "Xeriscape bed of agaves, prickly pear, a fan palm, and pink grasses in pale gravel, held by a long steel edge, with a small lawn and a white house behind, in Austin"),
          I(P + "strass-drive/02-square-steel-planters-barrel-cacti-marble-gravel-1024.webp", "Square welded steel planters filled with basalt, each holding a barrel cactus, set in white marble gravel in front of a white house in Central Austin")],
         "Left: agaves, prickly pear, and grasses behind a steel edge, with a small lawn kept at the back. Right: barrel cacti in square steel planters in Central Austin.", wide=True)}
    <p>For layouts, see our <a href="../blog/front-yard-xeriscape-ideas-austin-tx">front yard xeriscape ideas</a>.</p>""")

S += sec("The Basics", "What Is Xeriscaping?", f"""    <p>Xeriscaping is designing a whole yard so it needs little water. It is not a yard full of rock. Texas A&amp;M AgriLife Extension teaches it as <a href="https://aggie-horticulture.tamu.edu/wp-content/uploads/sites/5/2010/10/waterconservation.pdf" {OUT}>seven principles</a>, and this is what each one means in an Austin yard:</p>
    <ul>
      <li><strong>The plan:</strong> the owner draws the whole yard before anything is dug.</li>
      <li><strong>The soil:</strong> Austin has shallow <a href="../blog/caliche-soil-preparation-austin-tx">caliche</a> and heavy clay, and the beds are prepared for the one you have.</li>
      <li><strong>The lawn:</strong> kept where you use it, and taken out where you only mow it.</li>
      <li><strong>The plants:</strong> chosen for sun, heat, and dry soil.</li>
      <li><strong>The water:</strong> put at the roots, where less of it is lost than with spray across the yard.</li>
      <li><strong>The mulch:</strong> gravel or hardwood mulch over the soil, so less water evaporates.</li>
      <li><strong>The upkeep:</strong> AgriLife says a well-designed water-saving landscape can cut maintenance by as much as 50 percent.</li>
    </ul>
    <p>Patios, walls, and steps are hardscape, and a xeriscape often uses them. Our post on <a href="../blog/hardscape-vs-xeriscape-austin-tx">hardscape vs xeriscape</a> explains where the two meet.</p>""", alt=True)

S += sec("Plants", "What Are the Best Xeriscape Plants for Austin?", f"""    <p>These all take Austin sun. The water and light ratings are from the <a href="https://www.wildflower.org/" {OUT}>Lady Bird Johnson Wildflower Center</a> in Austin, and each name links to its page there.</p>
    <table class="cost-table">
      <thead><tr><th>Plant</th><th>Water</th><th>Light</th><th>What It Does in a Yard</th></tr></thead><tbody>
      {plant("Century agave", "AGAM", "Low", "Sun", "The sculpture. It holds its shape all year.")}
      {plant("Artichoke agave", "AGPA4", "Low", "Sun", "A tight rosette for planters and gravel beds.")}
      {plant("Autumn sage", "SAGR4", "Low", "Sun", "A 2 to 3 foot shrub that blooms from March to November. Deer leave it alone.")}
      {plant("Blackfoot daisy", "MELE2", "Low", "Sun, part shade", "White flowers from March to November in dry, rocky soil.")}
      {plant("Damianita", "CHME3", "Low", "Sun", "A low evergreen mound with yellow flowers that grows on caliche.")}
      {plant("Flame acanthus", "ANQUW", "Low", "Sun, part shade", "Red and orange flowers from June to October.")}
      {plant("Mexican feathergrass", "NATE3", "Low", "Sun, part shade", "Fine blades that move in the wind. It needs good drainage.")}
      {plant("Silver ponyfoot", "DIAR2", "Medium", "Sun, part shade", "Silver groundcover that trails over a steel edge.")}
      </tbody></table>
    {fig([I("images/gallery/IMG_0106.webp", "Steel-edged gravel bed with Mexican feathergrass, a red yucca in bloom, and a mound of white flowers in front of a gray block wall, in Austin"),
          I("images/gallery/IMG_0103.webp", "Bottlebrush shrub covered in red blooms beside blue and purple agaves and dark lava boulders in pale decomposed granite, in Austin")],
         "Left: feathergrass and a red yucca in bloom behind a steel edge. Right: a bottlebrush with agaves and lava boulders in decomposed granite.")}
    <p>More plants we use: <a href="../blog/whales-tongue-agave-austin-tx">Whale&rsquo;s Tongue agave</a>, <a href="../blog/yucca-rostrata-austin-tx">Yucca rostrata</a>, <a href="../blog/giant-hesperaloe-austin-tx">giant hesperaloe</a>, <a href="../blog/texas-tuberose-austin-tx">Texas tuberose</a>, <a href="../blog/firecracker-fern-austin-tx">firecracker fern</a>, <a href="../blog/red-fairy-duster-austin-tx">red fairy duster</a>, <a href="../blog/arroyo-sweetwood-austin-tx">arroyo sweetwood</a>, and <a href="../blog/dioon-vs-sago-palm-austin-tx">Dioon</a>. Our <a href="../blog/native-plants-austin-landscaping">native plants guide</a> has the longer list, and our <a href="../blog/freeze-protection-plants-austin-tx">freeze guide</a> covers which plants to cover in winter.</p>""")

S += sec("Materials", "What Do We Build a Xeriscape With?", f"""    <ul>
      <li><strong>Steel edging:</strong> 1/4 inch steel, bent and welded on site, so the gravel stays in the bed. See our <a href="steel-edging-austin-tx">steel edging</a> page.</li>
      <li><strong>Steel planters and terraces:</strong> made by our own crew for the yard, to lift an agave or take out a slope. See our <a href="custom-planters-austin-tx">custom planters</a> page.</li>
      <li><strong>Gravel and rock:</strong> basalt, marble, river rock, and <a href="../blog/decomposed-granite-landscaping-austin-tx">decomposed granite</a>.</li>
      <li><strong>Boulders:</strong> set among the plants, not lined up along a bed.</li>
      <li><strong>Walks:</strong> poured concrete pads and flagstone.</li>
      <li><strong>Light:</strong> COB lights under a steel rim, so you see the glow and not the fixture. See our <a href="landscape-lighting-austin-tx">landscape lighting</a> page.</li>
    </ul>
    <p>Where a yard holds water, the fix comes before the planting. See our <a href="drainage-austin-tx">drainage</a> page.</p>""", alt=True)

S += sec("Rebates", "Does Austin Water Pay for Xeriscaping?", f"""    <p>Yes, for planted beds. Austin Water&rsquo;s WaterWise Landscape rebate pays $100 for every 100 square feet of lawn converted, up to $3,000 per property. The rules shape the design, so decide on the rebate before the plan is drawn:</p>
    <ul>
      <li><strong>Approval first:</strong> nothing is bought or built until Austin Water approves the project.</li>
      <li><strong>The lawn:</strong> at least 200 square feet is converted, and half of the lawn there now has to be healthy.</li>
      <li><strong>The plants:</strong> native and adapted plants that reach at least 50 percent coverage at maturity.</li>
      <li><strong>The mulch:</strong> 2 to 3 inches of hardwood mulch.</li>
      <li><strong>The season:</strong> planted March 1 to May 31, or September 1 to November 30.</li>
      <li><strong>Not allowed:</strong> gravelscapes, artificial turf, and water features in the converted area.</li>
    </ul>
    <p>So a gravel and agave yard like the ones above is a design choice, not a rebate project. Our <a href="../blog/austin-water-rebates-landscaping-austin-tx">guide to Austin Water rebates</a> has every rule, and the current amounts are on <a href="https://www.austintexas.gov/water/programs/rebates-tools-programs" {OUT}>Austin Water&rsquo;s rebates page</a>.</p>""")

S += sec("Watering Rules", "Why Does Xeriscaping Suit Austin?", f"""    <p>Because a lawn cannot get the water it wants here. <a href="https://www.austintexas.gov/water/find-your-watering-day" {OUT}>Austin Water</a> has kept the city in its Conservation Stage since September 2, 2025. For a home:</p>
    <ul>
      <li><strong>Automatic irrigation:</strong> one day a week, before 10 a.m. or after 7 p.m.</li>
      <li><strong>Drip irrigation and hose-end sprinklers:</strong> two days a week, in the same hours.</li>
      <li><strong>A hand-held hose:</strong> any time.</li>
    </ul>
    <p>Austin Water also lists a variance for a newly installed xeriscape that needs a special schedule while it roots in. In an HOA, <a href="https://statutes.capitol.texas.gov/Docs/PR/htm/PR.202.htm" {OUT}>Texas Property Code 202.007</a> keeps most associations from banning drought-resistant landscaping, though they can ask to see a plan. We have approval guides for <a href="../blog/circle-c-hoa-landscape-approval-austin-tx">Circle C</a>, <a href="../blog/steiner-ranch-hoa-landscape-approval-austin-tx">Steiner Ranch</a>, and <a href="../blog/mueller-hoa-landscape-approval-austin-tx">Mueller</a>.</p>
    <p>Still deciding? Compare <a href="../blog/xeriscape-vs-traditional-lawn-austin-tx">xeriscape and a lawn</a>, or read the <a href="../blog/xeriscaping-benefits-austin-tx">benefits of xeriscaping</a>.</p>""", alt=True)

S += sec("Process", "How Is a Xeriscape Designed and Installed?", f"""    <p>On one plan, by one crew.</p>
      {step(1, "Free Consultation", "We walk the yard with you and look at the sun, the soil, the slope, and where the water goes when it rains.")}
      {step(2, "CAD Plan", "The owner of Red Agave draws the beds, the plants, the steel, the gravel, and the lighting on one plan. The plan is included.")}
      {step(3, "Itemized Quote", "You get an itemized written quote and approve the materials in writing before we build.")}
      {step(4, "Build", "The lawn comes out and the beds are graded. Our own crew welds the steel, then sets the boulders, the plants, and the gravel.")}
      {step(5, "Watering Plan", "We walk the finished yard with you and go over how to water it while the plants root in.")}
    <p>Doing part of it yourself? Our guide to <a href="../blog/how-to-xeriscape-austin-tx">xeriscaping a lawn</a> covers the steps in order. After the build, our <a href="lawn-service-austin-tx">lawn service</a> looks after the grass you keep.</p>""")

S += sec("Cost", "What Drives the Cost of Xeriscaping?", f"""    <p>Every xeriscape is priced from its own plan, in an itemized written quote. These are the things that move the number:</p>
    <ul>
      <li><strong>The area:</strong> how much lawn comes out and how much bed goes in.</li>
      <li><strong>The plants:</strong> a large agave costs more than a small one that grows into its spot.</li>
      <li><strong>The ground:</strong> the gravel, the boulders, and the walks.</li>
      <li><strong>The steel:</strong> edging alone, or planters and terraces.</li>
      <li><strong>The site:</strong> slope, drainage, and what has to be hauled out.</li>
    </ul>
    <p>Our <a href="../blog/xeriscaping-cost-austin-tx">xeriscaping cost guide</a> gives ranges for Austin yards. The consultation is free, and the CAD plan is included.</p>
    <p>A xeriscape is one part of a finished yard. See our <a href="landscape-design-austin-tx">landscape design</a>, <a href="luxury-landscaping-austin-tx">high-end landscaping</a>, <a href="hardscaping-austin-tx">hardscaping</a>, <a href="patios-austin-tx">patios</a>, and <a href="fire-pits-austin-tx">custom fire pits</a> pages, and our <a href="../featured">Signature Projects</a>.</p>
    {AREAS}
    {STANDING}""", alt=True)

ANSWER = ("Red Agave Landscape designs and builds xeriscapes in Austin, TX: low-water front yards and backyards with agaves, native plants, grasses, gravel, boulders, "
          "and 1/4 inch steel edging, terraces, and planters welded by our own crew. The owner draws the plants, the steel, the gravel, and the lighting on one plan. "
          "We have built in Southeast Austin, Tarrytown, and Central Austin, with more than 750 projects in the Austin area since 2009. Text 512-695-7566.")

# "May 31" is a date, not the hedge word the check looks for.
check(*[t.replace("May 31", "") for t in [S, ANSWER] + [q + " " + a for q, a in FAQS]])

# The rebate amounts are Austin Water's, so "$" is allowed in those two places only.
import svc_lib
assert set(re.findall(r"\$[\d,]+", S + " ".join(a for _, a in FAQS))) == {"$100", "$3,000"}
svc_lib.BANNED.remove("$")
svc_lib.BANNED.remove(" may ")  # "to May 31"; the check above still refuses the hedge word

# The Austin Backyard Guide note sits outside <main> and is added after a build, so carry it over.
note = re.search(r'<div class="abg-note".*?</div>', open(PAGE, encoding="utf-8").read(), re.S).group(0)

build(ROOT, dict(
    slug=SLUG, crumb="Xeriscape", h1="Xeriscaping",
    title="Xeriscaping in Austin, TX | Design & Install | Red Agave",
    desc="Xeriscaping in Austin, TX: agaves, native plants, gravel, and welded steel edging, designed by the owner and built by our own crew. Free consultation.",
    og_img="https://www.redagaveatx.com/images/gallery/IMG_0991.webp",
    bg_l="../images/gallery/IMG_0991.webp",
    bg_s="../images/gallery/IMG_0991-640.webp",
    answer_h2="Who Does Xeriscaping in Austin, TX?",
    answer=ANSWER,
    sections=S, faqs=FAQS, cta="Design Your Xeriscape",
    service_name="Xeriscaping", service_type="Xeriscape design and installation",
    service_desc="Xeriscape design and installation in Austin, TX from Red Agave Landscape: low-water planting with agaves and native plants, gravel and boulders, and 1/4 inch steel edging, terraces, and planters, drawn on one plan and built by our own crew."))

s = open(PAGE, encoding="utf-8").read()
if "abg-note" not in s:
    s = s.replace("</main>", "</main>\n" + note, 1)
a = s.index('<div class="ft-col"><span class="ft-ct">Services</span>')
b = s.index("</div>", a)
col = s[a:b]; link = f'<a href="{SLUG}">Xeriscape</a>'
assert col.count(link) == 2
s = s[:a] + link.join(col.split(link)[:2]) + "".join(col.split(link)[2:]) + s[b:]  # the shell already lists Xeriscape
open(PAGE, "w", encoding="utf-8").write(s)
print("footer links to this page:", s[a:b].count(link), "| guide note:", s.count('class="abg-note"'))
