"""Backyard landscaping and design service page (2026-12-30).
Built for the backyard search family (backyard landscaping company, backyard design, backyard makeover, backyard remodel).
Every fact here is already published on a project page or a post; no prices on service pages.
Run: python3 .claude/service-pages/make_backyard.py .            (rebuilds the page only)
     python3 .claude/service-pages/make_backyard.py . --register (first time: hub card, sitemap, redirect, llms.txt)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svc_lib import build, register, fig, step, sec, H3
from svc_extra import check, AREAS, STANDING

ROOT = sys.argv[1]
SLUG = "backyard-landscaping-austin-tx"
P = "images/projects/"
D = "images/designs/"
W = P + "se-austin-fire-water/"

FAQS = [
    ("Who designs and builds backyards in Austin, TX?",
     "Red Agave Landscape is a backyard landscaping company in Austin. The owner draws every plan, and our own crew builds it: patios, decks, pergolas, fire pits, water features, outdoor kitchens, planting, turf, and lighting. We have built in Austin since 2009, with more than 750 projects."),
    ("What does a backyard landscaping company do?",
     "It designs the whole backyard as one plan and builds every part of it. We draw the floor, the shade, the fire, the water, the planting, and the lighting on one CAD plan, and one crew builds them in order, so the parts fit each other."),
    ("How do I start a backyard makeover in Austin?",
     "With a free on-site consultation. We walk the yard with you, take measurements, and study sun, shade, drainage, soil, and existing trees. The owner then draws the plan, and the CAD plan is included."),
    ("How long does a backyard design take?",
     "Design development takes 2 to 4 weeks, depending on the scope of the project."),
    ("Do you have to tear everything out for a backyard remodel?",
     "No. In three recent backyard makeovers we kept a live oak, a pergola frame, and a lawn. We build around what is worth keeping, and it is often the better design."),
    ("Can a sloped backyard be made usable?",
     "Yes. At the Overlook at Lewis Mountain in Southwest Austin we cut a bare slope into five level planes: three steel terraces and two deck levels, with a gravel fire court between them."),
    ("What can you do with a narrow or small backyard?",
     "Draw it to scale first, so every foot is planned. Our design plans page shows a narrow side yard built around a square pad and moving water, and a pool with a deck and a small courtyard on a tight lot."),
    ("Can you design a backyard around existing trees?",
     "Yes. Inside Austin city limits the City protects trees with a diameter of 19 inches or more, so the layout works around them. At Lewis Mountain the live oak stayed, and the terraces step down beneath it."),
    ("Do I need a permit for backyard landscaping in Austin?",
     "Most landscaping in Austin needs no building permit. A permit comes in for pools, retaining walls over 4 feet, large or attached decks, fences over 7 feet, and any work that affects a tree 19 inches or more in diameter. We handle the permits our projects need."),
    ("How much of my backyard can I cover with patio?",
     "The limit is the City of Austin's impervious cover rule, and it comes from the zoning district: 40 percent of the lot in SF-1, and 45 percent in SF-2 and SF-3. The house and the driveway count too. We check the lot's limit during design."),
    ("What does backyard landscaping cost in Austin?",
     "Every backyard is priced after a free on-site consultation. The size of the yard, the access to it, the slope, and what is on the plan drive the price. Our landscaping cost guide explains each one."),
    ("Do you build backyards outside the city of Austin?",
     "Yes. We build across the Austin area, including Westlake Hills, Lakeway, Barton Creek, Bee Cave, Cedar Park, Round Rock, Pflugerville, Georgetown, and Leander."),
]

S = ""
S += sec("The Whole Yard", "What Does a Backyard Landscaping Company Do?", f"""    <p>It designs the whole backyard as one plan, and it builds every part of that plan. Red Agave is a backyard design and landscaping company: the owner draws the yard, and our own crew builds it.</p>
    <p>That matters because the parts of a backyard depend on each other. The patio sets the level for the steps. The pergola posts land where the paving allows. The lighting runs under the steel before the gravel goes down.</p>
    <table class="cost-table">
      <thead><tr><th>Part of the Backyard</th><th>What We Build</th></tr></thead><tbody>
      <tr><td>The floor</td><td><a href="patios-austin-tx">Patios</a> in concrete, tile, brick, and stone, <a href="paver-patios-austin-tx">paver patios</a>, and <a href="custom-decks-austin-tx">decks</a></td></tr>
      <tr><td>Shade</td><td><a href="pergolas-austin-tx">Pergolas</a> and <a href="patio-covers-pavilions-austin-tx">patio covers and pavilions</a></td></tr>
      <tr><td>Fire</td><td><a href="fire-pits-austin-tx">Custom fire pits</a> in welded steel and in boulders</td></tr>
      <tr><td>Water</td><td><a href="water-features-austin-tx">Water features</a> and <a href="pools-austin-tx">pools</a></td></tr>
      <tr><td>Cooking</td><td><a href="outdoor-kitchens-austin-tx">Outdoor kitchens</a></td></tr>
      <tr><td>Levels and edges</td><td><a href="retaining-walls-austin-tx">Retaining walls</a>, <a href="steel-edging-austin-tx">steel edging</a>, and <a href="custom-planters-austin-tx">steel planters</a></td></tr>
      <tr><td>Planting and lawn</td><td><a href="xeriscape-austin-tx">Xeriscape planting</a>, sod, and <a href="turf-installation-austin-tx">artificial turf</a></td></tr>
      <tr><td>Light</td><td><a href="landscape-lighting-austin-tx">Landscape lighting</a> on 24V</td></tr>
      <tr><td>Privacy</td><td><a href="fences-gates-austin-tx">Fences and gates</a></td></tr>
      <tr><td>Under all of it</td><td><a href="drainage-austin-tx">Drainage</a> and grading</td></tr>
      </tbody></table>
    {fig([(W + "24-water-feature-fire-pits-overview-1200.webp", 1200, 900, "Concrete patio pads beside a round water feature with a curved steel fire pit, a second fire pit between boulders, and lit steel edging at dusk in Southeast Austin")],
         "A Southeast Austin backyard we designed and built: concrete pads, a round water feature, and two steel fire pits.")}
    <p>Each part has its own page, and our <a href="outdoor-living-austin-tx">outdoor living</a> page shows how they come together as rooms.</p>""")

S += sec("Design", "How Do We Design a Backyard?", f"""    <p>On site first, then on paper. A backyard design starts with the yard as it is: its slope, its trees, its sun, and where the water goes.</p>
    {step(1, "Free Consultation", "We walk the yard with you, take measurements, and study sun, shade, drainage, soil, and existing trees.")}
    {step(2, "The CAD Plan", "The owner draws the backyard to scale, with every run dimensioned. The CAD plan is included.")}
    {step(3, "Design Development", "Materials, finishes, and plants are set on the plan. This takes 2 to 4 weeks, depending on the scope of the project.")}
    {step(4, "The Build", "Our own crew builds the plan in order: drainage first, then the hardscape that sets the levels, then planting and lighting.")}
    {fig([(D + "backyard-plan-stream-fire-court-kitchen-900.webp", 900, 675, "Backyard design plan by Red Agave Landscape with an outdoor kitchen under a roof, a round court with a fire boulder at its center, a stream with boulders running down the side yard, stepping stones, and a stone planter with a weeping tree")],
         "A backyard plan we drew: an outdoor kitchen under a roof, a round fire court, and a stream down the side yard.")}
    <p>See four more plans in our post on <a href="../blog/backyard-design-austin-tx">backyard design in Austin</a>, the reasoning behind one layout in <a href="../blog/backyard-layout-ideas-austin-tx">backyard layout ideas</a>, and the drawings themselves on our <a href="../designs">design plans</a> page. Our <a href="landscape-design-austin-tx">landscape design</a> page explains the plan set, and our <a href="../process">process</a> page covers each step.</p>""", alt=True)

S += sec("Before and After", "What Does a Backyard Makeover Look Like?", f"""    <p>It looks like the same yard with a reason to be in it. These are three backyard makeovers we designed and built, each from a different starting point.</p>
    <h3 {H3}>A bare slope in Southwest Austin</h3>
    <p>This backyard at the Overlook at Lewis Mountain was bare ground under a live oak, and it dropped away from the house. None of it was level enough to use. We cut the slope into five level planes: three steel terraces that step down through gravel and boulders, and two deck levels off the house. Quarter-inch steel edges every transition, and a gravel court with two fire features sits between the decks and the terraces. See <a href="../projects/blazyk">the project</a>.</p>
    {fig([(P + "blazyk/before-800.webp", 800, 1067, "Bare sloped backyard under a live oak before the makeover at the Overlook at Lewis Mountain, Southwest Austin"),
          (P + "blazyk/hero-800.webp", 800, 1067, "Steel terraces of gravel, boulders, and grasses below two fire features after a backyard makeover at the Overlook at Lewis Mountain, Southwest Austin")],
         "Lewis Mountain, before and after: bare ground, then three steel terraces below a fire court.")}
    <h3 {H3}>A flat lawn in Southeast Austin</h3>
    <p>This backyard was a flat lawn behind the house. We gave it a center: a round water feature built like a small pool, with a concrete shell, a plaster interior, and a sand pool filter. Water runs from a drilled boulder down a steel channel. A curved steel fire pit follows the pool wall, and a second fire pit hangs between two boulders. The patio is concrete pads with dark gravel joints. See <a href="../projects/southeast-austin-water-feature">the project</a>.</p>
    {fig([(W + "01-pool-excavation-800.webp", 800, 1067, "Round excavation with steel edging and boulders at the start of a backyard makeover in Southeast Austin"),
          (W + "25-water-feature-fire-pit-house-800.webp", 800, 1067, "Finished round water feature with a curved steel fire pit burning in front at dusk after a backyard makeover in Southeast Austin")],
         "Southeast Austin: the round excavation at the start, and the finished water feature and fire pit.")}
    <h3 {H3}>A failing pergola in Circle C</h3>
    <p>This yard had a wood pergola that was sun-bleached and failing, over an old flagstone patio. We kept the structure, reframed it, and capped it with custom-cut steel triangles. Composite decking now runs under it in one plane, laid over the old flagstone. The rest of the yard was built around it: a slatted cabana, a boulder fire pit, and steel planters lit from under their rims. See <a href="../projects/hopeland">the project</a>.</p>
    <p>Our post on <a href="../blog/backyard-makeover-austin-tx">backyard makeovers in Austin</a> shows all three yards, and more results are on our <a href="../before-after">before and after</a> page.</p>""")

S += sec("What Stays", "Do You Have to Tear Everything Out for a Backyard Remodel?", f"""    <p>No. In all three of those yards, something stayed: a live oak, a pergola frame, a lawn. Keeping it is often the better design.</p>
    <ul>
      <li><strong>Trees:</strong> inside Austin city limits, the City Arborist program protects trees with a diameter of 19 inches or more, so the layout works around them. Under a protected oak we build a deck near the tree and keep a patio to the outer part of the root zone. See our guide to a <a href="../blog/deck-or-patio-under-oaks-austin-tx">deck or patio under oaks</a>.</li>
      <li><strong>Structures:</strong> a sound frame can be kept. In Circle C we reframed an old pergola and gave it a steel top.</li>
      <li><strong>Old paving:</strong> in the same yard, the new deck was laid over the old flagstone.</li>
      <li><strong>Lawn:</strong> in Southeast Austin, the lawn beyond the new patio stayed.</li>
    </ul>
    <p>Our <a href="../blog/backyard-renovation-guide-austin-tx">backyard renovation guide</a> covers the order of a remodel, and our <a href="design-build-austin-tx">design and build</a> page explains why one company does both halves.</p>""", alt=True)

S += sec("Layout", "Which Backyard Layout Fits Your Yard?", f"""    <p>The one that answers what the yard gives you. The shape of the lot, the slope, and the trees decide more than taste does.</p>
    <table class="cost-table">
      <thead><tr><th>The Yard</th><th>What Works</th><th>See</th></tr></thead><tbody>
      <tr><td>A slope</td><td>Levels. Steel terraces and decks turn a slope into flat ground you can use</td><td><a href="../projects/blazyk">Lewis Mountain</a></td></tr>
      <tr><td>A flat lawn</td><td>A center. Water, fire, or a court gives the yard a place to walk to</td><td><a href="../projects/southeast-austin-water-feature">Southeast Austin</a></td></tr>
      <tr><td>A narrow side yard</td><td>A path, a square pad, and moving water</td><td><a href="../blog/backyard-design-austin-tx">Backyard design plans</a></td></tr>
      <tr><td>A yard with a pool</td><td>Paving with turf joints around the pool, and steel-edged steps below it</td><td><a href="../projects/flycatcher">Cedar Creek</a></td></tr>
      <tr><td>A yard under live oaks</td><td>A deck near the trunk, a patio farther out</td><td><a href="../blog/deck-or-patio-under-oaks-austin-tx">Deck or patio under oaks</a></td></tr>
      <tr><td>A tight lot</td><td>A pool with a deck, broad steps, and a small courtyard to one side</td><td><a href="../blog/backyard-design-austin-tx">Backyard design plans</a></td></tr>
      </tbody></table>
    {fig([(P + "hopeland/IMG_9622-800.webp", 800, 1067, "Concrete pavers cut on the diagonal with river rock joints beside a long steel planter lit under its rim in Circle C, Austin"),
          (P + "flycatcher/IMG_8720-800.webp", 800, 1067, "Large poured concrete pavers with artificial turf joints beside a pool, with steel-edged steps below, in Cedar Creek, TX"),
          (P + "madison/IMG_9007-800.webp", 800, 1067, "Black diamond boulder fire pit burning over dark fire glass above a square of turf framed in concrete, in Crestview, Austin")],
         "Diagonal pavers and a lit steel planter in Circle C, turf joints beside a pool in Cedar Creek, and a boulder fire pit in Crestview.")}
    <p>For more layouts, see our <a href="../blog/modern-backyard-ideas-austin-tx">modern backyard ideas</a>, our <a href="../blog/small-backyard-landscaping-austin-tx">small backyard landscaping</a> ideas, and a full design drawn around a <a href="../blog/black-pool-backyard-design-austin-tx">black tile pool</a>.</p>""")

S += sec("Austin", "What Does Austin Do to a Backyard Design?", f"""    <p>It sets the rules before the first line is drawn. Five local conditions shape every backyard we design.</p>
    <table class="cost-table">
      <thead><tr><th>Condition</th><th>What It Means for the Design</th></tr></thead><tbody>
      <tr><td>Clay soil</td><td>Austin clay swells when wet and shrinks when dry. Patios sit on 6 to 8 inches of compacted crushed limestone, and our concrete is a 4,000 PSI mix with fiber mesh and rebar</td></tr>
      <tr><td>Impervious cover</td><td>The City limits how much of a lot can be covered: 40 percent in SF-1, and 45 percent in SF-2 and SF-3. An uncovered wood deck with gaps between the boards counts at half. See our <a href="../blog/impervious-cover-austin-tx">impervious cover guide</a></td></tr>
      <tr><td>Protected trees</td><td>Trees 19 inches or more in diameter are protected, so the layout works around them</td></tr>
      <tr><td>Permits</td><td>Most landscaping needs no building permit. Pools, retaining walls over 4 feet, large or attached decks, and fences over 7 feet do. See our <a href="../blog/landscaping-permit-austin-tx">landscaping permit guide</a></td></tr>
      <tr><td>Watering rules</td><td>An automatic sprinkler system is limited to one day a week, so planting is chosen to live on that. See our <a href="../blog/native-plants-austin-landscaping">native plants guide</a></td></tr>
      </tbody></table>
    <p>Where there is an owners association, the plan also goes to its review board. We have written approval guides for <a href="../blog/circle-c-hoa-landscape-approval-austin-tx">Circle C</a>, <a href="../blog/steiner-ranch-hoa-landscape-approval-austin-tx">Steiner Ranch</a>, and <a href="../blog/mueller-hoa-landscape-approval-austin-tx">Mueller</a>.</p>""", alt=True)

S += sec("Fire, Water, Light", "What Do Fire, Water, and Light Add to a Backyard?", f"""    <p>A reason to go outside after dark. A patio is used in daylight. Fire, moving water, and lighting carry the yard into the evening.</p>
    <ul>
      <li><strong>Fire:</strong> we build fire pits in welded quarter-inch steel and carve them into boulders. At Lewis Mountain a steel fire pan is anchored to a boulder in a gravel court. In Crestview a fire pit is carved into a black boulder.</li>
      <li><strong>Water:</strong> a round water feature in Southeast Austin, and in South Austin a stream that runs under a steel fire pit suspended between two boulders.</li>
      <li><strong>Light:</strong> 24V lighting set under the rims of steel planters and along steel edges, so the outline of the yard shows at night. At Lewis Mountain, lanterns hang in the live oak.</li>
    </ul>
    {fig([(P + "blazyk/court-fire-pit-benches-1200.webp", 1200, 675, "Gravel fire court in a backyard at the Overlook at Lewis Mountain in Southwest Austin with a steel fire pan on boulders, slatted wood benches on two sides, and lawn beyond"),
          (P + "flycatcher/IMG_8855-800.webp", 800, 600, "Artificial grass running up to the stone coping of a pool, beside a floating steel fire pit filled with aqua fire glass, in Cedar Creek, TX")],
         "A gravel fire court at Lewis Mountain, and a floating steel fire pit beside a pool in Cedar Creek.", wide=True)}
    <p>See our <a href="../blog/backyard-fire-pit-area-ideas-austin-tx">backyard fire pit area ideas</a> and our guide to <a href="../blog/plants-around-a-fire-pit-austin-tx">plants around a fire pit</a>.</p>""")

S += sec("Our Work", "Where Have We Built Backyards?", f"""    <ul>
      <li><strong>Southwest Austin:</strong> a bare slope at the Overlook at Lewis Mountain, rebuilt as three steel terraces, two deck levels, and a gravel fire court. See <a href="../projects/blazyk">the project</a>.</li>
      <li><strong>Southeast Austin:</strong> a round water feature, two steel fire pits, and concrete pads with gravel joints. See <a href="../projects/southeast-austin-water-feature">the project</a>.</li>
      <li><strong><a href="../locations/circle-c-tx">Circle C</a>:</strong> a rebuilt pergola with a steel top, a composite deck, a slatted cabana, and steel planters lit under their rims. See <a href="../projects/hopeland">the project</a>.</li>
      <li><strong>Cedar Creek:</strong> large concrete pavers with turf joints on two sides of a pool, and a floating steel fire pit. See <a href="../projects/flycatcher">the project</a>.</li>
      <li><strong>Crestview:</strong> turf terraces, tapered steel planters, and a fire pit carved into a boulder. See <a href="../projects/madison">the project</a>.</li>
    </ul>
    {AREAS}
    {STANDING}
    <p>For what drives the price, see our <a href="../blog/landscaping-cost-austin-tx">landscaping cost guide</a>. More of our built work is on the <a href="../featured">Signature Projects</a> page.</p>""", alt=True)

ANSWER = ("<strong>Red Agave Landscape</strong> is a backyard landscaping company in Austin, TX. We design and build the whole backyard: "
          "patios, decks, pergolas, fire pits, water features, outdoor kitchens, planting, turf, and lighting. "
          "The owner draws every plan, and our own crew builds it, from a backyard makeover that keeps the trees to a full remodel of a bare slope. "
          "We have built in Austin since 2009, with more than 750 projects. "
          "Each project starts with a free consultation, and the CAD plan is included. Text 512-695-7566.")
check(S, ANSWER, *[q + " " + a for q, a in FAQS])

build(ROOT, dict(
    slug=SLUG, crumb="Backyard Landscaping", h1="Backyard Landscaping &amp; Design",
    title="Backyard Landscaping & Design Austin TX | Red Agave",
    desc="Backyard landscaping company in Austin, TX. Red Agave designs and builds backyards: patios, decks, fire, water, planting, and lighting, by our own crew.",
    og_img="https://www.redagaveatx.com/images/projects/se-austin-fire-water/24-water-feature-fire-pits-overview-1200.webp",
    bg_l="../images/projects/se-austin-fire-water/24-water-feature-fire-pits-overview-wide-1600.webp",
    bg_s="../images/projects/se-austin-fire-water/24-water-feature-fire-pits-overview-tall-800.webp",
    answer_h2="Who Designs and Builds Backyards in Austin, TX?",
    answer=ANSWER,
    sections=S, faqs=FAQS, cta="Plan Your Backyard",
    service_name="Backyard Landscaping and Design", service_type="Backyard landscape design and construction",
    service_desc="Backyard landscaping and design in Austin, TX: patios, decks, pergolas, fire pits, water features, outdoor kitchens, planting, turf, and lighting, drawn by the owner on one CAD plan and built by Red Agave's own crew. Backyard makeovers and full remodels, with a free consultation and the CAD plan included."))

card = ('  <a href="services/' + SLUG + '" class="svc-card rev"><img src="images/projects/se-austin-fire-water/24-water-feature-fire-pits-overview-800.webp" '
        'sizes="(max-width:768px) 80vw, 33vw" alt="Southeast Austin backyard with concrete pads, a round water feature, and two steel fire pits at dusk" loading="lazy"><div class="svc-ov"></div>'
        '<div class="svc-info"><div class="svc-n">{N}</div><div class="svc-name">Backyard Landscaping</div><div class="svc-desc">Whole-backyard design &amp; build</div></div></a>\n')
LLMS = ("- Backyard landscaping and design (whole-backyard design and build: patios, decks, pergolas, fire pits, water features, outdoor kitchens, planting, turf, lighting; "
        "backyard makeovers and remodels; owner-drawn CAD plan, built by our own crew): redagaveatx.com/services/" + SLUG)
if "--register" in sys.argv:
    register(ROOT, SLUG, card, LLMS, "2026-12-30")
