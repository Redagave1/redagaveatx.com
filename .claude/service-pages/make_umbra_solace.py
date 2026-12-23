"""Builds services/umbra-solace-pergolas-austin-tx.html (2026-12-17): the Red Agave + Umbra Solace page, pergolas and pools.
Run from the site root:  python3 .claude/service-pages/make_umbra_solace.py . [--register]
Every yard picture in images/umbra-solace/ is a rendering (Jensen, 2026-12-17: no tag on each picture, one plain line on the page instead): Umbra Solace's own pergola with a yard and pool designed around it.
They are never to be captioned as built Red Agave work. Maker facts are from umbrasolace.com, read December 17, 2026."""
import sys, os, re, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svc_lib import build, sec, fig, register
from PIL import Image

ROOT = sys.argv[1]
SLUG = "umbra-solace-pergolas-austin-tx"
U = "images/umbra-solace/"
OUT = 'target="_blank" rel="noopener"'
UP = f'<a href="https://umbrasolace.com/products" {OUT}>Umbra Solace</a>'


def concept(name, alt, cap, cls=""):
    w, h = Image.open(os.path.join(ROOT, U + name + "-1600.webp")).size
    img = (f'<img src="../{U}{name}-1600.webp" srcset="../{U}{name}-800.webp 800w, ../{U}{name}-1600.webp 1600w" '
           f'sizes="{"(max-width:640px) 100vw, 540px" if cls else "(max-width:1100px) 100vw, 1080px"}" width="{w}" height="{h}" '
           f'alt="{html.escape("Design concept: " + alt, quote=True)}" loading="lazy" decoding="async">')
    return f'<figure class="us-f {cls}"><div class="us-i">{img}</div><figcaption>{cap}</figcaption></figure>'


def feature(n, title, pergola, figure, body):
    return (f'<div class="us-c"><div class="us-top"><span class="us-n">{n}</span><h3 class="us-t">{title}</h3><span class="us-w">{pergola}</span></div>\n{figure}\n<p>{body}</p></div>')


def grid(*figs):
    return '<div class="us-g">' + "".join(figs) + "</div>"


CSS = ("<style>#ph-bg{background-position:center 54%}.page-header~section h2[style]{line-height:1.2}.us-f{margin:0}.us-i{position:relative;overflow:hidden;background:var(--dark)}.us-i img{display:block;width:100%;height:auto}"
       ".us-f figcaption{font-size:12px;line-height:1.7;color:var(--cream60);margin-top:12px;letter-spacing:.3px}"
       ".us-c{margin:52px 0 0;padding-top:40px;border-top:1px solid rgba(201,168,76,0.14)}"
       ".us-top{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 18px;margin-bottom:18px}"
       ".us-n{font-family:'Bebas Neue',Impact,sans-serif;font-size:15px;letter-spacing:3px;color:var(--gold)}"
       ".us-t{font-family:'Bebas Neue',Impact,sans-serif;font-size:32px;font-weight:400;letter-spacing:1.5px;line-height:1.1;color:var(--cream);margin:0}"
       ".us-w{font-size:10px;font-weight:600;letter-spacing:2.5px;text-transform:uppercase;color:var(--cream60)}"
       ".us-c>p{margin-top:20px}.us-g{display:grid;grid-template-columns:1fr 1fr;gap:28px 16px;margin:32px 0}"
       ".us-g .us-i img{aspect-ratio:4/3;object-fit:cover}.us-tall .us-i{max-width:680px}"
       ".content-body:has(.us-f){max-width:1080px}.content-body:has(.us-f)>p,.content-body:has(.us-f)>ul,.us-c>p{max-width:820px}"
       ".us-tel{white-space:nowrap}"
       "@media(max-width:640px){.us-g{grid-template-columns:1fr}.us-t{font-size:27px}}</style>")

NOTE = "<p>These yards are design concepts, drawn by Red Agave around Umbra Solace pergolas.</p>"


ARTICLE = "../blog/fire-pits-we-built-austin-tx"

S = ""
S += sec("Concepts", "What Does a Resort-Style Backyard Look Like?", f"""    <p>It looks like the place you would have booked for the weekend. Shade, water, fire, and somewhere good to sit, all a few steps from your kitchen.</p>
    {NOTE}
    {feature("01", "The Long Pool", "Cantilever &middot; wood-look ceiling",
        concept("cantilever-wood-ceiling-pool-fire-trough", "Umbra Solace cantilever pergola with a wood-look ceiling on slim black posts over a charcoal tile outdoor kitchen, beside a long rectangular pool, with a black steel fire trough, agave, and live oaks in the Texas Hill Country", "Lunch in the shade, with the pool right there."),
        "The kids swim, you cook, and everyone is in the same place. A steel fire trough runs beside the dark water, so the yard is as good at nine at night as it is at noon.")}
    {feature("02", "The Floating Agaves", "Cantilever &middot; wood-look ceiling",
        concept("cantilever-floating-agave-planters", "Wide Umbra Solace cantilever pergola with a limestone television wall under a live oak, with two upside-down black steel pyramid planters holding agaves, one in a steel-edged bed of dark gravel in front and one behind the seating, with a pool at right", "Game on, fire lit, pool open."),
        "Two black steel pyramids stand on their points, one at the way in and one past the sofas, each with an agave on top and light under the rim. They are the first thing guests ask about. They need almost no water.")}
    {feature("03", "The Round Lounge", "Cantilever &middot; lattice roof &middot; plank wall",
        concept("black-cantilever-sunken-round-fire-lounge", "Black Umbra Solace cantilever pergola at dusk beside a sunken round concrete seating area with a curved cushioned bench and a round black steel fire pit, with a pool behind", "Two steps down, and the evening slows down with you."),
        "A circle puts everyone in the same conversation. The bench curves around the fire, the light hides under the seat, and the pool sits right behind it.")}
    {feature("04", "The Triangle Court", "Multi-post &middot; wood-look ceiling",
        concept("multi-post-pergola-triangle-pavers-fire-water-wall", "Wide Umbra Solace multi-post pergola with a lit wood-look ceiling behind a court of triangle pavers set in black gravel, with a long limestone wall on the right that pours a sheet of water under a steel fire trough, and a pool on the left", "Fire on top, water below.", "us-tall"),
        "The walk to dinner is part of the evening. Stone triangles lead to the table, with the pool on one side and a limestone wall on the other. Water falls from the wall, and fire burns along the top of it.")}
    {feature("05", "Slabs in Turf", "Cantilever &middot; slat wall",
        concept("cantilever-slat-wall-slabs-in-turf-wide-planters", "Umbra Solace cantilever pergola with a wood-look slat wall, beside a pool and large concrete slabs set in artificial turf with black steel steps, with a boulder fire pit and one wide flared steel planter with a small tree on each side of the pergola", "One planter on each side, lit from under the rim."),
        "Green all year, with no mowing and no mud by the pool. A wide steel planter stands on each side of the pergola with a small tree in it, and a boulder fire pit burns near the pool.")}
    {feature("06", "The Lit Wall", "Cantilever &middot; wood-look lattice",
        concept("wood-lattice-cantilever-lit-wall-long-fire-pit", "Umbra Solace cantilever with black beams and wood-look lattice at dusk over a sofa and charcoal tile kitchen, beside a long floating steel fire pit on marbled concrete, with a pool and a long low wall lit from within its joint", "The yard you see from the kitchen window after dark."),
        "This one is built for the night. A line of light runs through the wall behind the pool, and a long fire pit floats over its own glow. You will want to be outside for it.")}""")

S += sec("Sunken Seating", "Why Sink the Seating?", f"""    <p>Because it is the best seat at any resort. You step down, the wind drops, the fire is at eye level, and nobody is in a hurry to leave.</p>
    {feature("07", "The Sunken Lounge", "Cantilever &middot; slat wall",
        concept("cantilever-slat-wall-sunken-lounge-pool", "Umbra Solace cantilever pergola with a wood-look slat wall beside a large sunken concrete lounge with cushioned benches around a long black steel fire pit, with limestone slabs set in turf on the upper deck, a pool behind, and live oaks", "Shade on one side, fire in the middle, water behind your shoulder."),
        "Room for the whole party around one long fire. Turf on the upper deck gives bare feet somewhere soft between the lounge and the pool.")}
    {feature("08", "The Island", "Two cantilevers &middot; wood-look ceilings",
        concept("two-cantilever-pergolas-sunken-lounge-in-pool", "Two Umbra Solace cantilever pergolas with wood-look ceilings, one over sofas and one over a charcoal tile outdoor kitchen, behind a very large dark pool with a sunken square lounge set into the water around a black steel fire pit", "Dry seats, a warm fire, and water on three sides."),
        "The lounge sits in the pool, with open water around three sides of it and room left to swim. One pergola covers the sofas. The other covers a kitchen in charcoal tile.")}
    <p class="us-more">Four more ways to spend an evening at home:</p>
    {grid(
        concept("black-lattice-cantilever-sunken-fire-lounge", "Black Umbra Solace cantilever pergola with a lattice roof and plank wall beside a sunken concrete seating area with a floating steel fire pit, strip lighting, and a lap pool behind", "<strong>The Square Lounge.</strong> Laps in the morning, fire at night.", "us-s"),
        concept("multi-post-pergola-stepping-stone-pool-dusk", "Wide Umbra Solace multi-post pergola with a lit wood-look ceiling at dusk, behind a rectangular pool crossed by square stone steps, with two black steel fire pits set in turf", "<strong>The Crossing.</strong> Walk across the water to dinner.", "us-s"),
        concept("attached-louver-pergola-kitchen-sun-shelf-pool", "Black louvered Umbra Solace pergola attached to a modern house over a charcoal tile outdoor kitchen and bar, beside a dark pool with two loungers on a shallow sun shelf and a long steel planter of white muhly grass in Austin", "<strong>The Kitchen on the Water.</strong> A bar, a sun shelf, and a planter full of white muhly.", "us-s"),
        concept("rain-curtain-pergola-hill-country-pool", "Umbra Solace box frame pergola with water falling from the roof edge into a dark pool, with sofas around a fire table, black steel wall panels laser-cut in a triangle pattern, and tapered steel planters of agave, grasses, and silver ponyfoot", "<strong>The Rain Curtain.</strong> Falling water, and a steel wall cut by laser.", "us-s"))}
    <p>The fire in these drawings comes from real work. See <a href="{ARTICLE}">19 fire pits we have built around Austin</a>.</p>""")

S += sec("On the Water", "What Can You Do With the Water Itself?", f"""    <p>More than swim in it. Water can fall, mirror the sky, hold a bed, or carry a path.</p>
    {feature("09", "The Water Curtain", "Double cantilever &middot; RainScreen",
        concept("double-cantilever-rain-curtain-black-pool-dusk", "Black Umbra Solace double cantilever pergola at dusk with a curtain of water falling from the roof edge into a black tile pool, over a grey deck with a sofa, beside a floating steel fire pit, marble-finish pavers set in turf, and a row of junipers lit from below along a cedar fence", "Rain on one side of the sofa, fire on the other."),
        "The posts stand at the fence and the roof reaches the pool. Water drops from the open edge into black tile, so the sitting room is behind a curtain of rain. See the full plan and its price in <a href=\"../blog/black-pool-backyard-design-austin-tx\">our black pool backyard design</a>.")}
    {feature("10", "The Daybeds", "Cantilever &middot; wood-look ceiling",
        concept("cantilever-daybeds-lit-shelf-pool", "Umbra Solace cantilever pergola with a wood-look ceiling over a sofa and a steel fire pit, behind a pale blue pool with four cushioned daybeds on lit concrete platforms set in a shallow shelf of water, with agave, white grasses, and live oaks", "A bed in three inches of water."),
        "Four daybeds sit on concrete platforms in a shallow shelf, each with a line of warm light under it. Your feet are wet, and the rest of you is dry and asleep.")}
    {feature("11", "The Black Edge", "Cantilever &middot; wood-look ceiling",
        concept("cantilever-black-infinity-pool-full-edge", "Umbra Solace cantilever pergola with a wood-look ceiling over dark sofas and a long steel fire pit, beside a black tile infinity pool whose water spills over one whole side into a catch basin, above a Texas Hill Country view at sunset with agave and grasses", "The water runs out to the sunset."),
        "Black tile, and one whole side with no rim. The water slides over it into a basin below, so from the sofa the pool has no far edge. It only has the view.")}
    <p class="us-more">Two more:</p>
    {grid(
        concept("cantilever-swing-frame-end-of-pool", "Umbra Solace cantilever pergola with a wood-look ceiling over loungers beside a long dark pool, with a sunken fire lounge and a cushioned swing hung in a tall limestone frame with lanterns at the far end of the pool, under live oaks at dusk", "<strong>The Swing.</strong> One seat at the end of the pool, and everyone wants it.", "us-s"),
        concept("cantilever-concrete-pads-mirror-pool", "Umbra Solace cantilever pergola with a wood-look ceiling over a dining table beside a pool, reached by rounded cast concrete pads and three stone spheres set in a shallow mirror pool, with agave, grasses, and live oaks", "<strong>The Mirror.</strong> Cast concrete pads across an inch of still water.", "us-s"))}""")

S += sec("In Stone", "What Happens When the Yard Is Built From Limestone?", f"""    <p>It stops looking new and starts looking like it was always there. Rough Texas limestone, laid by hand, with a black roof over it.</p>
    {feature("12", "The Cut", "Cantilever &middot; black lattice roof",
        concept("cantilever-lattice-roof-pool-between-limestone-walls", "Black Umbra Solace cantilever pergola with an open lattice roof standing on top of a rough limestone wall over a sofa and a steel fire bowl, looking down into a long narrow jade green pool sunk between two tall hand-laid limestone walls, with stone stairs, agave, and live oaks at dusk", "A pool at the bottom of a canyon you built."),
        "The pool sits down between two stone walls, like a river that cut its own way through the rock. You sit up top by the fire and look down into green water.")}
    {feature("13", "The Arches", "Cantilever &middot; black lattice roof",
        concept("cantilever-lattice-roof-three-limestone-arches-spa", "Black Umbra Solace cantilever pergola with an open lattice roof over loungers and a sofa beside a turquoise pool, whose back wall is three round arches of rough hand-laid limestone standing in the water with a lit stone spa in the shade behind them, under live oaks", "Swim under an arch and the spa is waiting."),
        "Three stone arches stand in the water at the end of the pool. The spa is behind them, in the shade, where nobody can see you from the house.")}
    {feature("14", "The Temple Steps", "Cantilever &middot; black lattice roof",
        concept("cantilever-lattice-roof-limestone-steps-into-pool", "Black Umbra Solace cantilever pergola with an open lattice roof over a dining table at the top of a broad flight of lit limestone steps that run down into a deep teal pool, with rough limestone walls, agave, and Hill Country hills at sunset", "Every step is a seat, and the bottom two are wet."),
        "Wide stone steps run the length of the pool and keep going under the water. Sit as high or as deep as you like. Dinner is at the top.")}
    {feature("15", "The Spouts", "Cantilever &middot; black lattice roof",
        concept("cantilever-lattice-roof-limestone-wall-three-spouts", "Black Umbra Solace cantilever pergola with an open lattice roof over a sectional sofa and a long steel fire trough beside a pool finished in dark green tile, with three square stone spouts pouring water from a tall rough limestone wall lit from below", "You hear this yard before you see it."),
        "Three plain stone spouts pour out of a tall wall into dark green tile. It is the sound of the place, all day and all night.")}
    <p class="us-more">Four more in stone:</p>
    {grid(
        concept("limestone-corbel-arch-doorway-pool-pergola", "Tall rough limestone garden wall with a pointed corbel arch doorway and an open black steel gate, framing a concrete path to a lit pool and a black Umbra Solace pergola with a lattice roof, with agave and yucca lit from below at dusk", "<strong>The Doorway.</strong> One way in, and it is worth the walk.", "us-s"),
        concept("cantilever-lattice-roof-limestone-fireplace-wall", "Black Umbra Solace cantilever pergola with an open lattice roof over a sofa facing a large arched fireplace built into a rough limestone wall with cushioned stone benches on both sides, beside the corner of a lit pool at night", "<strong>The Fire Wall.</strong> A fire you can sit beside on both sides.", "us-s"),
        concept("cantilever-lattice-roof-limestone-ring-terraces-fire", "Black Umbra Solace cantilever pergola with an open lattice roof beside a dark pool at the foot of curved rough limestone terraces planted with agave and white grasses and lit from below, with a steel fire bowl on the top terrace, under live oaks at dusk", "<strong>The Rings.</strong> A slope turned into terraces, with fire on top.", "us-s"),
        concept("cantilever-lattice-roof-limestone-stair-to-pool", "Lit limestone stair between two rough hand-laid limestone walls leading up to a dark pool and a black Umbra Solace cantilever pergola with an open lattice roof, with ferns, agave, and live oaks at blue hour", "<strong>The Stair.</strong> Stone on both sides, then the water.", "us-s"))}""")

S += sec("Two Names, One Build", "Who Does What?", f"""    <p>Umbra Solace makes the pergola. Red Agave designs the yard it stands in, installs it, and builds what goes around it.</p>
    <table class="cost-table">
      <thead><tr><th>Umbra Solace</th><th>Red Agave Landscape</th></tr></thead><tbody>
      <tr><td>Makes the aluminum posts, beams, roof, and walls</td><td>Draws the pergola, the pool, and the yard on one CAD plan</td></tr>
      <tr><td>Powder coats every part before it ships</td><td>Pours the footings and sets the frame</td></tr>
      <tr><td>Backs the aluminum and the finish with its own warranty</td><td>Builds the pool, the deck, the kitchen, and the fire</td></tr>
      <tr><td>Publishes the spans each roof can carry</td><td>Plants it, lights it, and handles the permits</td></tr>
      </tbody></table>
    <p>You deal with one company and one plan. If your yard calls for welded steel instead of aluminum, we build that too. See our <a href="pergolas-austin-tx">custom pergolas</a>.</p>""")

S += sec("Structure", "Which Umbra Solace Pergola Fits Your Yard?", f"""    <p>Start with where the posts can go. That decides the view, the furniture, and how close the roof gets to the water. The spans are the maker&rsquo;s own, from {UP}.</p>
    <table class="cost-table">
      <thead><tr><th>Structure</th><th>Published Reach</th><th>Where We Would Use It</th></tr></thead><tbody>
      <tr><td>Single cantilever</td><td>Up to 14 ft from one line of posts</td><td>At the edge of a pool, with nothing in front of the water</td></tr>
      <tr><td>Double cantilever</td><td>Up to 18 ft</td><td>Over a long kitchen island or a deep seating area</td></tr>
      <tr><td>Multi-post cantilever</td><td>Up to 24 ft wide, on three posts</td><td>A living room and a dining table under one roof</td></tr>
      <tr><td>Freestanding</td><td>Beams up to 24 ft between supports</td><td>An outdoor room away from the house</td></tr>
      <tr><td>Attached to the house</td><td>Beams up to 24 ft between supports</td><td>A patio or kitchen right off the back door</td></tr>
      </tbody></table>
    {grid(
        concept("cantilever-slat-wall-pool-fire-island", "Umbra Solace cantilever pergola with a vertical wood-look slat wall beside a dark pool with a steel fire pit standing on an island in the water in Austin", "<strong>Single cantilever.</strong> Every post is behind the sofa, and the fire stands in the pool.", "us-s"),
        concept("double-cantilever-tile-kitchen-pool", "Umbra Solace double cantilever pergola with a wood-look ceiling, fans, and a television wall over a tile kitchen island with bar stools, beside a pool in Austin", "<strong>Double cantilever.</strong> A tile kitchen island with the pool a few steps away.", "us-s"),
        concept("wood-lattice-cantilever-water-wall-pool", "Umbra Solace cantilever with black beams and wood-look lattice over a sofa and off-white tile kitchen, beside a pool with a steel water wall and a boulder fire pit in Austin", "<strong>Cantilever with a lattice roof.</strong> A steel water wall at one end, a boulder fire pit between.", "us-s"),
        concept("black-louver-pergola-pool-spillover-spa", "Black louvered Umbra Solace pergola over a sectional sofa and fire table beside a dark pool and a raised stone spa that spills over, in front of a limestone house in Austin", "<strong>Louvered roof on paired posts.</strong> A raised spa spills into the water behind the loungers.", "us-s"))}""")

S += sec("Roofs", "Which Roof Is Right for Austin Sun?", f"""    <p>It comes down to how much sky you want. All three roofs come from {UP}.</p>
    <table class="cost-table">
      <thead><tr><th>Roof</th><th>What It Does</th><th>Clear Span</th><th>Rain</th></tr></thead><tbody>
      <tr><td>Automated louvers</td><td>Motorized blades that open for light and close for shade</td><td>Up to 14 ft</td><td>Closed, it sheds rain into gutters built into the posts</td></tr>
      <tr><td>PIRfect Panel</td><td>A solid insulated roof with a wood-look ceiling that can carry lighting</td><td>Up to 16 ft</td><td>Solid cover</td></tr>
      <tr><td>Lattice</td><td>Slats for filtered shade, rated by the maker at 50% to 90%, depending on the sun and the spacing</td><td>Up to 16 ft</td><td>Open to the sky</td></tr>
      </tbody></table>
    {grid(
        concept("white-louver-roof-limestone-patio", "Umbra Solace pergola with a black frame and white louvered roof over a limestone patio with a sofa and round table, with a steel fire pit in a court behind it in Austin", "<strong>Louvers.</strong> White blades in a black frame keep the patio bright.", "us-s"),
        concept("wood-ceiling-pergola-dark-pool-raised-spa", "Umbra Solace pergola with a solid wood-look ceiling, fan, and television wall beside a dark pool with white in-water loungers, a raised spa, and a steel fire trough", "<strong>PIRfect Panel.</strong> A solid roof with a fan, lights, and a wall for the television.", "us-s"))}
    <p>Walls come three ways: solid panels, planks that cover 75% of the opening, or lattice that covers half. On the west side, a wall does what no roof can, because the late sun comes in from the side. Our <a href="../blog/steel-pergolas-austin-tx">steel pergola guide</a> has an Austin shade calculator that shows it.</p>""")

S += sec("Finishes", "What Colors and Finishes Are There?", f"""    <p>Six, and three of them look like wood. The maker fires the wood grain into the powder coat, so it is part of the finish and not a layer on top.</p>
    <ul>
      <li><strong>Frame:</strong> Graphite Black, Bronze, or Classic White</li>
      <li><strong>Louver blades:</strong> Graphite Black or Classic White</li>
      <li><strong>Lattice and plank walls:</strong> Beechwood, Spanish Cedar, or Graphite Black</li>
      <li><strong>Solid ceilings:</strong> Natural Oak or Spanish Cedar</li>
    </ul>
    <p>The structure is 6061-T6 aluminum with stainless steel fasteners and an AAMA 2604 powder coat. Umbra Solace backs the aluminum extrusions with a limited lifetime warranty and the finish for 20 years. Its warranty paperwork has the terms. There is nothing to stain or seal.</p>""")

S += sec("Pools", "What Kind of Pool Goes With It?", f"""    <p>One with straight lines and dark water. A flat roof looks best beside a flat edge, and a dark finish gives the water something to reflect. These are the pool features we would draw with an Umbra Solace pergola:</p>
    <ul>
      <li><strong>A spillway or infinity edge:</strong> the water leaves over a stone wall and drops into a basin below. It needs a slope or a raised wall to fall from.</li>
      <li><strong>A sun shelf:</strong> a shallow ledge for loungers, on the side of the pool that gets the light.</li>
      <li><strong>A raised spa:</strong> set above the pool so it spills into it.</li>
      <li><strong>Stone steps across the water:</strong> a path over the pool, lined up with the pergola.</li>
      <li><strong>Fire at the edge:</strong> a steel trough or fire pit where the flame shows twice, once in the water.</li>
      <li><strong>A plunge pool:</strong> small, raised, and built for cooling off in a tight yard.</li>
    </ul>
    {grid(
        concept("cantilever-slat-wall-raised-plunge-pool", "Umbra Solace cantilever pergola with a slat wall beside a raised concrete plunge pool that spills into black river stone, with a boulder fire pit and a long steel planter in Austin", "<strong>Small yard.</strong> A raised plunge pool, a boulder fire pit, and one long steel planter.", "us-s"),
        concept("single-cantilever-reflecting-pool-path", "Umbra Solace cantilever pergola at dusk at the end of a stone path beside a narrow reflecting pool, with boulders, agave, and a floating steel fire pit in Austin", "<strong>Narrow yard.</strong> A reflecting pool runs beside the path to the pergola.", "us-s"))}
    <p>The City of Austin requires a permit for a pool, and a barrier at least 48 inches tall with a gate that closes and latches itself. We draw the barrier into the design. Our <a href="pools-austin-tx">pools page</a> covers shells, decks, and build time, and our <a href="../blog/pool-design-austin-tx">pool design guide</a> has plans from our files.</p>""")

S += sec("Why Together", "Why Plan the Pergola and the Pool at the Same Time?", """    <p>Because they share the same ground. Planned together:</p>
    <ul>
      <li><strong>The footings miss the plumbing.</strong> Post footings and pool lines go on one drawing before anyone digs.</li>
      <li><strong>The shade lands where you sit.</strong> The roof is placed for the sun in the afternoon, when you use it.</li>
      <li><strong>The deck gets poured once.</strong> The post locations, the gas line, and the power are already in the ground.</li>
      <li><strong>The lines match.</strong> The edge of the roof, the edge of the pool, and the joints in the deck line up.</li>
    </ul>
    <p>Not ready for both? We draw the whole yard now and build it in phases. The pergola can go up this year with the space for the pool already planned.</p>""")

S += sec("Process", "How Does It Work, and How Long Does It Take?", """    <ul>
      <li><strong>The visit:</strong> we meet at your house, walk the yard, and measure. It is free.</li>
      <li><strong>The plan:</strong> one CAD plan with the pergola, the pool, the deck, and the planting.</li>
      <li><strong>The choices:</strong> the structure, roof, walls, and finish of the pergola, and the shape of the pool.</li>
      <li><strong>The permits:</strong> we handle the permits for the pool and the structure.</li>
      <li><strong>The build:</strong> an Umbra Solace pergola takes 1 to 2 weeks. Most pools take 8 to 14 weeks from excavation to fill day, and limestone can add 1 to 2 weeks.</li>
    </ul>
    <p>For prices, see our <a href="../blog/pergola-cost-austin-tx">pergola cost guide</a> and our <a href="../blog/pool-cost-austin-tx">pool cost guide</a>. To compare materials, read <a href="../blog/steel-vs-aluminum-pergola-austin-tx">steel vs aluminum pergolas</a>.</p>
    <p>Umbra Solace and PIRfect Panel are trademarks of Umbra Solace.</p>""")

FAQS = [
    ("What makes a backyard feel like a resort?",
     "Shade, water, fire, and comfortable places to sit, planned together so each one is a few steps from the next. Red Agave draws the pergola, pool, kitchen, sunken seating, lighting, and planting on one plan."),
    ("Can you build a sunken seating area by the pool?",
     "Yes, as part of the pool and patio design. The seating steps down from the deck, with built-in benches around a fire pit. The drainage, the gas line, and the lighting are drawn before anyone digs."),
    ("Who installs Umbra Solace pergolas in Austin?",
     "Red Agave Landscape installs Umbra Solace pergolas in Austin, TX. We design the yard, install the pergola, and build the pool, deck, kitchen, fire pit, lighting, and planting around it."),
    ("Can you put a fire pit next to the pergola and the pool?",
     "Yes. Red Agave builds custom fire pits in steel, boulder, and concrete, and runs the gas line before the deck is poured. We set its place on the plan first, by the clearances the burner and the roof call for."),
    ("Can a pergola hang over a pool?",
     "Yes. The roof can reach out toward the water, so you get shade at the edge of the pool and an open view. Umbra Solace publishes up to 14 feet of reach for a single cantilever and up to 18 feet for a double cantilever."),
    ("Are these pictures real projects?",
     "The pergola and pool pictures are design concepts. The pergolas are Umbra Solace's own, and the yards and pools are drawn around them."),
    ("Does an aluminum pergola rust?",
     "Aluminum does not rust the way steel does. Umbra Solace uses 6061-T6 aluminum with stainless steel fasteners and a powder-coated finish. It needs routine cleaning, with no staining or sealing."),
    ("Does a louvered roof keep out rain?",
     "Umbra Solace says that with the blades fully closed, the roof sheds rain into gutters built into the support posts. For a roof that is always solid, choose the insulated PIRfect Panel."),
    ("How long does an Umbra Solace pergola take to install?",
     "1 to 2 weeks. A pool takes longer: most take 8 to 14 weeks from excavation to fill day."),
    ("Can you build the pergola first and the pool later?",
     "Yes. We draw the whole yard at once and build it in phases, so the footings, gas, and power are in the right place when the pool goes in."),
    ("Should I choose aluminum or steel for my pergola?",
     "Choose aluminum for a louvered roof or a finish you never recoat. Choose welded steel for a one-of-a-kind shape. Red Agave builds both."),
]

ANSWER = ("<strong>Red Agave Landscape</strong> installs <strong>Umbra Solace</strong> pergolas in Austin, TX, and builds the resort around them. "
          "Swim before work. Eat lunch in the shade. Sit by the fire until the kids fall asleep. The pool, the kitchen, and the sunken lounge are steps from your back door, and nobody has to check out on Sunday. "
          'We design and build all of it on one plan. The consultation is free, and the CAD plan is included. <span class="us-tel">Text 512-695-7566.</span>')

build(ROOT, dict(
    slug=SLUG, crumb="Umbra Solace Pergolas + Pools", h1="Red Agave + Umbra Solace: Pergolas and Pools",
    title="Umbra Solace Pergolas + Pools Austin TX | Red Agave",
    desc="Turn your Austin backyard into a resort: Umbra Solace pergolas, a pool, sunken seating, and fire, designed and built on one plan. Free consultation.",
    og_img="https://www.redagaveatx.com/" + U + "umbra-solace-red-agave-share.webp",
    bg_l=f"../{U}multi-post-pergola-long-pool-fire-trough-blue-hour-2400.webp", bg_s=f"../{U}multi-post-pergola-long-pool-fire-trough-blue-hour-800.webp",
    answer_h2="The Resort Is in Your Backyard.", answer=ANSWER,
    sections=S, faqs=FAQS, cta="Plan the Pergola and the Pool Together",
    service_name="Umbra Solace Pergola Installation and Pools", service_type="Pergola installation and pool design and construction",
    service_desc="Installation of Umbra Solace aluminum pergolas in Austin, TX, including cantilever, freestanding, and attached structures with louvered, insulated panel, or lattice roofs, designed together with the pool, deck, outdoor kitchen, fire pit, lighting, and planting."))

p = f"{ROOT}/services/{SLUG}.html"
s = open(p, encoding="utf-8").read()
s = s.replace("</head>", CSS + "\n</head>", 1)
# companion article on Austin Backyard Guide (live 2026-12-21); keep this line when the page is rebuilt
ABG = ('<div class="abg-note" style="max-width:900px;margin:0 auto;padding:0 24px 48px;font-size:13px;line-height:1.7;color:rgba(240,234,214,0.75)">'
       'Also covered on Austin Backyard Guide: <a href="https://austinbackyardguide.com/umbra-solace-pergolas-pools/" rel="noopener" style="color:var(--gold);text-decoration:none">'
       'Umbra Solace Pergolas Beside a Pool in Austin, TX: What to Decide, and in What Order</a>.</div>\n\n')
assert s.count("<footer>") == 1
if "abg-note" not in s:
    s = s.replace("<footer>", ABG + "<footer>", 1)
open(p, "w", encoding="utf-8").write(s)

if "--register" in sys.argv:
    w, h = Image.open(os.path.join(ROOT, U + "multi-post-pergola-stepping-stone-pool-dusk-800.webp")).size
    register(ROOT, SLUG,
             f'  <a href="services/{SLUG}" class="svc-card rev"><img src="{U}cantilever-slat-wall-pool-fire-island-800.webp" sizes="(max-width:768px) 80vw, 33vw" alt="Design concept: Umbra Solace cantilever pergola with a wood-look slat wall beside a dark pool with a steel fire pit in the water" loading="lazy"><div class="svc-ov"></div><div class="svc-info"><div class="svc-n">{{N}}</div><div class="svc-name">Umbra Solace Pergolas + Pools</div><div class="svc-desc">Cantilever &amp; louvered aluminum pergolas, designed with the pool</div></div></a>\n',
             f"- Umbra Solace pergolas and pools (Red Agave installs Umbra Solace aluminum pergolas in Austin and designs and builds the pool and yard around them): redagaveatx.com/services/{SLUG}",
             "2026-12-17")
