"""Rebuilds services/pergolas-austin-tx.html in place (2026-12-15): the long pergola page.

    python3 -I .claude/service-pages/make_pergolas.py .

The shell (head, nav, footer, scripts) is the page itself. This script replaces the title, the
description, the Service / WebPage / FAQPage JSON-LD lines, the page CSS block and <main>.
The project photo block is kept in pergolas_projects.html beside this file.

Rules: no prices here (the cost guide carries them). Facts only from Jensen, from the makers'
own sites, from the City's code, or from our own geometry. Every outside fact is in SOURCES.
"""
import sys, os, re, json, html

ROOT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = f"{ROOT}/services/pergolas-austin-tx.html"
URL = "https://www.redagaveatx.com/services/pergolas-austin-tx"
DATE = "2026-12-21"
DATE_TXT = "December 21, 2026"

TITLE = "Pergola Builder Austin TX | Custom Steel & Cedar Pergolas"
DESC = ("Pergola builder in Austin, TX: custom welded steel, cedar, IPE, and louvered aluminum pergolas, "
        "built by our own crew. Free consultation and CAD plan.")

# outside links used more than once
EXEMPT = "https://www.austintexas.gov/development-services/work-exempt-building-permits"
CODE = "https://library.municode.com/tx/austin/codes/code_of_ordinances?nodeId=TIT25LADE_CH25-12TECO_ART11RECO"
BCM = "https://library.municode.com/tx/austin/codes/building_criteria_manual?nodeId=S4RECO_4.4.0RESURE_4.4.4STPL"
BF = "https://codes.iccsafe.org/content/IRC2024P1/appendix-bf-patio-covers"
UMBRA = "https://umbrasolace.com/products"
FOURK = "https://4kaluminum.com/"
RULES = "https://engineering.purdue.edu/~frosch/ftp/Talbott/11%20-%20References/files/ASCE%20Structures%20Congress%202004/PDFs/st04-3359.pdf"
MATL = "https://eng.libretexts.org/Bookshelves/Mechanical_Engineering/Strength_of_Materials/16%3A_Appendices/16.03%3A_Material_Properties"
SUN = "https://www.timeanddate.com/sun/usa/austin"
NWS = "https://www.weather.gov/media/ewx/climate/ATTtemprankings.pdf"
EPA = "https://www.epa.gov/sunsafety/sun-safety-tips"
T811 = "https://texas811.org/homeowner/"
MSC = "https://montopolissupply.com/"
AG = "https://www.texasattorneygeneral.gov/consumer-protection/home-real-estate-and-travel/how-avoid-home-improvement-scams"
WF = "https://www.wildflower.org/plants/result.php?id_plant="
USDA = "https://soilseries.sc.egov.usda.gov/OSD_Docs/"


def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


_n = [0]


def S(sid, eye, h2, body):
    _n[0] += 1
    bg = "dark2" if _n[0] % 2 else "dark"
    return (f'<section class="sec pg-sec" id="{sid}" style="background:var(--{bg})">\n  <div class="s-eye rev">{eye}</div>\n'
            f'  <h2 class="s-title rev">{h2}</h2>\n  <div class="content-body rev">\n{body}\n  </div>\n</section>\n\n')


def T(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'    <div class="pg-tw"><table class="pg-t"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


def UL(items):
    return "    <ul>\n" + "".join(f"      <li>{i}</li>\n" for i in items) + "    </ul>"


def P(*paras):
    return "\n".join(f"    <p>{p}</p>" for p in paras)


def FIG(items, cap, cls=""):
    imgs = "".join(f'<img src="../{s}" width="{w}" height="{h}" alt="{html.escape(a, quote=True)}" loading="lazy" decoding="async">' for s, w, h, a in items)
    return f'    <figure class="pg-fig {cls}"><div class="pg-figs pg-f{len(items)}">{imgs}</div><figcaption>{cap}</figcaption></figure>'


def GRID(items):
    out = '  <div class="features-grid">\n'
    for i, (name, desc) in enumerate(items, 1):
        out += (f'    <div class="feature-item rev">\n      <div class="feature-num">{i:02d}</div>\n'
                f'      <div class="feature-name">{name}</div>\n      <div class="feature-desc">{desc}</div>\n    </div>\n')
    return out + "  </div>"


B = lambda s: f'<strong style="color:var(--cream)">{s}</strong>'

# ---------------------------------------------------------------- sections
SEC = ""

# 1. answer
SEC += S("pergola-builder", "Pergola Builder", "Who Builds Custom Pergolas in Austin, TX?", P(
    B("Red Agave Landscape designs, builds, and installs custom pergolas in Austin, TX: welded steel frames, steel frames with cedar rafters, "
      "wood pergolas in Western red cedar or IPE, and aluminum louvered pergolas from Umbra Solace and 4K.") +
    " Each one is drawn for its yard and built by our own crew, with lighting wired in so the space works after dark. "
    "We draw the plans and handle the permit when the City requires one.",
    "Red Agave Landscape has built in Austin since 2009, with more than 750 projects. We hold 4.8 stars across 87 Google reviews, "
    "and we won the Best of Houzz Service award in 2019 and 2020. Every pergola starts with a free consultation, and the CAD plan is included.") + "\n" +
    UL([B("Frames:") + " mild steel in square tube, rectangular tube, or I-beam. Also cedar and IPE",
        B("Tops:") + " cedar rafters, steel rafters, or cut steel plate",
        B("Roofs:") + " V-crimp metal, smoked grey polycarbonate, or a louvered top",
        B("Louvered roofs:") + " aluminum systems from Umbra Solace and 4K",
        B("Finish on steel:") + " a penetrating clear coat or paint, put on after the last weld",
        B("Build time:") + " 3 to 5 weeks from design to finish for a custom pergola. 1 to 2 weeks for an Umbra Solace or 4K pergola",
        B("Size:") + " no minimum. A small pergola is a job we take",
        B("Who builds it:") + " our own crew cuts and stick welds the steel where the pergola stands"]) + "\n" +
    P('See finished yards in our <a href="../featured">Signature Projects</a>, or <a href="../contact">request a free consultation</a>. '
      'Text <a href="sms:5126957566">(512) 695-7566</a>.'))

# 1b. our work (kept block), moved up 2026-12-21 so built pergolas come before the guide
proj = open(f"{HERE}/pergolas_projects.html", encoding="utf-8").read()
SEC += ('<section class="sec pg-sec" id="our-work" style="background:var(--' + ("dark2" if (_n[0] + 1) % 2 else "dark") + ');padding-bottom:40px">\n'
        '  <div class="s-eye rev">Our Work</div>\n'
        '  <h2 class="s-title rev">Pergolas and Screened Porches <span class="slim-gold">We&rsquo;ve Built</span></h2>\n' + proj + "</section>\n\n")
_n[0] += 1

TOC = [("our-work", "Our work"), ("what-is-a-pergola", "What a pergola is"), ("types", "Types we build"), ("materials", "Materials"), ("spans", "Spans"), ("sizes", "Posts and rafters"),
       ("shade", "Shade"), ("rafters", "Rafter direction"), ("size", "Size and height"), ("footings", "Footings"),
       ("attached", "Attached to the house"), ("finish", "Finish and upkeep"), ("roof", "Roof options"), ("louvered", "Louvered roofs"), ("concepts", "Design concepts"),
       ("room", "Pergola to room"), ("lights", "Lights and fans"), ("vines", "Vines"), ("code", "Austin's code"),
       ("permit", "Permits"), ("process", "How we build"), ("cost", "Cost"), ("rebuild", "Rebuild or new"),
       ("questions-to-ask", "Questions to ask"), ("areas", "Where we build"), ("faq", "FAQ")]
SEC += ('<section class="sec pg-sec pg-tocsec" style="background:var(--dark2)">\n  <div class="s-eye rev">On This Page</div>\n'
        '  <nav class="pg-toc rev" aria-label="On this page">' + "".join(f'<a href="#{a}">{t}</a>' for a, t in TOC) + "</nav>\n</section>\n\n")
_n[0] += 1

# 2. what is a pergola
SEC += S("what-is-a-pergola", "The Basics", "What Is a Pergola?", P(
    "A pergola is an open frame of posts and beams with rafters or slats on top. In its plain form it has no solid roof, and it can be given one. "
    "It filters the sun, marks out a room in the yard, and gives lights, a fan, and vines something to hang from.") + "\n" +
    FIG([("images/services/pergolas/parts-of-a-pergola-diagram-800.webp", 800, 800,
          "Drawing of the parts of a pergola: concrete footings under two posts, a beam running from post to post, rafters crossing the beams, slats laid across the rafters, and a patio floor under the frame")],
        "The parts of a pergola. Drawing by Red Agave Landscape.", "pg-fig-sq") + "\n" +
    UL([B("Footing:") + " concrete in the ground under each post",
        B("Post:") + " holds the frame up. Ours run from 4x4 steel tube to 6x6 cedar",
        B("Beam:") + " runs from post to post and carries the rafters",
        B("Rafters:") + " cross the beams. Ours are 2x6 or 2x8. Their depth and spacing set the shade",
        B("Slats:") + " lie across the rafters for more shade. They are also called purlins",
        B("Ledger:") + " on an attached pergola, the member fastened to the house in place of one row of posts"]) + "\n" +
    P("People use several names for shade structures. The roof and the size tell them apart.") + "\n" +
    T(["Structure", "What it is", "Sun and rain"], [
        ["Pergola", "An open frame of posts and beams, with rafters or slats on top", "Filtered sun. Rain comes through"],
        ["Louvered pergola", "A pergola with a roof of blades that open and close", "Opens for light, closes for shade"],
        ["Patio cover", "A solid roof attached to the house, over the patio", "Full shade. Keeps the rain off"],
        ["Pavilion", "A solid roof that stands on its own posts", "Full shade. Keeps the rain off"],
        ["Gazebo", "A freestanding roofed structure, most often round or eight-sided", "Full shade. Keeps the rain off"],
        ["Screened room", "A covered frame with screens and a door", "Full shade, and a room"],
        ["Arbor", "A small arch or frame, often over a gate or a path, made to carry vines", "Shade from the vine"],
        ["Trellis", "A flat panel of lattice or wire that plants climb", "None overhead"],
        ["Shade sail", "Knitted fabric pulled tight between posts", "Blocks most of the sun. It is not a roof"]]) + "\n" +
    P('We design and build pergolas, louvered pergolas, <a href="patio-covers-pavilions-austin-tx">patio covers, pavilions</a>, screened rooms, and shade sails. '
      "A gazebo with a square or rectangular plan is a pavilion, and we build those.") + "\n" +
    P('Our comparison of a <a href="../blog/pergola-vs-pavilion-vs-shade-sail-austin-tx">pergola, a pavilion, and a shade sail</a> goes through the choice.'))

# 3. types
SEC += ('<section class="sec pg-sec" id="types" style="background:var(--' + ("dark2" if (_n[0] + 1) % 2 else "dark") + ')">\n'
        '  <div class="s-eye rev">Types</div>\n  <h2 class="s-title rev">What Kinds of Pergolas Do We Build?</h2>\n'
        '  <div class="content-body rev">\n' + P("Twelve kinds. Most yards combine two or three of them.") + "\n  </div>\n" +
        GRID([
            ("Welded Steel Pergolas", "Mild steel frames in square tube, rectangular tube, or I-beam. Our own crew cuts and stick welds the steel where the pergola stands. Slim posts, set far apart."),
            ("Steel With a Cedar Top", "A steel frame that carries cedar rafters. The steel does the structural work, and the cedar brings warmth overhead."),
            ("Cedar and IPE Pergolas", "Wood frames in Western red cedar or IPE. Both pergolas at our Hopeland project in Circle C are framed mostly in cedar."),
            ("Attached Pergolas", "Fastened to the house over a patio, a deck, or an outdoor kitchen. We attach to stucco, limestone, and brick."),
            ("Freestanding Pergolas", "Standing on their own posts anywhere in the yard. In Cedar Park ours follows the line of a privacy fence."),
            ("Louvered Pergolas", "Aluminum systems from Umbra Solace and 4K, with a roof that opens for light and closes for shade."),
            ("Shadow Pergolas", "A top designed for the shadows it throws. At Hopeland, steel triangles set at angles above the rafters block high sun and cast a pattern that moves across the deck."),
            ("Pergolas With a Roof", "V-crimp metal panels for full shade, or smoked grey polycarbonate for a roof that lets daylight through. Hopeland has the polycarbonate, above its steel triangles."),
            ("Hot Tub Covers", "A pergola or a roofed frame over the hot tub, with slatted walls on the sides where you want privacy."),
            ("Pergolas With Privacy Walls", "Slatted walls between the posts turn a pergola into an outdoor room, as on the second Hopeland pergola."),
            ("Pergolas That Become Rooms", "A steel frame can take a metal roof, a cedar ceiling, skylights, a fan, and screens. In South Austin one frame went from open pergola to screened room."),
            ("Rebuilt Pergolas", "A tired pergola kept where it stands, reframed, and given a new top, as in Circle C."),
        ]) + "\n</section>\n\n")
_n[0] += 1

# 4. materials
SEC += S("materials", "Compare", "Which Pergola Material Is Right for Austin?", P(
    "Steel for the frame, in most yards. Wood where you want warmth overhead. Aluminum when you want a roof that opens and closes.") + "\n" +
    T(["Material", "What it is", "Finish and upkeep"], [
        ["Welded steel", "Square tube, rectangular tube, or I-beam, welded on site", "A penetrating clear coat or paint. The sealer can go on again at any time"],
        ["Steel with a cedar top", "A steel frame carrying cedar rafters", "The steel as above. The cedar is sealed and re-stained every 2 to 3 years"],
        ["Western red cedar", "A wood frame and wood rafters", "Sealed and re-stained every 2 to 3 years to keep it from graying"],
        ["IPE", "One of the hardest woods used outdoors", "It resists rot and insects"],
        ["Aluminum system", "Extruded 6061-T6 aluminum posts and beams from Umbra Solace or 4K", "Powder coated by the maker to the AAMA 2604 standard"]]) + "\n" +
    P("Our custom frames are steel because steel is stiff. Stiffness is what lets a post be slim and a beam run a long way without sagging. "
      f"A published {ext(MATL, 'engineering materials table')} gives A36 steel an elastic modulus of 29.0 million psi and 6061-T6 aluminum 10.0 million psi. "
      "Steel is about 2.9 times as stiff. The same table shows steel moving about half as much as aluminum when the temperature swings.") + "\n" +
    UL([B("Slim posts:") + " the frame reads as thin lines, and the view stays open",
        B("Posts far apart:") + " fewer legs in the way of a table, a kitchen, or a walk",
        B("One frame, many jobs:") + " the same steel can carry rafters, a roof, a fan, lights, and screens"]) + "\n" +
    P(f"Wood has one more thing to plan for here. The design table in {ext(CODE, 'Austin\'s residential code')} marks the city as subject to damage from termites. "
      "Our most popular pergola keeps the structure in steel and puts the wood overhead, where you see it.",
      'Our guides go deeper: <a href="../blog/steel-pergolas-austin-tx">steel pergolas and shade structures</a> and '
      '<a href="../blog/steel-vs-aluminum-pergola-austin-tx">steel vs aluminum pergolas</a>.'))

# 5. spans
SEC += S("spans", "Structure", "How Far Can a Pergola Span Between Posts?", P(
    "About two feet for every inch of steel beam depth. Structural engineers John Ruddy and Socrates Ioannides give the rule in their paper "
    f"{ext(RULES, 'Rules of Thumb for Steel Design')}: a serviceable steel roof beam has about half an inch of depth for each foot of span.") + "\n" +
    T(["Steel beam", "Depth", "Span by that rule"], [
        ["Rectangular tubing", "4 inches", "About 8 feet"], ["Rectangular tubing", "6 inches", "About 12 feet"],
        ["Rectangular tubing", "8 inches", "About 16 feet"], ["I-beam", "10 inches", "About 20 feet"], ["I-beam", "12 inches", "About 24 feet"]]) + "\n" +
    P("The rule is a starting point, and its authors say so. The load on the top, the wind, and the connections set the final size. "
      "A rectangular tube is set with its long side standing up, because depth is what carries the span.",
      "The aluminum systems publish their own limits.") + "\n" +
    UL([f"{B('Umbra Solace:')} &ldquo;Beams can reach up to 24 ft between supports on Freestanding and Host Attached structures.&rdquo; Its lattice and insulated panel roofs span up to 16 feet with no support in between, and its motorized louver roof up to 14 feet. Source: {ext(UMBRA, 'Umbra Solace products')}",
        f"{B('4K Aluminum:')} &ldquo;2&Prime; &times; 10&Prime; beams span up to 33 ft between two 8&Prime; posts without support, and lattice spans up to 20 ft without rafters.&rdquo; Source: {ext(FOURK, '4K Aluminum')}"]) + "\n" +
    P(f"One number comes from the City. Past 24 feet between supports, the {ext(BCM, 'Building Criteria Manual')} requires drawings sealed by a Texas engineer."))

# 5b. post and rafter sizes
SEC += S("sizes", "Lumber and Steel", "What Size Posts and Rafters Does a Pergola Need?", P(
    "We build with posts from 4x4 to 6x6 and rafters of 2x6 or 2x8. Steel does the job at the small end. Cedar is most often a 6x6.") + "\n" +
    T(["Part", "Size we use", "Measured size"], [
        ["Steel post", "4x4 square tube", "4 by 4 inches"],
        ["Cedar post", "6x6, the more common size for cedar", "5.5 by 5.5 inches"],
        ["Lighter rafter", "2x6", "1.5 by 5.5 inches"],
        ["Deeper rafter", "2x8", "1.5 by 7.25 inches"]]) + "\n" +
    P("Lumber is sold by its nominal size, which is larger than the board you get. Steel tube measures what its name says.",
      "The depth of the rafter changes the shade as well as the strength. With rafters 16 inches apart on June 21, by the same geometry as the shade table below:") + "\n" +
    T(["Time", "2x6 rafters", "2x8 rafters"], [
        ["Solar noon", "About 13% shade", "About 15%"], ["4:30 pm", "About 39%", "About 48%"], ["6:00 pm", "About 67%", "About 86%"]]) + "\n" +
    P("So for a table you use in the late afternoon, the 2x8 earns its place. The span, the spacing, and the weight of any roof settle the final sizes, and they are written on your drawing."))

# 6. shade
SEC += S("shade", "Sun", "How Much Shade Does a Pergola Give in Austin?", P(
    "Less than most people expect at midday, and more than they expect in the late afternoon. In Austin the summer sun at noon is almost straight overhead.",
    f"Solar noon altitude in Austin, from {ext(SUN, 'timeanddate.com')}: 83.2 degrees above the horizon on June 21, 59.8 degrees on March 20, and 36.3 degrees on December 21.",
    "A rafter shades only by its own thickness when the sun is directly above it. As the sun drops, the depth of the rafter casts shadow too. "
    "We worked the geometry for a common rafter, a 2x8 that measures 1.5 by 7.25 inches, with the sun crossing the rafters at a right angle.") + "\n" +
    T(["When", "Rafters 16 in. apart", "Rafters 8 in. apart"], [
        ["June 21, solar noon", "About 15% shade", "About 30%"], ["June 21, 4:30 pm", "About 48%", "About 96%"],
        ["June 21, 6:00 pm", "About 86%", "Full"], ["March 20, solar noon", "About 36%", "About 71%"],
        ["December 21, solar noon", "About 71%", "Full"]]) + "\n" +
    P("This is our own calculation, not a lab test. The shadow of each rafter is its thickness plus its depth divided by the tangent of the sun's height. Two things follow.") + "\n" +
    UL([B("At summer noon an open pergola is mostly sun.") + " Rafters 16 inches apart shade about 15 percent of the floor. To shade the middle of a summer day you need rafters set close, a top set at an angle, or a roof that closes",
        B("By late afternoon the same rafters do real work.") + " When the sun is low in the west, deep rafters that cross it shade most of the floor"]) + "\n" +
    P(f"Austin needs the shade. The {ext(NWS, 'National Weather Service')} puts the 1991 to 2020 average at 29 days a year at 100 degrees or hotter. Austin had 80 of those days in 2023. "
      f"The {ext(EPA, 'Environmental Protection Agency')} says the sun's UV rays are strongest between 10 a.m. and 4 p.m.",
      'Try your own layout in the <a href="../blog/steel-pergolas-austin-tx#shade">Austin pergola shade calculator</a> in our steel pergolas guide. Pick a season, a time, and a rafter spacing.'))

# 7. rafters
SEC += S("rafters", "Layout", "Which Way Should the Rafters Run?", P(
    "Across the sun you want to block. Each direction is right for a different hour.") + "\n" +
    UL([B("Rafters running north to south") + " cross the path of the sun. They block the low sun of morning and late afternoon",
        B("Rafters running east to west") + " face the midday sun, which sits to the south. They do the most in spring, fall, and winter, when the noon sun is lower"]) + "\n" +
    P("So the first question is when you sit there. In an Austin summer the hard hours are from about 4 pm to sunset, with the sun in the west. "
      "For a dinner table or a west-facing patio, that is the sun to design against.",
      'Send us a photo of your patio and we will map the late afternoon sun: <a href="../contact">send a photo</a>.'))

# 8. size
SEC += S("size", "Planning", "How Big Should a Pergola Be?", P(
    "Big enough for what goes under it, with the posts outside that. Measure the table with its chairs pulled out, the grill and its counter, "
    "or the sofa and the walk around it. Then set the posts.",
    f"In Austin one size matters for the paperwork. The {ext(CODE, 'City code')} exempts a one-story detached accessory structure of "
    "&ldquo;no more than 200 square feet&rdquo; of floor area from a building permit, when it also meets the other limits in the permit section below.") + "\n" +
    T(["Pergola", "Area", "Within the 200 sq ft size limit?"], [
        ["10 by 10 feet", "100 sq ft", "Yes"], ["10 by 12 feet", "120 sq ft", "Yes"], ["12 by 12 feet", "144 sq ft", "Yes"],
        ["12 by 16 feet", "192 sq ft", "Yes"], ["14 by 14 feet", "196 sq ft", "Yes"], ["14 by 16 feet", "224 sq ft", "No"],
        ["16 by 20 feet", "320 sq ft", "No"], ["20 by 20 feet", "400 sq ft", "No"]]) + "\n" +
    P("The table is arithmetic. The size limit applies to a freestanding pergola. One fastened to the house is outside that exemption at any size.") + "\n" +
    UL([B("Height:") + " the same exemption caps the structure at 15 feet. The code's appendix on patio covers, which Austin adopts, limits a patio cover to one story and 12 feet",
        B("No minimum:") + " we have no smallest size",
        B("Spans:") + " the size also sets the beams. See the span table above"]) + "\n" +
    P('Our <a href="../blog/pergola-cost-austin-tx">pergola cost guide</a> prices nine sizes.'))

# 9. footings
SEC += S("footings", "The Ground", "What Does a Pergola Stand On?", P(
    "Concrete footings in the ground, one under each post. What the ground is made of decides how they go in.") + "\n" +
    UL([B("Limestone west of I-35:") + f" the USDA describes the {ext(USDA + 'T/TARRANT.html', 'Tarrant series')} as reaching hard limestone at 6 to 20 inches. Where the ground is limestone, we drill the footing holes with a rock auger",
        B("Clay east of I-35:") + f" a main soil of the Blackland Prairie is {ext(USDA + 'H/HOUSTON_BLACK.html', 'Houston Black clay')}, which opens cracks half an inch to 4 inches wide when it dries. The City requires engineer-sealed foundation plans for accessory structures on expansive soils when a project needs structural plans",
        B("Frost line:") + f" the design table in {ext(CODE, 'Austin\'s residential code')} sets the frost line depth at 12 inches",
        B("Masonry bases:") + " the posts can stand on bases of limestone chop block or brick",
        B("Buried lines:") + f" {ext(T811, 'Texas811')} says: &ldquo;Texas law requires you (or your contractor) to contact 811 two-business days (excluding weekends and holidays) before you dig, even if you&rsquo;re working in your own backyard.&rdquo;"]) + "\n" +
    P(f"When a pergola needs structural plans, the City's {ext(BCM, 'Building Criteria Manual')} lists what the footing drawings show: where each footing goes, "
      "its size and depth below grade, the strength of the concrete, the reinforcing steel, and how the frame connects to the footing."))

# 10. attached
SEC += S("attached", "At the House", "Can a Pergola Attach to the House?", P(
    "Yes. We attach pergolas to stucco, limestone, and brick houses, where the attachment point has the structural support.",
    "We engineer every attached pergola with a ledger connection, flashing, and load transfer to the home's framing. That means opening a section of siding or stucco, "
    "fastening the ledger into the rim joist or wall studs, and weatherproofing the connection. We handle all of it as part of the build.") + "\n" +
    UL([B("Attached:") + " one side hangs from the house, so there are fewer posts on the patio. It is outside the City's permit exemption, which covers detached structures",
        B("Freestanding:") + " four or more posts and no connection to the house. It can stand anywhere in the yard",
        B("Both in one yard:") + " Hopeland in Circle C has two pergolas, one over the dining table and one with slatted privacy walls"]))

# 11. finish
SEC += S("finish", "Finish", "How Is the Steel Finished, and What Upkeep Does It Need?", P(
    "Two ways. We do not sandblast and powder coat steel.") + "\n" +
    UL([B("Penetrating clear coat:") + " the steel keeps its own color and character under a clear sealer",
        B("Paint:") + " for a solid color, such as black",
        B("Left to weather:") + " some owners want the steel to rust. Our Cedar Park pergola was left to weather to a deep patina at the owners' request"]) + "\n" +
    FIG([("images/projects/steel-pergolas/welding-steel-pergola-frame-on-site-800.webp", 800, 671,
          "Crew member grinding a weld on a steel pergola post, with sparks flying, under a frame of steel beams and cedar rafters")],
        "One of our steel pergolas going up. The steel is cut, welded, and ground where it stands, and the finish goes on last.") + "\n" +
    UL([B("Why no powder coat:") + " the frame is welded where it stands. Powder coat goes on in a shop, and a weld made afterward ruins the powder coat around it",
        B("Upkeep:") + " the penetrating sealer can be put on again at any time. It does not have to be sanded off first, the way paint does",
        B("Heat:") + " steel in the Austin sun gets hot, so a painted frame gets a paint made to handle high temperatures",
        B("Rust marks:") + " in its first months, rain can carry rust off weathering steel and mark light concrete or stone below it. If the pergola stands over a pale patio, tell us at the design stage. A clear coat or paint avoids it",
        B("Aluminum:") + f" the louvered systems arrive powder coated from the maker. {ext('https://umbrasolace.com/faq', 'Umbra Solace')}'s care note: &ldquo;Avoid abrasive pads, solvent-based cleaners, and pressure washing close to the surface, which can damage the powder coat.&rdquo;"]))

# 11b. roof
SEC += S("roof", "Roof Options", "What Kind of Roof Can You Put on a Pergola?", P(
    "Metal or polycarbonate. For metal we most often use V-crimp panels. When you want daylight through the roof, we use smoked grey polycarbonate.",
    "One of the two pergolas at our Hopeland project in Circle C has the polycarbonate. It sits above the steel triangles, so daylight comes through the roof and the triangles still cut it into a pattern.") + "\n" +
    FIG([("images/projects/hopeland/banner-tall-800.webp", 800, 1067,
          "Looking up at smoked grey polycarbonate roof sheets above dark steel triangles and gray cedar rafters, with black dome pendant lights over a dining table in Circle C, Austin")],
        "Hopeland, Circle C: smoked grey polycarbonate above the steel triangles.") + "\n" +
    T(["Top", "Light under it", "Rain"], [
        ["Open rafters and slats", "Filtered sun that changes through the day", "Comes through"],
        ["Cut steel plate, as in the Hopeland triangles", "A pattern of sun and shadow", "Comes through, unless a roof sits above it"],
        ["Smoked grey polycarbonate", "Daylight, dimmed by the tint", "Runs off"],
        ["V-crimp or another metal panel", "Full shade", "Runs off"],
        ["Metal panel with a cedar ceiling and skylights", "Full shade, with daylight where the skylights are", "Runs off"],
        ["Aluminum louvers", "Open or closed, as you set them", "See the louvered section below"]]) + "\n" +
    P("Metal panels come in several shapes. These are the ones stocked or rolled in Austin by "
      f"{ext(MSC, 'Montopolis Supply Company')}, one of <a href=\"../suppliers\">our suppliers</a>. The sizes are from its catalog of November 23, 2026.") + "\n" +
    T(["Panel", "Thickness", "Width it covers"], [
        ["V-crimp", "26 gauge", "24 inches"],
        ["Corrugated", "29 gauge", "24 inches"],
        ["Classic Rib", "29 gauge", "36 inches"],
        ["R-Panel", "26 gauge", "36 inches"],
        ["Rain Guard", "26 gauge", "36 inches"],
        ["Standing seam, snap lock or double lock", "24 gauge", "16 or 17 5/8 inches"]]) + "\n" +
    UL([B("Gauge runs backward:") + " the smaller the number, the thicker the steel. A 24-gauge panel is thicker than a 29-gauge one",
        B("Slope:") + " a solid roof needs a fall so the water runs off. It is drawn into the frame from the start, with the low edge where the water should go",
        B("Weight:") + " a roof adds load that open rafters do not carry. The posts, the beams, and the footings are sized for it",
        B("Adding one later:") + " tell us at the design stage if you think you will want a roof, and the frame is made ready for it",
        B("The lot:") + " a solid roof counts toward the impervious cover limit. See the permit section below"]) + "\n" +
    P('For a full roof with a finished ceiling, see our <a href="patio-covers-pavilions-austin-tx">patio covers and pavilions</a>.'))

# 12. louvered
SEC += S("louvered", "Louvered Roofs", "What If You Want a Roof That Opens and Closes?", P(
    "Then you want a louvered pergola. The blades turn to let the sun in, and close when you want shade or cover.",
    "We install aluminum louvered pergolas from Umbra Solace and 4K. We use them because they are better than the cheaper kits. "
    "A louvered roof answers the summer noon problem in the shade table above, because it closes.",
    f"Umbra Solace is sold through contractors. It describes its louvers this way: &ldquo;Motorized aluminum blades open for light and close for shade, "
    "so you can adjust coverage as the sun moves through the day.&rdquo; The same system also takes a lattice roof or an insulated panel roof.") + "\n" +
    T(["", "Umbra Solace", "4K Aluminum"], [
        ["Structure", "6061-T6 aluminum members, 6063 end caps", "Extruded 6061-T6 posts and beams. Lattice is 6063-T6"],
        ["Finish", "AAMA 2604 powder coat", "AAMA 2604 powder coat"],
        ["Hardware", "Stainless steel fasteners", "304 stainless steel. No plastic end caps"],
        ["Maker's warranty", "Limited lifetime on extrusions, 20 years on the finish", "20 years on material and on the powder coat, standard colors"],
        ["Our build time", "1 to 2 weeks", "1 to 2 weeks"]]) + "\n" +
    P(f"The specifications and warranties in the table are the makers' own, from {ext(UMBRA, 'Umbra Solace')} and {ext(FOURK, '4K Aluminum')}. "
      "Umbra Solace comes in six finishes: Bronze, Classic White, Graphite Black, Beechwood, Natural Oak, and Spanish Cedar. See them beside a pool on our <a href=\"umbra-solace-pergolas-austin-tx\">Umbra Solace pergolas and pools</a> page.",
      "A welded steel pergola has a fixed top. We design that top for shade instead: the depth of the rafters, how close they sit, and which way they run. "
      "We help you choose between the two at the consultation."))

# 12b. design concepts, Umbra Solace pergolas with stone, water and fire (pictures 44 to 50, added 2026-12-21 at Jensen's request).
# These are concepts, never built work: keep the plain line saying so, and keep them out of the "our work" block.
UC = "images/umbra-solace/"


def CFIG(slug, alt, cap, wide=False):
    sizes = "(max-width:820px) 100vw, 820px" if wide else "(max-width:700px) 100vw, 400px"
    return (f'      <figure class="pg-cf{" pg-cf-wide" if wide else ""}"><img src="../{UC}{slug}-800.webp" '
            f'srcset="../{UC}{slug}-800.webp 800w, ../{UC}{slug}-1600.webp 1600w" sizes="{sizes}" width="800" height="531" '
            f'alt="{html.escape("Design concept: " + alt, quote=True)}" loading="lazy" decoding="async"><figcaption>{cap}</figcaption></figure>\n')


CONCEPTS = [
    ("stone-walled-lap-pool-louver-pergola-fire-lounge", "A black aluminum pergola with a louvered roof over a fire lounge at the end of a lap pool between two stone walls, live oaks behind",
     "<strong>The Cut.</strong> A lap pool runs between two stone walls to a fire lounge under the pergola."),
    ("stone-stair-slot-lit-steps-to-pool-pergola", "Lit stone steps between two tall stone walls leading down to a pool, with a black aluminum louvered pergola on the right",
     "<strong>The Stair Slot.</strong> Lit steps go down between tall stone walls to the pool."),
    ("three-stone-arches-spa-pool-pergola", "Three stone arches around a spa beside a pool, with a black aluminum pergola and two loungers on the deck",
     "<strong>Three Arches.</strong> Stone arches shelter a spa, and the pergola shades the deck."),
    ("terraced-stone-rings-fire-bowls-pool-pergola", "Terraced curved stone walls planted with agaves and two steel fire bowls above a pool, with a black aluminum pergola at the right",
     "<strong>Stone Rings.</strong> Curved terraces hold agaves and two fire bowls above the pool."),
    ("wide-stone-steps-into-pool-pergola-dining", "Wide lit stone steps leading into a pool, with a dining table under a black aluminum lattice pergola at dusk",
     "<strong>Temple Steps.</strong> Wide steps step down into the pool, with dinner under the pergola."),
    ("stone-wall-arch-gate-pool-pergola", "A tall stone wall with an arched opening and a black steel gate, a pool and a black aluminum pergola visible beyond",
     "<strong>The Arch Gate.</strong> A stone wall opens through an arch to the pool and the pergola."),
    ("stone-wall-three-spouts-pool-fire-trough-pergola", "Three water spouts falling from a stone wall into a pool, with a steel fire trough and a black aluminum pergola beside it",
     "<strong>Three Spouts.</strong> Water falls from a stone wall into the pool, with fire close by."),
]
SEC += S("concepts", "Design Concepts", "What Does an Aluminum Pergola Look Like With Stone, Water, and Fire?", P(
    B("A black aluminum pergola, with a lattice or louvered roof, sits well against stone walls, still water, and fire.") +
    " Aluminum looks cleanest next to something heavy and old, so we drew a set of yards that pair an Umbra Solace pergola with cut stone, a pool, and live oaks.",
    "These are design concepts, drawn by Red Agave around Umbra Solace pergolas. They show what we design and build around one, and none of them is a finished project.") + "\n" +
    '    <div class="pg-cg">\n' +
    "".join(CFIG(s, a, c, wide=(i == 0)) for i, (s, a, c) in enumerate(CONCEPTS)) +
    "    </div>\n" +
    P('More of these yards, with the pools and fire beside them, are on our <a href="umbra-solace-pergolas-austin-tx">Umbra Solace pergolas and pools</a> page.'))

# 13. room
SEC += S("room", "More Than a Pergola", "Can a Pergola Become a Room?", P(
    "Yes, when the frame is steel. In South Austin the frame went up first and stood alone as an open pergola. "
    "The same frame then took a metal roof, a cedar plank ceiling, two skylights, a fan, and screens.") + "\n" +
    FIG([("images/projects/south-austin-screened-room/01-steel-pergola-frame-on-slab-800.webp", 800, 1067,
          "Welded steel pergola frame standing on a concrete slab against the back wall of a house in South Austin"),
         ("images/projects/south-austin-screened-room/09-screened-room-interior-800.webp", 800, 1067,
          "Finished screened room in South Austin with a cedar plank ceiling, a skylight, a black ceiling fan, and black-framed screens")],
        "South Austin: the open steel frame, and the same frame with a roof, a cedar ceiling, and screens.") + "\n" +
    UL([B("Pergola:") + " the open frame of posts and beams",
        B("Patio cover or pavilion:") + " the frame with a solid roof",
        B("Screened room:") + " the covered frame with screens and a door"]) + "\n" +
    P('If you think you will want a roof later, say so at the start, and the frame is sized for it. See the <a href="../blog/custom-pergola-build-south-austin-tx">South Austin build step by step</a> '
      'and our <a href="patio-covers-pavilions-austin-tx">patio covers and pavilions</a> page.'))

# 14. lights
SEC += S("lights", "Fitting Out", "What Goes On and Under a Pergola?", P(
    "Light, air, privacy, and the reason you built it.") + "\n" +
    UL([B("Lights:") + ' pendants under the beams, as at Hopeland, or COB light strips along the frame. We install both 12-volt and 24-volt lighting. See our <a href="landscape-lighting-austin-tx">landscape lighting</a>',
        B("A ceiling fan:") + " the South Austin room has a ceiling fan with a light",
        B("Outlets:") + " weatherproof outlets, with the wiring run through the posts and beams so no conduit shows. We coordinate with a licensed electrician for the panel connection",
        B("Privacy walls:") + " slatted walls between the posts, as on the second Hopeland pergola",
        B("A hot tub:") + " a cover overhead, slatted walls for privacy, and lights wired in with the frame",
        B("An outdoor kitchen:") + ' a grill and a counter under shade. See our <a href="outdoor-kitchens-austin-tx">outdoor kitchens</a>',
        B("A deck or a patio:") + ' the floor under the frame. See our <a href="custom-decks-austin-tx">custom decks</a> and <a href="patios-austin-tx">patios</a>']) + "\n" +
    FIG([("images/projects/hopeland/IMG_9566-800.webp", 800, 1067,
          "Dark steel triangles set at alternating angles above gray cedar pergola rafters, under a smoked grey polycarbonate roof, with black dome pendant lights over a dining table on a composite deck beside a steel planter in Circle C, Austin"),
         ("images/projects/hopeland/IMG_9652-800.webp", 800, 1067,
          "Pergola with slatted privacy walls and woven pendant lights over an outdoor living room, behind a composite deck platform with a boulder fire pit in Circle C, Austin")],
        "Hopeland, Circle C: pendant lights under steel triangles, and the second pergola with slatted privacy walls.") + "\n" +
    P(f"One wiring rule comes from the City. Its {ext(EXEMPT, 'list of work exempt from permits')} covers low-voltage equipment &ldquo;operating at less than 25 volts and not capable of supplying more than 50 watts of energy.&rdquo; "
      "New house-voltage wiring for a ceiling fan or an outlet is not on that list."))

# 15. vines
SEC += S("vines", "Planting", "What Can Grow on a Pergola in Austin?", P(
    "A native vine. Three that the Lady Bird Johnson Wildflower Center lists for sun or part shade:") + "\n" +
    T(["Vine", "How it climbs", "What it gives"], [
        [ext(WF + "BICA", "Crossvine"), "By tendrils. &ldquo;Can climb to 36-50 feet&rdquo;", "Evergreen leaves. Red and yellow trumpet flowers, March to May"],
        [ext(WF + "LOSE", "Coral honeysuckle"), "By twining. Stems up to about 20 feet", "Evergreen leaves. Red flowers, March to June. &ldquo;Great for arbors&rdquo;"],
        [ext(WF + "GESE", "Carolina jessamine"), "By twining. Stems up to about 20 feet", "Evergreen leaves. Fragrant yellow flowers, most often in early spring"]]) + "\n" +
    UL([B("Sun:") + " all three take sun or part shade. Of crossvine it says &ldquo;best flowering is achieved in full sun&rdquo;",
        B("Hummingbirds:") + " it lists crossvine and coral honeysuckle as hummingbird plants",
        B("A start:") + " coral honeysuckle twines, and the Wildflower Center notes that it needs some help to begin climbing",
        B("A caution:") + " it warns that the flowers, leaves, and roots of Carolina jessamine are poisonous to people and livestock if eaten"]) + "\n" +
    P("Tell us at the design stage if you want a vine, so the plan leaves a planting bed at the foot of a post. "
      'More natives are in our guide to the <a href="../blog/best-native-plants-austin-tx">best native plants for Austin</a>.'))

# 16. code
SEC += S("code", "The Rules", "What Does Austin's Building Code Ask of a Pergola?", P(
    f"The City of Austin adopts the 2024 International Residential Code with its own amendments, in {ext(CODE, 'City Code Chapter 25-12, Article 11')}. "
    "Its table of climatic and geographic design criteria gives the numbers a structure in Austin is designed to.") + "\n" +
    T(["Design criterion", "Austin's value"], [
        ["Wind design speed", "105 miles per hour"], ["Ground snow load", "5 pounds per square foot"], ["Frost line depth", "12 inches"],
        ["Seismic design category", "A"], ["Subject to damage from termites", "Yes"], ["Windborne debris zone", "No"]]) + "\n" +
    P(f"Austin also adopts the code's appendix on patio covers, {ext(BF, 'Appendix BF')}. It defines a patio cover as &ldquo;A structure with open or glazed walls that is used for recreational, "
      "outdoor living purposes associated with a dwelling unit.&rdquo; The appendix sets four things.") + "\n" +
    UL([B("Use:") + " patio covers &ldquo;shall be used only for recreational, outdoor living purposes, and not as carports, garages, storage rooms or habitable rooms&rdquo;",
        B("Height:") + " &ldquo;one-story structures not exceeding 12 feet&rdquo;",
        B("Loads:") + " &ldquo;all dead loads plus a vertical live load of not less than 10 pounds per square foot,&rdquo; and the code's minimum wind loads",
        B("Slab without footings:") + " allowed only &ldquo;In areas with a frostline depth of zero.&rdquo; Austin's table sets 12 inches"]) + "\n" +
    P(f"{B('The engineer&rsquo;s seal.')} The City's {ext(BCM, 'Building Criteria Manual')}, in section 4.4.4.4, says drawings &ldquo;must be sealed by a Texas Registered Engineer&rdquo; for three things: "
      "foundation plans for &ldquo;private dwellings and accessory structures located on expansive soils,&rdquo; &ldquo;unsupported spans greater than 24 feet,&rdquo; and &ldquo;pre-engineered systems or members.&rdquo; "
      "Section 4.4.4.5 adds framing plans &ldquo;that do not fully meet the prescriptive requirements&rdquo; of the residential code, sealed by an engineer or an architect. "
      "The manual's own framing sections are written for wood construction, so plan on sealed drawings for a welded steel pergola that needs a permit.",
      "These numbers are for the engineer and the plan reviewer. They are why a permitted pergola is drawn before it is built."))

# 17. permit
SEC += S("permit", "Permits", "Do You Need a Permit for a Pergola in Austin?", P(
    f"A small freestanding pergola can fit the City's exemption. An attached one does not. The {ext(CODE, 'City code')} and the City's {ext(EXEMPT, 'list of work exempt from building permits')} "
    "do not name pergolas. The item that fits a freestanding one reads:",
    "&ldquo;A one-story detached accessory structure that is no more than 200 square feet (18.58 m<sup>2</sup>) of floor area, no more than 15 feet (4,572 mm) in height, "
    "does not create a dwelling, contains no plumbing, and is not located within a flood hazard area.&rdquo;") + "\n" +
    T(["Your pergola", "Under that wording"], [
        ["Freestanding, 200 sq ft or less, 15 ft or less, outside a flood hazard area", "Fits the exemption"],
        ["Freestanding, over 200 sq ft", "Outside the exemption"],
        ["Attached to the house, any size", "Outside the exemption. The item says detached"],
        ["In a flood hazard area", "Outside the exemption"],
        ["With a sink or other plumbing", "Outside the exemption"]]) + "\n" +
    UL([B("Exempt work still follows the code.") + " The City's page says: &ldquo;work exempt from a permit must still comply with applicable Building Codes, City Codes, and all other applicable ordinances.&rdquo;",
        B("Impervious cover.") + ' A solid roof counts toward the impervious cover limit of the lot. The City\'s text does not name an open pergola with no solid roof, and what is on the ground under it counts by its own rule. See our <a href="../blog/impervious-cover-austin-tx">impervious cover guide</a>',
        B("Your HOA.") + ' Many neighborhoods ask for approval before anything is built. See our guides to <a href="../blog/circle-c-hoa-landscape-approval-austin-tx">Circle C</a>, <a href="../blog/steiner-ranch-hoa-landscape-approval-austin-tx">Steiner Ranch</a>, and <a href="../blog/mueller-hoa-landscape-approval-austin-tx">Mueller</a>',
        B("Other cities.") + " These are the City of Austin's rules. Lakeway, Bee Cave, Cedar Park, and Georgetown each have their own",
        B("Who does it.") + " We draw the plans and handle the permit"]) + "\n" +
    P('For roofed structures see our <a href="../blog/patio-cover-permit-austin-tx">patio cover permit guide</a>, and for decks, walls, fences, and trees our guide to '
      '<a href="../blog/landscaping-permit-austin-tx">landscaping permits in Austin</a>.'))

# 18. process
SEC += ('<section class="sec pg-sec" id="process" style="background:var(--' + ("dark2" if (_n[0] + 1) % 2 else "dark") + ')">\n'
        '  <div class="s-eye rev">How It Works</div>\n  <h2 class="s-title rev">How Is a Pergola Designed and Built?</h2>\n'
        '  <div class="content-body rev">\n' + P(
            "In six steps. A custom pergola takes 3 to 5 weeks from design to finish. An Umbra Solace or 4K pergola can take 1 to 2 weeks.") + "\n  </div>\n" +
        GRID([
            ("Free Consultation", "We come to the yard. We look at where you sit, where the sun is in the late afternoon, what the ground is, and what the pergola attaches to."),
            ("CAD Plan", "The pergola is drawn to scale with its posts, beams, top, and the patio or deck around it. The CAD plan is included."),
            ("Itemized Quote", "The quote is itemized and in writing, so you see what each part of the pergola costs before work starts."),
            ("Plans and Permit", "We check the City's rules for your lot, draw the plans, and handle the permit when one is required."),
            ("Footings and Frame", "Our crew sets the footings, then cuts and welds the steel frame where it stands."),
            ("Finish and Lights", "The clear coat or paint goes on after the last weld. Then the lights and the fan are wired in."),
        ]) + "\n</section>\n\n")
_n[0] += 1

# 19. cost
SEC += S("cost", "Price", "What Does a Pergola Cost in Austin?", P(
    'Every pergola is quoted from its drawing, after a free consultation. Our <a href="../blog/pergola-cost-austin-tx">pergola cost guide</a> gives our prices by size and by type, '
    "sets the three kinds side by side, and explains why national averages run lower. Five things move the price.") + "\n" +
    UL([B("The steel:") + " square tube, rectangular tube, or I-beam, and how much of it",
        B("The size and the spans:") + " how far the beams run between posts",
        B("The top:") + " cedar rafters, steel rafters, cut steel plate, a metal or polycarbonate roof, or a louvered system",
        B("What it carries:") + " lights, a fan, privacy walls, a roof",
        B("The ground:") + " a new slab or footings, or an existing patio or deck, and whether rock has to be drilled"]) + "\n" +
    P('Send your rough dimensions and we will give you a range: <a href="../contact">send dimensions</a>.'))

# 20. rebuild
SEC += S("rebuild", "Old Pergolas", "Should You Rebuild an Old Pergola or Build New?", P(
    "Start with what is in the yard now.") + "\n" +
    UL([B("Build new") + " when there is no shade where you sit. In Cedar Park we built the pergola from scratch",
        B("Rebuild") + " when a pergola already stands where you want the shade. In Circle C the old pergola was sun-bleached and failing. We kept the structure, reframed it, and capped it with custom-cut steel triangles under a smoked grey polycarbonate roof"]) + "\n" +
    P("A rebuild keeps the footprint that is already there, so the design work goes into the frame and the top. It is quoted the same way as a new pergola: itemized, in writing, after we see the frame. "
      'Our post on the <a href="../blog/steel-pergola-rebuild-circle-c-austin-tx">steel pergola rebuild in Circle C</a> shows that job.',
      B("When is a pergola the wrong structure?") + " When you need to stay dry. An open pergola filters the sun and lets the rain through. For full cover there are four routes: "
      '<a href="#roof">V-crimp metal or smoked grey polycarbonate</a> on the pergola frame, an insulated panel roof on an aluminum system, a full room like the one in South Austin, or a <a href="patio-covers-pavilions-austin-tx">patio cover</a>.'))

# 21. questions to ask
SEC += S("questions-to-ask", "Hiring", "What Should You Ask a Pergola Builder?", P(
    "Nine questions. Our answers are beside them.") + "\n" +
    T(["Ask", "Our answer"], [
        ["Who draws the plan?", "We do. The CAD plan is included"],
        ["Who builds it?", "Our own crew"],
        ["What is the frame made of?", "Mild steel in square tube, rectangular tube, or I-beam. Or cedar, IPE, or a named aluminum system"],
        ["Where is the steel welded?", "On site, where the pergola stands"],
        ["How is the steel finished?", "A penetrating clear coat or paint, after the last weld"],
        ["What do the footings go into?", "We look at the ground first. In limestone we drill with a rock auger"],
        ["Who handles the permit?", "We draw the plans and handle the permit"],
        ["Is the quote itemized?", "Yes, in writing, before work starts"],
        ["How long will it take?", "3 to 5 weeks for a custom pergola. 1 to 2 weeks for an Umbra Solace or 4K pergola"]]) + "\n" +
    P(f"The Texas Attorney General's page on {ext(AG, 'how to avoid home improvement scams')} asks for the same things.") + "\n" +
    UL([B("Bids in writing:") + " &ldquo;Get the bids in writing, and look for detail about exactly what will be done.&rdquo;",
        B("A written contract:") + " &ldquo;Insist on a written contract that specifically states what the contractor will do, when the work will start, and when it will be completed.&rdquo;",
        B("The last payment:") + " &ldquo;you should not pay in full until the work is complete and you have inspected it yourself and found it satisfactory.&rdquo;"]) + "\n" +
    P('Our guide to <a href="../blog/outdoor-living-contractor-austin-tx">reading three bids that look the same</a> goes through a bid line by line.'))

# 23. areas
LOC = [("westlake-hills-tx", "Westlake Hills"), ("rollingwood-tx", "Rollingwood"), ("tarrytown-tx", "Tarrytown"), ("barton-creek-tx", "Barton Creek"),
       ("circle-c-tx", "Circle C"), ("mueller-tx", "Mueller"), ("great-hills-tx", "Great Hills"), ("steiner-ranch-tx", "Steiner Ranch"),
       ("lakeway-tx", "Lakeway"), ("bee-cave-tx", "Bee Cave"), ("dripping-springs-tx", "Dripping Springs"), ("cedar-park-tx", "Cedar Park"),
       ("leander-tx", "Leander"), ("round-rock-tx", "Round Rock"), ("pflugerville-tx", "Pflugerville"), ("georgetown-tx", "Georgetown"),
       ("buda-kyle-tx", "Buda and Kyle")]
SEC += S("areas", "Service Area", "Where Do We Build Pergolas?", P(
    "Across Austin and the towns around it. Each of these pages covers the lots, the soil, and the rules in one place.") + "\n" +
    '    <div class="cross-links">' + "".join(f'<a class="cross-link" href="../locations/{s}">{n}</a>' for s, n in LOC) + "</div>\n" +
    P('In <a href="../locations/cedar-park-tx">Cedar Park</a> we built a steel pergola from scratch along a privacy fence. In <a href="../locations/circle-c-tx">Circle C</a> a sun-bleached pergola was reframed and capped with steel triangles, and a second pergola in the same backyard has slatted privacy walls. '
      "In South Austin a steel pergola frame became a screened room.",
      'Related services: <a href="patio-covers-pavilions-austin-tx">patio covers and pavilions</a>, <a href="outdoor-living-austin-tx">outdoor living</a>, '
      '<a href="outdoor-kitchens-austin-tx">outdoor kitchens</a>, <a href="custom-decks-austin-tx">custom decks</a>, <a href="landscape-lighting-austin-tx">landscape lighting</a>, '
      'and <a href="landscape-design-austin-tx">landscape design</a>.'))

# ---------------------------------------------------------------- FAQ
A = lambda href, text: f'<a href="{href}">{text}</a>'
FAQS = [
    ("Who builds custom pergolas in Austin, TX?",
     "Red Agave Landscape designs and builds custom pergolas in Austin: welded steel frames, steel frames with cedar rafters, cedar and IPE pergolas, and aluminum louvered pergolas from Umbra Solace and 4K. Every pergola is built by our own crew and starts with a free consultation, with the CAD plan included."),
    ("Do I need a permit to build a pergola in Austin?",
     "A freestanding pergola can fit the City of Austin's exemption for a one-story detached accessory structure of no more than 200 square feet and no more than 15 feet in height, with no plumbing, outside a flood hazard area. A pergola attached to the house is outside that exemption, and so is a freestanding one over 200 square feet. Exempt work still has to meet the building code and City code. We draw the plans and handle the permit."),
    ("How big can a pergola be without a permit in Austin?",
     "The City's exemption covers a detached structure of no more than 200 square feet of floor area and no more than 15 feet in height. A freestanding pergola of 12 by 16 feet is 192 square feet. One of 14 by 16 feet is 224 square feet and is over the limit."),
    ("What is the difference between a pergola and a pavilion?",
     "A pergola is an open frame of posts and beams with rafters or slats on top. A pavilion has a solid roof on its own posts and gives full shade and rain protection."),
    ("What is the difference between a pergola, an arbor, and a gazebo?",
     "A pergola is an open frame large enough to sit under. An arbor is a small arch or frame, often over a gate or a path, made to carry vines. A gazebo is a freestanding roofed structure, most often round or eight-sided."),
    ("What materials hold up best in Austin's climate?",
     "Steel and IPE are the most durable choices for Central Texas. A steel frame finished with a penetrating clear coat or paint stands up to sun, heat, and rain with little upkeep. IPE is one of the hardest woods used outdoors and resists rot and insects. Western red cedar performs well when it is sealed and re-stained every 2 to 3 years."),
    ("Steel or wood: which is better for an Austin pergola?",
     "For the longest life and the least upkeep, steel. Cedar is warm and needs staining every 2 to 3 years to keep from graying. Our most popular option is the hybrid: a steel structural frame with cedar rafters and slats, so the structure is steel and the part you look up at is wood."),
    ("How much shade does a pergola give in Austin?",
     "At solar noon on June 21 the sun over Austin is 83 degrees above the horizon, and 2x8 rafters set 16 inches apart shade about 15 percent of the floor. At 6:00 pm the same rafters shade about 86 percent. Rafters 8 inches apart shade about 30 percent at noon. These figures are our own geometry."),
    ("Which way should pergola rafters run in Austin?",
     "Across the sun you want to block. Rafters running north to south block the low sun of morning and late afternoon. Rafters running east to west do the most at midday in spring, fall, and winter. In an Austin summer the hard hours are from about 4 pm to sunset, with the sun in the west."),
    ("How far can a steel pergola span between posts?",
     "A published rule of thumb for steel roof beams is half an inch of beam depth for each foot of span. By that rule an 8-inch rectangular tube spans about 16 feet and a 12-inch I-beam about 24 feet. The load, the wind, and the connections set the final size. Past 24 feet between supports, the City of Austin requires an engineer's seal."),
    ("How much does a custom pergola cost in Austin?",
     "Every pergola is quoted after a free on-site consultation. The price is set by the material, the size, the roof type, and the electrical work. Our pergola cost guide gives our prices by size and by type."),
    ("How long does a pergola take to build?",
     "A custom pergola takes 3 to 5 weeks from design to finish. Our crew cuts and welds the steel frame where it stands. An Umbra Solace or 4K aluminum pergola can take 1 to 2 weeks."),
    ("Can you attach a pergola to my house?",
     "Yes. We attach pergolas to stucco, limestone, and brick houses, where the attachment point has the structural support. We engineer every attached pergola with a ledger connection, flashing, and load transfer to the home's framing. Posts can also stand on bases of limestone chop block or brick."),
    ("What kind of roof can you put on a pergola?",
     "Metal or polycarbonate. For metal we most often use V-crimp panels, which give full shade. Smoked grey polycarbonate lets daylight through. One of our two Hopeland pergolas in Circle C has smoked grey polycarbonate above its steel triangles. We also install aluminum louvered pergolas that open and close."),
    ("What size posts and rafters do you use?",
     "Posts run from 4x4 steel tube to 6x6, and 6x6 is the more common size for cedar. Rafters are 2x6 or 2x8. The span, the spacing, and any roof on top settle the final sizes."),
    ("Do you build hot tub covers?",
     "Yes. We build pergolas and roofed frames over hot tubs. The top can be open rafters, V-crimp metal, or smoked grey polycarbonate, and slatted walls add privacy."),
    ("Do you install louvered pergolas?",
     "Yes. We install aluminum louvered pergolas from Umbra Solace and 4K. The blades open for light and close for shade. Both makers build in 6061-T6 aluminum with an AAMA 2604 powder coat."),
    ("Can a pergola become a screened room later?",
     "Yes, when the frame is steel. In South Austin our steel frame stood as an open pergola, then took a metal roof, a cedar plank ceiling, two skylights, a fan, and screens. Tell us at the start if you want a roof later, and the frame is sized for it."),
    ("What about fans, lights, and outlets?",
     "We install ceiling fans, LED downlights, string light hooks, and weatherproof outlets on most pergola projects. Electrical runs through the posts and beams, so no conduit shows. We coordinate with a licensed electrician for the panel connection."),
    ("Why is the steel not powder coated?",
     "Because the frame is welded where it stands. Powder coat goes on in a shop, and a weld made afterward ruins the powder coat around it. Powder coating a finished frame in the yard is hard to do well. We finish steel with a penetrating clear coat or paint after the last weld."),
    ("What upkeep does a steel pergola need?",
     "The penetrating sealer can be put on again at any time, and it does not have to be sanded off first, the way paint does. Steel in the Austin sun gets hot, so a painted frame gets a paint made to handle high temperatures."),
    ("Can the steel be left to rust?",
     "Yes. Some owners want the steel to rust. Our Cedar Park pergola was left to weather to a deep patina at the owners' request. In its first months, rain can carry rust off weathering steel and mark light concrete or stone below it. A penetrating clear coat or paint avoids that."),
    ("What wind speed is a pergola in Austin designed for?",
     "The design table in the City of Austin's residential code sets the wind design speed at 105 miles per hour and the ground snow load at 5 pounds per square foot. The engineer sizes the frame, the connections, and the footings to those numbers when a pergola needs structural plans."),
    ("When does a pergola need an engineer's stamp in Austin?",
     "The City of Austin's Building Criteria Manual requires drawings sealed by a Texas engineer for foundations on expansive soils, for unsupported spans greater than 24 feet, and for pre-engineered systems. Framing that does not fully meet the residential code's prescriptive requirements must be sealed by an engineer or an architect. A pergola small enough for the permit exemption needs none of this."),
    ("How are the footings dug in limestone?",
     "With a rock auger. Where the ground is limestone, we drill the footing holes."),
    ("Does a pergola count as impervious cover in Austin?",
     "A solid roof counts toward the impervious cover limit of the lot. The City of Austin's text does not name an open pergola with no solid roof, and what is on the ground under it counts by its own rule."),
    ("What vines grow on a pergola in Austin?",
     "Three native vines the Lady Bird Johnson Wildflower Center lists for sun or part shade are crossvine, coral honeysuckle, and Carolina jessamine. All three are evergreen. Carolina jessamine is poisonous if eaten."),
    ("Can you rebuild my old pergola?",
     "Yes. In Circle C the old pergola was sun-bleached and failing. We kept the structure, reframed it, and capped it with custom-cut steel triangles. A rebuild is quoted the same way as a new pergola, after we see the frame."),
    ("Do you build pergolas in Cedar Park?",
     "Yes. In Cedar Park we built a steel pergola from scratch, with square steel posts and a long steel beam carrying wood rafters over a stone patio along a privacy fence. We also build in Leander, Round Rock, Georgetown, Lakeway, Bee Cave, and across Austin."),
    ("Do you build gazebos?",
     "We build the square and rectangular kind of freestanding roofed structure, which is a pavilion: a solid roof on its own posts. In West Lake Hills we built an outdoor kitchen under its own flat roof."),
    ("Is there a minimum size for a pergola?",
     "No. We have no minimum size."),
]
FAQ_LINKS = {  # visible answer gets a link appended; the schema text stays plain
    "How much does a custom pergola cost in Austin?": ' <a href="../blog/pergola-cost-austin-tx">See the pergola cost guide</a>.',
    "Do you build gazebos?": ' <a href="patio-covers-pavilions-austin-tx">See patio covers and pavilions</a>.',
    "Do you build pergolas in Cedar Park?": ' <a href="../locations/cedar-park-tx">More on our Cedar Park work</a>.',
    "Do I need a permit to build a pergola in Austin?": f' Source: {ext(EXEMPT, "City of Austin, Work Exempt from Building Permits")}.',
}
faq_bg = "dark2" if (_n[0] + 1) % 2 else "dark"
FAQ_HTML = (f'<section class="sec pg-sec" id="faq" style="background:var(--{faq_bg})">\n  <div class="s-eye rev">Common Questions</div>\n'
            '  <h2 class="s-title rev">Pergola FAQ</h2>\n  <div class="faq-list">\n' +
            "".join(f'    <details class="faq-item rev">\n      <summary class="faq-q">{html.escape(q, quote=False)}</summary>\n'
                    f'      <div class="faq-a">{html.escape(a, quote=False)}{FAQ_LINKS.get(q, "")}</div>\n    </details>\n' for q, a in FAQS) +
            "  </div>\n</section>\n\n")
assert not [q for q in FAQ_LINKS if q not in dict(FAQS)], "FAQ_LINKS key not in FAQS"

# ---------------------------------------------------------------- sources
SRC = [
    ("Permit exemptions, design criteria table, adoption of the 2024 code and Appendix BF", ext(CODE, "City of Austin, City Code Chapter 25-12, Article 11 (Residential Code), sections 25-12-241 and 25-12-243"), DATE_TXT),
    ("Permit exemptions, plain-language list", ext(EXEMPT, "City of Austin, Austin Development Services: Work Exempt from Building Permits"), "December 8, 2026"),
    ("Patio cover appendix", ext(BF, "International Code Council: 2024 International Residential Code, Appendix BF, Patio Covers"), DATE_TXT),
    ("Footing drawings and the engineer's seal", ext(BCM, "City of Austin: Building Criteria Manual, section 4.4.4"), "November 29, 2026"),
    ("Steel and aluminum stiffness", ext(MATL, "LibreTexts, Strength of Materials: Material Properties"), "November 28, 2026"),
    ("Beam depth rule", ext(RULES, "Ruddy and Ioannides: Rules of Thumb for Steel Design"), "November 29, 2026"),
    ("Sun height in Austin", ext(SUN, "timeanddate.com: Sun in Austin"), "November 28, 2026"),
    ("Days at 100 degrees", ext(NWS, "National Weather Service, Austin/San Antonio: Austin Area temperature rankings"), "November 20, 2026"),
    ("Hours of strongest UV", ext(EPA, "U.S. Environmental Protection Agency: Sun Safety Tips"), "November 20, 2026"),
    ("Umbra Solace materials, roofs, spans, care", ext(UMBRA, "Umbra Solace: Products") + " and " + ext("https://umbrasolace.com/faq", "FAQ"), "December 8, 2026"),
    ("4K materials and spans", ext(FOURK, "4K Aluminum"), "December 8, 2026"),
    ("Soils", "USDA Natural Resources Conservation Service: " + ext(USDA + "T/TARRANT.html", "Tarrant series") + " and " + ext(USDA + "H/HOUSTON_BLACK.html", "Houston Black series"), "December 14, 2026"),
    ("Notice before digging", ext(T811, "Texas811: Homeowner guide"), "December 8, 2026"),
    ("Bids and contracts", ext(AG, "Texas Attorney General: How to Avoid Home Improvement Scams"), "December 8, 2026"),
    ("Vines", "Lady Bird Johnson Wildflower Center: " + ext(WF + "BICA", "crossvine") + ", " + ext(WF + "LOSE", "coral honeysuckle") + ", " + ext(WF + "GESE", "Carolina jessamine"), DATE_TXT),
]
SRC_HTML = (f'<section class="sec pg-sec" id="sources" style="background:var(--{faq_bg});padding-top:0">\n  <div class="content-body rev">\n'
            f'    <h2 class="pg-h3" style="margin-top:0">What Sources Did We Use?</h2>\n'
            f'    <p style="font-size:13px">Build methods, finishes, and build times are Red Agave&rsquo;s own. The shade percentages are our own geometry. '
            f'Project details are from our own builds in Cedar Park, Circle C, East Austin, and South Austin. Each outside fact was read on its source on the date shown. Page updated {DATE_TXT}.</p>\n' +
            T(["Topic", "Source", "Read"], [[a, b, c] for a, b, c in SRC]) + "\n  </div>\n</section>\n")

CTA = ('<section class="sec" style="background:var(--gold);text-align:center">\n'
       '  <h2 style="font-family:\'Bebas Neue\',Impact,sans-serif;font-size:clamp(48px,7vw,88px);color:var(--dark);line-height:.88;margin-bottom:20px">Ready to Start?</h2>\n'
       '  <p style="font-size:9px;letter-spacing:3px;text-transform:uppercase;color:rgba(8,11,6,.55);margin-bottom:36px">Free Consultation &middot; CAD Plan Included</p>\n'
       '  <a href="../contact" style="display:inline-block;background:var(--dark);color:var(--gold);padding:0 44px;height:44px;line-height:44px;font-size:9px;letter-spacing:3.5px;text-transform:uppercase;font-weight:700;font-family:\'Montserrat\',sans-serif;border-radius:9999px;transition:all .3s">Get a Free Quote &rarr;</a>\n'
       '</section>\n')

MAIN = ('<main>\n<div class="page-header">\n  <div class="page-header-bg" id="ph-bg"></div>\n  <div class="page-header-ov"></div>\n  <div class="page-header-inner">\n'
        '    <div class="page-eyebrow rev">Red Agave Landscape &nbsp;&middot;&nbsp; Austin, TX</div>\n'
        '    <h1 class="page-title rev">Custom Pergola Builder <span class="slim-gold">Austin TX</span></h1>\n  </div>\n</div>\n\n' +
        SEC + FAQ_HTML + SRC_HTML + CTA + "</main>")

CSS = ('<style id="pg2-css">.pg-sec{padding:76px 60px}.pg-sec[id]{scroll-margin-top:84px}.pg-tocsec{padding-top:44px;padding-bottom:44px}'
       '.pg-toc{display:flex;flex-wrap:wrap;gap:8px;max-width:1000px}.pg-toc a{font-size:10px;letter-spacing:1.5px;text-transform:uppercase;color:var(--gold);border:1px solid rgba(201,168,76,.22);padding:9px 15px;border-radius:9999px;transition:all .3s}'
       '.pg-toc a:hover{background:var(--gold);color:var(--dark)}'
       '.content-body ul{margin:0 0 24px 20px}.content-body li{margin-bottom:10px;padding-left:4px}.content-body li::marker{color:var(--gold)}'
       '.pg-tw{overflow-x:auto;margin:8px 0 28px}.pg-t{width:100%;border-collapse:collapse;font-size:13px;line-height:1.7;letter-spacing:.2px}'
       '.pg-t th{text-align:left;padding:12px 16px;border:1px solid rgba(201,168,76,.18);font-family:\'Bebas Neue\',Impact,sans-serif;font-size:17px;font-weight:400;letter-spacing:1px;color:var(--gold);background:rgba(201,168,76,.06)}'
       '.pg-t td{padding:11px 16px;border:1px solid rgba(201,168,76,.12);vertical-align:top;color:rgba(240,234,214,.62)}.pg-t td:first-child{color:var(--cream)}'
       '.pg-fig{margin:8px 0 28px;max-width:820px}.pg-figs{display:grid;gap:8px}.pg-f2{grid-template-columns:1fr 1fr}.pg-figs img{width:100%;height:auto;display:block}.pg-f2 img{height:100%;object-fit:cover;aspect-ratio:3/4}'
       '.pg-fig-sq{max-width:640px}.pg-fig figcaption{font-size:12px;line-height:1.7;color:var(--cream60);margin-top:10px;letter-spacing:.3px}'
       '.pg-cg{display:grid;grid-template-columns:1fr 1fr;gap:24px 14px;max-width:820px;margin:8px 0 28px}.pg-cf{margin:0}.pg-cf-wide{grid-column:1/-1}.pg-cf img{width:100%;height:auto;display:block}'
       '.pg-cf figcaption{font-size:13px;line-height:1.7;color:rgba(240,234,214,.78);margin-top:10px;letter-spacing:.3px}.pg-cf figcaption strong{color:var(--cream);font-weight:600}'
       '.content-body sup{font-size:.7em}.pg-sec .features-grid{margin-top:20px}.pg-sec .cross-links{margin:8px 0 28px;gap:8px}.pg-sec .cross-link{padding:9px 16px;letter-spacing:1.5px}'
       '.pg-sec .faq-list{margin-top:20px}.faq-a a{color:var(--gold);border-bottom:1px solid rgba(201,168,76,.3)}'
       '@media(max-width:768px){.pg-cg{grid-template-columns:1fr}.pg-sec{padding:52px 24px}.pg-tocsec{padding-top:32px;padding-bottom:32px}.pg-t{font-size:12px}.pg-t th{font-size:15px;padding:9px 9px}.pg-t td{padding:9px 9px}.pg-toc a{font-size:9px;padding:8px 12px}}</style>')

# ---------------------------------------------------------------- write
s = open(PAGE, encoding="utf-8").read()
e = lambda x: html.escape(x, quote=True)
lines = s.split("\n")


def setline(prefix, new):
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    lines[hits[0]] = new


AREAS = ["Austin"] + [n for _, n in LOC if n != "Buda and Kyle"] + ["Buda", "Kyle"]
service = {"@context": "https://schema.org", "@type": "Service", "name": "Custom Pergola Builder, Austin, TX", "serviceType": "Pergola design and construction", "url": URL,
           "image": "https://www.redagaveatx.com/images/projects/hopeland/IMG_9566-1200.webp",
           "description": "Custom pergola design and build in Austin, TX: welded steel frames, steel with cedar rafters, Western red cedar, IPE, and aluminum louvered pergolas from Umbra Solace and 4K. Free on-site consultation, CAD plan included.",
           "provider": {"@type": "HomeAndConstructionBusiness", "@id": "https://www.redagaveatx.com/#business", "name": "Red Agave Landscape", "url": "https://www.redagaveatx.com", "telephone": "+15126957566",
                        "address": {"@type": "PostalAddress", "streetAddress": "820 Indian Tree Trail", "addressLocality": "Austin", "addressRegion": "TX", "postalCode": "78748", "addressCountry": "US"}},
           "areaServed": [{"@type": "City", "name": a} for a in AREAS],
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Pergolas", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in (
               "Welded steel pergolas", "Steel pergolas with cedar rafters", "Cedar and IPE pergolas", "Attached pergolas", "Freestanding pergolas",
               "Louvered aluminum pergolas (Umbra Solace, 4K)", "Pergola rebuilds", "Screened rooms on a steel pergola frame")]}}
webpage = {"@context": "https://schema.org", "@type": "WebPage", "@id": URL, "url": URL, "name": TITLE, "dateModified": DATE, "about": {"@id": "https://www.redagaveatx.com/#business"},
           "primaryImageOfPage": {"@type": "ImageObject", "url": "https://www.redagaveatx.com/images/services/pergolas/parts-of-a-pergola-diagram.webp", "caption": "The parts of a pergola: footing, post, beam, rafters, slats, floor"}}
faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQS]}

setline("<title>", f"<title>{e(TITLE)}</title>")
setline('<meta name="description"', f'<meta name="description" content="{e(DESC)}">')
setline('<meta property="og:title"', f'<meta property="og:title" content="{e(TITLE)} | Red Agave">')
setline('<meta property="og:description"', f'<meta property="og:description" content="{e(DESC)}">')
setline('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "Service"', '<script type="application/ld+json">' + json.dumps(service, ensure_ascii=False) + "</script>")
setline('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "WebPage"', '<script type="application/ld+json">' + json.dumps(webpage, ensure_ascii=False) + "</script>")
setline('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage"', '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + "</script>")
s = "\n".join(lines)
s = re.sub(r'<style id="pg2-css">.*?</style>\n?', "", s, flags=re.S)
s = s.replace("</head>", CSS + "\n</head>", 1)
a, b = s.index("<main>"), s.index("</main>") + len("</main>")
s = s[:a] + MAIN + s[b:]
open(PAGE, "w", encoding="utf-8").write(s)

# ---------------------------------------------------------------- checks
txt = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", MAIN, flags=re.S)))
words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’/-]*", txt))
print("title", len(TITLE), "| desc", len(DESC), "| words", words, "| h1", len(re.findall(r"<h1", s)), "| h2", len(re.findall(r"<h2", MAIN)),
      "| faqs", len(FAQS), "| imgs", MAIN.count("<img"), "| tables", MAIN.count("<table"), "| bytes", len(s.encode()))
visible = re.sub(r'(?:href|src)="[^"]*"', "", MAIN)
BANNED = ["bare steel", "raw steel", "—", "&mdash;", " may ", " might ", "not sure", "uncertain", "we think", "probably", "it depends", "subcontract",
          "design fee", "$", "Corten", "Allison", "5.0 star", "irrigation", "sprinkler", "chemical free", "pavers", "never subcontract", "Southern Love", "512 Luxury"]
hits = [w for w in BANNED if w.lower() in visible.lower()]
print("banned hits:", hits)
assert not hits, hits
miss = []
for h in re.findall(r'(?:href|src)="([^"#]+)(?:#[^"]*)?"', MAIN):
    if h.startswith(("http", "sms:", "tel:", "mailto:")):
        continue
    p = os.path.normpath(os.path.join(ROOT, "services", h))
    if not (os.path.exists(p) or os.path.exists(p + ".html")):
        miss.append(h)
print("missing link/image targets:", miss)
assert not miss, miss
ids = re.findall(r'<section[^>]* id="([^"]+)"', MAIN)
bad_toc = [a for a, _ in TOC if a not in ids]
print("toc anchors missing:", bad_toc)
assert not bad_toc
for d in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
    json.loads(d)
assert len(TITLE) <= 60 and 120 <= len(DESC) <= 155, ("title/desc length", len(TITLE), len(DESC))
assert len(re.findall(r"<h1", s)) == 1
print("json-ld ok")
