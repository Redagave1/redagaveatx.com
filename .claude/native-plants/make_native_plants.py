#!/usr/bin/env python3
"""Builds blog/native-plants-austin-landscaping.html.

    python3.14 make_native_plants.py <site root>

Inputs (all in this folder):
  template_original.html   the page as it was on 2026-12-21 (head, nav, footer, scripts are reused)
  plants.py                the plant list (name, scientific name, group)
  facts.json               facts pulled from the Lady Bird Johnson Wildflower Center database by fetch_facts.py
Edit this script, plants.py or the text below, not the generated HTML.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
from plants import GROUPS, PLANTS  # noqa: E402

FACTS = json.load(open(os.path.join(HERE, "facts.json")))
TEMPLATE = open(os.path.join(HERE, "template_original.html"), encoding="utf-8").read()
OUT = os.path.join(ROOT, "blog", "native-plants-austin-landscaping.html")
TODAY = "2026-12-21"
URL = "https://www.redagaveatx.com/blog/native-plants-austin-landscaping"

esc = html.escape

STATES = {"AL": "Alabama", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware",
          "DC": "Washington DC", "FL": "Florida", "GA": "Georgia", "IA": "Iowa", "ID": "Idaho", "IL": "Illinois", "IN": "Indiana", "KS": "Kansas",
          "KY": "Kentucky", "LA": "Louisiana", "MA": "Massachusetts", "MD": "Maryland", "ME": "Maine", "MI": "Michigan", "MN": "Minnesota",
          "MO": "Missouri", "MS": "Mississippi", "MT": "Montana", "NC": "North Carolina", "ND": "North Dakota", "NE": "Nebraska", "NH": "New Hampshire",
          "NJ": "New Jersey", "NM": "New Mexico", "NV": "Nevada", "NY": "New York", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
          "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VA": "Virginia",
          "VT": "Vermont", "WA": "Washington", "WI": "Wisconsin", "WV": "West Virginia", "WY": "Wyoming"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
JUNK = ["Bloom Information", "Distribution", "Growing Conditions", "Benefit", "Propagation", "Find Seed", "Mr. Smarty", "From the National",
        "Butterflies and Moths", "Value to Beneficial", "This information was provided", "Interesting Foliage", "Warning", "Use Wildlife",
        "Use Ornamental", "Use Other", "Deer Resistant", "Soil pH", "Conditions Comments"]
# The Wildflower Center database lists live oak as deciduous, which is wrong for Austin; we use Texas live oak (Quercus fusiformis),
# which the database lists as semi-evergreen. Anything overridden here is checked by hand.
LEAF_OVERRIDE = {}

# Plants Red Agave has a full guide for on this site.
OUR_POSTS = {"gulf-muhly": "gulf-muhly-austin-tx", "texas-tuberose": "texas-tuberose-austin-tx", "artichoke-agave": "artichoke-agave-austin-tx",
             "giant-hesperaloe": "giant-hesperaloe-austin-tx", "pink-fairy-duster": "pink-fairy-duster-austin-tx"}


def clean(v):
    if not v:
        return ""
    cut = len(v)
    for j in JUNK:
        i = v.find(" " + j)
        if i != -1:
            cut = min(cut, i)
    return v[:cut].strip(" .,;")


def toks(v):
    return [t.strip() for t in clean(v).split(",") if t.strip()]


def first_sentence(v, limit=110):
    v = clean(v)
    m = re.match(r"(.+?[.!?])(\s|$)", v)
    s = m.group(1) if m else v
    s = s.strip()
    return s if len(s) <= limit else s[: limit - 1].rsplit(" ", 1)[0] + "…"


def months_text(v):
    ms = [m for m in toks(v) if m in MONTHS]
    if not ms:
        return ""
    idx = sorted({MONTHS.index(m) for m in ms})
    if len(idx) == 12:
        return "year-round"
    # split into runs of consecutive months, joining a run that wraps from December to January
    runs, cur = [], [idx[0]]
    for i in idx[1:]:
        if i == cur[-1] + 1:
            cur.append(i)
        else:
            runs.append(cur)
            cur = [i]
    runs.append(cur)
    if len(runs) > 1 and runs[0][0] == 0 and runs[-1][-1] == 11:
        runs[0] = runs.pop() + runs[0]
    parts = [MONTHS[r[0]] if len(r) == 1 else f"{MONTHS[r[0]]} to {MONTHS[r[-1]]}" for r in runs]
    return ", ".join(parts)


def lower_first(s):
    return s[:1].lower() + s[1:] if s else s


def light_text(f):
    t = toks(f.get("Light Requirement", ""))
    t = [x.lower() for x in t]
    return ", ".join(t) if t else ""


def water_text(f):
    t = [x.lower() for x in toks(f.get("Water Use", ""))]
    return " to ".join(t) if t else ""


def deer(f):
    m = re.match(r"(High|Moderate|Low|Minimal|None|No)\b", f.get("Deer Resistant", "") or "")
    return m.group(1) if m else ""


def leaf(key, f):
    if key in LEAF_OVERRIDE:
        return LEAF_OVERRIDE[key]
    t = toks(f.get("Leaf Retention", ""))
    return " or ".join(x.lower() for x in t) if t else ""


def usa(f):
    return [x for x in toks(f.get("USA", "")) if x in STATES]


def native_range(f):
    nd = clean(f.get("Native Distribution", ""))
    nd = re.sub(r"^Native\s+(to\s+)?", "", nd).strip()
    nd = re.sub(r"\bTX\b", "Texas", nd)
    # database text with shorthand like "s. Trans-Pecos" or "LA to TX & Mex." is skipped in favour of the state list
    if nd.startswith("Endemic"):
        return nd.rstrip(".") + "."
    if nd and len(nd) <= 180 and not re.search(r"\b[nsewc]\.\s|\bMex\b|\bn\.e\.|\bw\.|\b[A-Z]{2}\b", nd):
        nd = re.sub(r"^(An|A)\s+area", lambda m: m.group(0).lower(), nd)
        return "Native range: " + (nd if nd.startswith(("an area", "a area")) else nd).rstrip(".") + "."
    st = usa(f)
    if st == ["TX"]:
        return "Native range: Texas is the only U.S. state."
    if 1 < len(st) <= 6:
        return "Native range: " + and_list(STATES[s] for s in st) + "."
    if st:
        return f"Native range: {len(st)} states, including Texas."
    return ""


def wildlife(f):
    w = (f.get("Use Wildlife", "") or "") + " " + (f.get("Deer Resistant", "") or "")[:0]
    out = []
    if re.search(r"hummingbird", w, re.I):
        out.append("hummingbirds")
    if re.search(r"butterfl|caterpillar|larva", w, re.I):
        out.append("butterflies")
    if re.search(r"\bbees?\b|pollinat", w, re.I):
        out.append("bees")
    if re.search(r"\bbirds?\b|songbird|acorn", w, re.I) and "hummingbirds" not in out:
        out.append("birds")
    return out[:3]


def notes(key, f):
    n = []
    lt = leaf(key, f)
    if lt:
        n.append(lt.capitalize())
    d = deer(f)
    if d in ("High", "Moderate", "Low", "Minimal"):
        n.append(f"Deer resistance {d.lower()}")
    elif d in ("No", "None"):
        n.append("Deer browse it")
    if clean(f.get("CaCO3 Tolerance", "")).lower().startswith("high"):
        n.append("Tolerates limestone soil well")
    if clean(f.get("Autumn Foliage", "")).lower() == "yes":
        n.append("Fall color")
    wl = wildlife(f)
    if wl:
        n.append("Draws " + ", ".join(wl))
    if re.search(r"toxic|poison", f.get("Warning", "") or "", re.I):
        n.append("Toxic if eaten")
    return n


# ---------------------------------------------------------------- photos
def image_dims(rel):
    from PIL import Image
    with Image.open(os.path.join(ROOT, rel)) as im:
        return im.size


def fig(rel, alt, caption, link=None):
    w, h = image_dims(rel)
    cap = esc(caption)
    if link:
        cap = f'{cap} <a href="{link[0]}">{esc(link[1])}</a>'
    return (f'<figure class="ng-fig"><img src="/{rel}" width="{w}" height="{h}" alt="{esc(alt)}" loading="lazy" decoding="async">'
            f'<figcaption>{cap}</figcaption></figure>')


PHOTOS = {
    "gulf-muhly": ("images/plants/gulf-muhly/gulf-muhly-clumps-drift-800.webp",
                   "Several clumps of gulf muhly, Muhlenbergia capillaris, in bloom at a nursery, with green mounds of wiry leaves below and pink flower heads running together",
                   "Gulf muhly in bloom.", ("/blog/gulf-muhly-austin-tx", "Our gulf muhly guide")),
    "texas-tuberose": ("images/plants/texas-tuberose/texas-tuberose-boulder-800.webp",
                       "Texas tuberose growing beside a limestone boulder in tan gravel in South Austin",
                       "Texas tuberose beside a limestone boulder.", ("/blog/texas-tuberose-austin-tx", "Our Texas tuberose guide")),
    "artichoke": ("images/plants/artichoke-agave/artichoke-agave-gravel-terrace-800.webp",
                  "Artichoke agaves and Texas tuberose in tan gravel with two limestone boulders on a front-yard terrace in South Austin",
                  "Artichoke agave and Texas tuberose in gravel.", ("/blog/artichoke-agave-austin-tx", "Our artichoke agave guide")),
    "yucca-rostrata": ("images/plants/yucca-rostrata/yucca-rostrata-crown-800.webp",
                       "Round Yucca rostrata crown of narrow blue-green leaves on a steel terrace in South Austin",
                       "Yucca rostrata, native to Texas, on a steel terrace.", ("/blog/yucca-rostrata-austin-tx", "Our beaked yucca guide")),
    "hesperaloe": ("images/plants/giant-hesperaloe/giant-hesperaloe-turf-square-800.webp",
                   "Giant hesperaloe beside a steel-framed square of synthetic turf in South Austin",
                   "Giant hesperaloe beside a steel-framed square of turf.", ("/blog/giant-hesperaloe-austin-tx", "Our giant hesperaloe guide")),
    "magnolia": ("images/plants/native-guide/southern-magnolia-nursery-800.webp",
                 "Three potted southern magnolias trained as tall narrow columns at a nursery, glossy green leaves with rust-brown undersides",
                 "Southern magnolia trained as narrow columns, at a nursery.", None),
    "brodie": ("images/plants/native-guide/brodie-juniper-nursery-800.webp",
               "Four tall columnar Brodie junipers in black nursery pots",
               "Brodie, a narrow cultivar of eastern red cedar, at a nursery.", None),
}

# plants from elsewhere: (key, name, scientific, photo, origin line, note, our post)
ADAPTED = [
    ("chilean-mesquite", "Chilean mesquite", "Prosopis chilensis",
     ("images/plants/chilean-mesquite/01-chilean-mesquite-canopy-sun-800.webp", "Looking up through the canopy of a Chilean mesquite with the morning sun breaking through the fern-like leaves and blue sky behind, South Austin TX"),
     "A South American tree.",
     "It grows faster and has finer leaves than the native honey mesquite, which takes far more cold. We wrote up the trade in full, with the freeze results.",
     "chilean-mesquite-austin-tx"),
    ("arroyo-sweetwood", "Arroyo sweetwood", "Myrospermum sousanum",
     ("images/plants/arroyo-sweetwood/arroyo-sweetwood-branch-800.webp", "Drooping arroyo sweetwood branch with olive-green leaflets lit from behind in far South Austin"),
     "Native to northeastern Mexico.",
     "A fast-growing small tree with vanilla-scented white flowers. The City of Austin lists it in its Grow Green guide to native and adapted plants for Central Texas.",
     "arroyo-sweetwood-austin-tx"),
    ("red-fairy-duster", "Red fairy duster", "Calliandra californica",
     ("images/plants/red-fairy-duster/red-fairy-duster-blooms-800.webp", "Red starburst blooms of a red fairy duster above fine green leaves in a steel planter in Circle C, Austin"),
     "A desert shrub from Baja California.",
     "Red starburst flowers on fine leaves, grown here in a steel planter. The pink fairy duster in the shrub table above is the Texas native.",
     "red-fairy-duster-austin-tx"),
    ("dioon", "Dioon", "Dioon edule",
     ("images/plants/dioon/dioon-courtyard-800.webp", "Dioon cycads growing in a shaded gravel courtyard with tree trunks in East Austin"),
     "A cycad native to eastern Mexico, per the Missouri Botanical Garden.",
     "A slow-growing evergreen cycad. Our guide compares it with sago palm and says which one takes an Austin winter.",
     "dioon-vs-sago-palm-austin-tx"),
    ("brahea-nitida", "Brahea nitida", "Brahea calcarea (sold as Brahea nitida)",
     ("images/plants/brahea-nitida/01-brahea-nitida-backlit-fan-leaves-800.webp", "Fan leaves of a young Brahea nitida palm with the low sun behind them, the folded segments glowing yellow-green, South Austin TX"),
     "A fan palm from Mexico that grows on limestone.",
     "Smooth leaf stalks and a chalk-white underside to every fan, which suits Austin's alkaline soil.",
     "brahea-nitida-austin-tx"),
    ("windmill-palm", "Windmill palm", "Trachycarpus fortunei",
     ("images/plants/native-guide/windmill-palm-nursery-800.webp", "Windmill palm in a large nursery container with fan leaves on a fibrous trunk"),
     "Native to mountain forests in China.",
     "NC State Extension calls it one of the more cold-hardy palms and says a spot with some shade and shelter from strong wind helps it.",
     None),
    ("blue-med-fan-palm", "Blue Mediterranean fan palm", "Chamaerops humilis",
     ("images/plants/native-guide/blue-mediterranean-fan-palm-nursery-800.webp", "Blue Mediterranean fan palms in nursery pots with silver-blue fan leaves"),
     "Native to the Mediterranean coast of Europe and North Africa.",
     "A clumping palm that likes bright sun, needs well-drained soil, and withstands drought and heat once established, per NC State Extension.",
     None),
    ("silver-saw-palmetto", "Silver saw palmetto", "Serenoa repens",
     ("images/plants/native-guide/silver-saw-palmetto-nursery-800.webp", "Silver saw palmetto clumps in black nursery pots with silvery fan leaves"),
     "Native to the southeastern United States, from South Carolina through Florida to Mississippi.",
     "A clumping fan palm for full sun to part shade that, once established, is drought tolerant and flood resistant. For a Texas native palm, see dwarf palmetto in the small trees table.",
     None),
    ("century-plant", "Variegated century plant", "Agave americana",
     ("images/plants/native-guide/variegated-century-plant-nursery-800.webp", "Variegated century plant in a nursery pot, blue-green leaves with yellow margins"),
     "A rosette succulent that wants full sun and well-drained soil.",
     "It can reach 10 feet and takes 10 to 25 years to bloom; the main plant dies after flowering, but offsets appear at the base while it does.",
     None),
    ("japanese-maple", "Japanese maple", "Acer palmatum",
     ("images/plants/native-guide/japanese-maple-nursery-800.webp", "Light green Japanese maple with finely cut leaves in a nursery pot"),
     "Native to Korea and Japan.",
     "NC State Extension says to plant it in dappled shade in evenly moist, well-drained soil, sheltered from drying wind. In Austin that means a spot with afternoon shade and watering you plan for.",
     None),
    ("holly-fern", "Holly fern", "Cyrtomium falcatum",
     ("images/plants/native-guide/holly-fern-nursery-800.webp", "Holly fern with glossy dark green leaflets growing at a nursery"),
     "Native to eastern Asia.",
     "An evergreen fern for shade in moist, humus-rich soil that deer and rabbits seldom damage, per NC State Extension.",
     None),
]

OUR_GUIDES = [
    ("gulf-muhly-austin-tx", "Gulf muhly", "pink fall plumes, a Texas native grass"),
    ("texas-tuberose-austin-tx", "Texas tuberose", "a low Texas native with maroon-spotted leaves"),
    ("yucca-rostrata-austin-tx", "Yucca rostrata", "the beaked yucca of Big Bend"),
    ("artichoke-agave-austin-tx", "Artichoke agave", "a tight rosette for steel planters and gravel"),
    ("giant-hesperaloe-austin-tx", "Giant hesperaloe", "a thornless, upright evergreen"),
    ("whales-tongue-agave-austin-tx", "Whale's tongue agave", "3 to 4 feet tall, up to 6 feet wide, no pups"),
    ("firecracker-fern-austin-tx", "Firecracker fern", "red tubular flowers on trailing stems"),
    ("pink-fairy-duster-austin-tx", "Pink fairy duster", "a Texas native shrub for gravel and slopes"),
    ("red-fairy-duster-austin-tx", "Red fairy duster", "red starburst blooms, a Baja shrub"),
    ("arroyo-sweetwood-austin-tx", "Arroyo sweetwood", "a fast small tree with vanilla-scented flowers"),
    ("chilean-mesquite-austin-tx", "Chilean mesquite", "the fast shade tree with fern leaves"),
    ("dioon-vs-sago-palm-austin-tx", "Dioon and sago palm", "two cycads and which one takes an Austin winter"),
    ("brahea-nitida-austin-tx", "Brahea nitida", "the fan palm with no thorns"),
    ("sabal-uresana-blue-sonoran-palm-austin-tx", "Blue Sonoran palm", "our 10-year-old palm in South Austin"),
]


# ---------------------------------------------------------------- build the plant tables
entries = []  # (key, name, sci, group, facts)
for key, common, sci, group in PLANTS:
    f = FACTS.get(key)
    if not f or f.get("missing") or not f.get("code"):
        print("skipping (no facts):", key)
        continue
    if "TX" not in usa(f):
        print("skipping (not listed as Texas native):", key)
        continue
    entries.append((key, common, sci, group, f))

by_group = {g: [e for e in entries if e[3] == g] for g, _ in GROUPS}
name_of = {e[0]: e[1] for e in entries}


def row(e):
    key, common, sci, group, f = e
    size = first_sentence(f.get("Size Notes", ""), 90).rstrip(".")
    sw = " · ".join(x for x in [light_text(f).capitalize(), (water_text(f) + " water") if water_text(f) else ""] if x)
    bl = clean(f.get("Bloom Color", ""))
    bl = ", ".join(x.lower() for x in toks(f.get("Bloom Color", "")))
    bm = months_text(f.get("Bloom Time", ""))
    bloom = " ".join(x for x in [bl, bm] if x)
    nts = notes(key, f)
    rng = native_range(f)
    extra = ""
    if key in OUR_POSTS:
        extra = f' <a href="/blog/{OUR_POSTS[key]}">Our guide</a>'
    sci_html = f'<a class="ng-sci" href="{esc(f["url"])}" rel="noopener">{esc(sci)}</a>'
    return (f'<tr id="{key}"><th scope="row" data-label="Plant"><strong>{esc(common)}</strong>{sci_html}'
            f'<span class="ng-range">{esc(rng)}</span></th>'
            f'<td data-label="Grows to">{esc(size) if size else "—"}</td>'
            f'<td data-label="Sun and water">{esc(sw) if sw else "—"}</td>'
            f'<td data-label="Blooms">{esc(bloom) if bloom else "—"}</td>'
            f'<td data-label="Good to know">{(esc("; ".join(nts)) + extra) if nts else (extra.strip() or "—")}</td></tr>')


def table(group):
    rows = "".join(row(e) for e in by_group[group])
    return ('<div class="ng-tbl"><table><thead><tr><th scope="col">Plant</th><th scope="col">Grows to</th><th scope="col">Sun and water</th>'
            '<th scope="col">Blooms</th><th scope="col">Good to know</th></tr></thead><tbody>' + rows + "</tbody></table></div>")


def fig_row(*keys):
    return '<div class="ng-figs">' + "".join(fig(*PHOTOS[k]) for k in keys) + "</div>"


def link_list(keys, cap=14):
    shown = [k for k in keys if k in name_of][:cap]
    more = len([k for k in keys if k in name_of]) - len(shown)
    out = ", ".join(f'<a href="#{k}">{esc(name_of[k])}</a>' for k in shown)
    return out + (f" and {more} more in the tables" if more > 0 else "")


# ---------------------------------------------------------------- quick picks (computed from the facts)
def keys_where(pred, habits=None):
    out = []
    for key, common, sci, group, f in entries:
        if habits and not any(h in clean(f.get("Habit", "")) for h in habits):
            continue
        if pred(key, f):
            out.append(key)
    return out


def light_has(f, word):
    return word in toks(f.get("Light Requirement", ""))


sun_dry = keys_where(lambda k, f: light_has(f, "Sun") and toks(f.get("Water Use", "")) == ["Low"], habits=["Shrub"])
sun_dry_succ = keys_where(lambda k, f: light_has(f, "Sun") and toks(f.get("Water Use", "")) == ["Low"], habits=["Cactus", "Grass"])
shade = keys_where(lambda k, f: light_has(f, "Shade"))
deer_high = keys_where(lambda k, f: deer(f) == "High", habits=["Shrub", "Herb", "Grass", "Cactus", "Vine", "Subshrub"])
limestone = keys_where(lambda k, f: clean(f.get("CaCO3 Tolerance", "")).lower().startswith("high"))
hummers = keys_where(lambda k, f: "hummingbirds" in wildlife(f))
fall = keys_where(lambda k, f: clean(f.get("Autumn Foliage", "")).lower() == "yes")
evergreen_woody = keys_where(lambda k, f: leaf(k, f) in ("evergreen", "semi-evergreen", "evergreen or semi-evergreen"), habits=["Tree", "Shrub"])
big_trees = keys_where(lambda k, f: True, habits=["Tree"])

QUICK = [
    ("Full sun and very little water: shrubs", sun_dry),
    ("Full sun and very little water: grasses, yuccas, and agaves", sun_dry_succ),
    ("Some shade (the database lists shade among the light conditions)", shade),
    ("Deer resistance rated high (shrubs, flowers, grasses, vines)", deer_high),
    ("Rated high for tolerance of limestone soil", limestone),
    ("Hummingbirds", hummers),
    ("Fall color", fall),
    ("Evergreen or semi-evergreen trees and shrubs", evergreen_woody),
]
quick_rows = "".join(f'<tr><th scope="row" data-label="You need">{esc(t)}</th><td data-label="Try">{link_list(ks)}</td></tr>' for t, ks in QUICK if ks)
quick_table = ('<div class="ng-tbl ng-quick"><table><thead><tr><th scope="col">You need</th><th scope="col">Try</th></tr></thead><tbody>'
               + quick_rows + "</tbody></table></div>")

n_native = len(entries)
n_adapted = len(ADAPTED)


def names(keys, n=None):
    ks = keys if n is None else keys[:n]
    return [name_of[k] for k in ks]


def and_list(items):
    items = list(items)
    if len(items) <= 2:
        return " and ".join(items)
    return ", ".join(items[:-1]) + ", and " + items[-1]


# ---------------------------------------------------------------- page text
TOC = [("natives-intro", "How to read this guide"), ("quick-picks", "Quick picks")] + [(f"grp-{g}", t) for g, t in GROUPS] + \
      [("adapted", "Adapted plants"), ("hardscape", "Plants with steel and stone"), ("planting", "Planting and care"), ("more-guides", "Plant guides"), ("sources", "Sources"), ("faq", "FAQ")]
toc_html = '<nav class="ng-toc" aria-label="Sections of this guide">' + "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in TOC) + "</nav>"

PICKS_TREES = "Texas live oak, cedar elm, or Shumard oak"

intro = f'''<section class="sec" id="natives-intro"><span class="s-eye">Why Go Native</span><h2 class="s-title">Native Plants for Austin, Plant by Plant</h2>
<p class="content-body">This guide covers <strong>{n_native} plants native to Texas</strong> that grow well in Austin landscapes, and {n_adapted} adapted plants from other places that we also use. Every native has its size, sun, water, bloom time, and deer rating in one row, so you can compare them without opening ten other pages. The photos are ours, taken at nurseries and on jobs around Austin.</p>
<div class="ng-answer"><p class="content-body"><strong>What are the best native plants for Austin landscaping?</strong> For shade, plant {PICKS_TREES}. For a smaller tree, choose Texas redbud, Mexican plum, or Texas mountain laurel. For shrubs, choose cenizo, autumn sage, or agarito. For color, choose black-eyed Susan, mealy blue sage, winecup, or gayfeather. For grass, choose gulf muhly or little bluestem. For gravel and steel planters, choose red yucca, Texas sotol, or twistleaf yucca. Each is in the tables below with its size and needs.</p></div>
<p class="content-body"><strong>Texas native is not the same as Austin native.</strong> Texas covers piney woods, coastal prairie, and desert. Cenizo comes from South and West Texas, esperanza from south-central Texas and Mexico, and twistleaf yucca only from the Edwards Plateau, the limestone Hill Country west of Austin. Under each plant name you will see where it is native, taken from the Lady Bird Johnson Wildflower Center database. Austin sits where the Edwards Plateau meets the Blackland Prairie, so plants from the Hill Country tend to be happiest in rocky, alkaline soil.</p>
<p class="content-body">Red Agave designs and builds Austin landscapes around plants that suit the site, native or not, and sets them in steel planters, steel-edged beds, gravel, and stone. Use this page to shortlist plants, then <a href="/contact#bk-form">book a free consultation</a> and we will walk your yard with you.</p>
{toc_html}</section>'''

quick = f'''<section class="sec alt" id="quick-picks"><span class="s-eye">Quick Picks</span><h2 class="s-title">Which Native Plants Fit Your Yard?</h2>
<p class="content-body">These lists are built from the database ratings for each plant in the tables below, so a plant appears only if the database rates it that way. A missing plant is not a bad choice; many plants have no rating for a given trait.</p>
{quick_table}</section>'''

GROUP_TEXT = {
    "canopy": ("Shade and Canopy Trees", "Which Native Trees Give Shade in Austin?",
               "Shade trees take years to reach the sizes below, so the planting spot matters more than the pot size. Plant for the mature spread, away from the house, the pool, and buried lines. Live oaks and red oaks can get oak wilt, a fungal disease, so check the Texas A&amp;M Forest Service pruning guidance before cutting any oak. Texas live oak (<em>Quercus fusiformis</em>) is the live oak native to the Austin area; the coastal live oak (<em>Quercus virginiana</em>) is a different species that nurseries often sell under the same name."),
    "small-trees": ("Small Trees and Understory", "Which Small Native Trees Fit Courtyards and Patios?",
                    "Small trees fit beside patios, in courtyards, and under overhead lines. Check the mature height in the table before you choose the spot."),
    "shrubs": ("Shrubs", "Which Native Shrubs Handle Austin Sun and Rock?",
               "Shrubs carry a landscape through the year: screens, hedges, and flowering color. Most of the sun-loving ones below want fast drainage more than they want extra water."),
    "perennials": ("Perennials and Wildflowers", "Which Native Flowers Come Back Every Year?",
                   "These fill the spaces between shrubs and grasses. Some are short-lived or reseed, so the Duration is worth a look in the database entry linked from each scientific name."),
    "grasses": ("Grasses", "Which Native Grasses Work in a Designed Yard?",
                "Native grasses add movement and a second season of color in fall. Most are cut back once a year in late winter, before new growth starts."),
    "succulents": ("Agaves, Yuccas, and Desert Plants", "Which Native Succulents and Desert Plants Suit Gravel and Steel?",
                   "These sit well against steel and stone and want fast drainage above all."),
    "vines": ("Vines", "Which Native Vines Climb a Trellis or Fence?",
              "A vine needs a structure to climb: a steel trellis, a fence, or a wire. Plan the support first, then the plant."),
}

group_sections = []
alt = False
for g, title in GROUPS:
    if not by_group[g]:
        continue
    eye, h2, para = GROUP_TEXT[g]
    extra = ""
    if g == "small-trees":
        extra = fig_row("magnolia", "brodie")
        extra += '<p class="content-body">The two photos above show cultivars of natives. Southern magnolia (<em>Magnolia grandiflora</em>) is native to East Texas, and nurseries sell narrow, columnar forms for tight spaces. Brodie is a narrow cultivar of eastern red cedar, which is a Texas native too.</p>'
    elif g == "perennials":
        extra = fig_row("texas-tuberose")
    elif g == "grasses":
        extra = fig_row("gulf-muhly")
    elif g == "succulents":
        extra = fig_row("yucca-rostrata", "artichoke", "hesperaloe")
        extra += '<p class="content-body">Yucca rostrata, shown first, is a Texas native too: NC State Extension lists it as native to Texas and adjacent northeastern Mexico. It is not in the table only because the Wildflower Center database has no page for it.</p>'
    cls = "sec alt" if alt else "sec"
    alt = not alt
    group_sections.append(f'<section class="{cls}" id="grp-{g}"><span class="s-eye">{esc(eye)}</span><h2 class="s-title">{esc(h2)}</h2>'
                          f'<p class="content-body">{para}</p>{table(g)}{extra}</section>')

adapted_cards = []
for key, name, sci, (img, alt_txt), origin, note, post in ADAPTED:
    w, h = image_dims(img)
    link = f' <a href="/blog/{post}">Read our guide</a>' if post else ""
    adapted_cards.append(
        f'<div class="ng-card"><img src="/{img}" width="{w}" height="{h}" alt="{esc(alt_txt)}" loading="lazy" decoding="async">'
        f'<div class="ng-card-body"><span class="ng-tag adapt">Adapted</span><h3>{esc(name)}</h3><span class="ng-sci-plain">{esc(sci)}</span>'
        f'<p class="ng-origin">{esc(origin)}</p><p>{esc(note)}{link}</p></div></div>')

adapted = f'''<section class="sec alt" id="adapted"><span class="s-eye">Adapted Plants</span><h2 class="s-title">Which Plants From Elsewhere Also Work in Austin?</h2>
<p class="content-body">Not every plant we use is a Texas native, and a good design does not need to be all native. These {n_adapted} are plants we have stood in front of at nurseries or planted on jobs. Each card says where the plant comes from, so you know what you are buying. Several are a reasonable stand-in when the native version is hard to find or does not fit the spot.</p>
<div class="ng-cards">{"".join(adapted_cards)}</div></section>'''

hardscape = '''<section class="sec" id="hardscape"><span class="s-eye">Design</span><h2 class="s-title">How Do You Plant Natives Next to Steel, Concrete, and Stone?</h2>
<p class="content-body">Plants that want fast drainage and full sun fit the hard edges we build: black steel planters, steel-edged beds, gravel terraces, and limestone boulders. The structure holds the shape of the yard through winter, when many natives are bare or cut back, and the plants soften it the rest of the year.</p>
<p class="content-body"><strong>Give each plant the size it will be.</strong> The Grows to column is the mature size. A cenizo set 3 feet from a steel edge will outgrow its bed, and a live oak set close to a patio will outgrow the space. Draw the plan at mature size before anything goes in the ground.</p>
<p class="content-body"><strong>Match the soil to the plant.</strong> Austin soil is shallow, rocky, and alkaline over limestone. Plants from the Hill Country and other rocky ground do best in soil like that. For clay or caliche that holds water, build the bed up or put the plant in a planter. Our guides to <a href="/blog/caliche-soil-preparation-austin-tx">caliche</a> and the <a href="/blog/alkaline-soil-fix-austin-tx">alkaline soil fix</a> cover the soil side, and the <a href="/blog/how-to-xeriscape-austin-tx">xeriscape how-to</a> covers layout.</p>
<p class="content-body">If you want a plan drawn at scale with plants chosen for your light, drainage, and view, see our <a href="/services/xeriscape-austin-tx">xeriscape</a> and <a href="/services/custom-planters-austin-tx">custom planter</a> work.</p></section>'''

planting = '''<section class="sec alt" id="planting"><span class="s-eye">Planting and Care</span><h2 class="s-title">When and How Do You Plant Natives in Austin?</h2>
<p class="content-body"><strong>Plant in fall if you can.</strong> September through November gives roots the cool months to settle before summer. Spring is second best. Summer planting works only if you commit to watering on a schedule.</p>
<p class="content-body"><strong>Water through the first growing season, then taper.</strong> A native is drought tolerant once its roots are out in the surrounding soil, not on day one. In the second year, most of the plants in the tables need far less than in the first.</p>
<p class="content-body"><strong>Mulch, and keep it off the trunk.</strong> A 2 to 3 inch layer of wood chips keeps the soil cooler and slows weeds. Keep it pulled back from the trunk or crown of every plant so the base stays dry.</p>
<p class="content-body"><strong>Skip routine fertilizer.</strong> Most of the plants in these tables do not need it. Plant in the existing soil, add compost sparingly, and feed only if a soil test or a clear symptom calls for it.</p></section>'''

more_guides = '<section class="sec" id="more-guides"><span class="s-eye">Plant Guides</span><h2 class="s-title">Which Plants Do We Have Full Guides For?</h2><p class="content-body">Each guide has our own photos, the plant\'s size and cold limit, and how it behaves in Austin.</p><ul class="ng-links">' + "".join(
    f'<li><a href="/blog/{slug}">{esc(n)}</a> <span>{esc(d)}</span></li>' for slug, n, d in OUR_GUIDES) + \
    '</ul><p class="content-body">For a shorter list of 25 natives with a quick reference chart, see <a href="/blog/best-native-plants-austin-tx">Best Native Plants for Austin, TX Landscaping</a>.</p></section>'

sources = '''<section class="sec alt" id="sources"><span class="s-eye">Sources</span><h2 class="s-title">Where Do the Plant Facts Come From?</h2>
<p class="content-body">Size, sun, water, bloom, and deer ratings for every native in the tables come from the <a href="https://www.wildflower.org/plants/" rel="noopener">Lady Bird Johnson Wildflower Center Native Plants Database</a> at the University of Texas at Austin; the scientific name in each row links to that plant's page. Facts about the adapted plants come from the <a href="https://plants.ces.ncsu.edu/" rel="noopener">NC State Extension Gardener Plant Toolbox</a>, the Missouri Botanical Garden, and our own plant guides. Last checked December 2026. The Wildflower Center database lists live oak as deciduous; we list Texas live oak, which it marks semi-evergreen, because that is what we see on Austin jobs.</p></section>'''

# ---------------------------------------------------------------- FAQ (answers built from the data)
def keynames(keys, n):
    return and_list(names(keys, n))


faq = [
    ("What are the best native plants for Austin landscaping?",
     f"For shade, plant Texas live oak, cedar elm, or Shumard oak. For a smaller tree, choose Texas redbud, Mexican plum, or Texas mountain laurel. For shrubs, choose cenizo, autumn sage, or agarito. For color, choose black-eyed Susan, mealy blue sage, winecup, or gayfeather. For grass, choose gulf muhly or little bluestem. For gravel and steel planters, choose red yucca, Texas sotol, or twistleaf yucca."),
    ("Is a plant that is native to Texas always native to Austin?",
     "No. Texas runs from piney woods to desert. Cenizo is from South and West Texas, esperanza from south-central Texas and Mexico, and twistleaf yucca only from the Edwards Plateau. Austin sits where the Edwards Plateau meets the Blackland Prairie, so plants from the Hill Country and Central Texas suit local soil best. Each row in the tables shows where the plant is native."),
    ("Which native plants handle Austin's alkaline soil?",
     (f"The Wildflower Center database rates {keynames(limestone, 8)} as highly tolerant of limestone (calcium carbonate) soil. " if limestone else "") +
     "It rates tolerance for only some plants, so a plant with no rating can still do well. Texas live oak grows wild on limestone and loam in the Hill Country, and Texas oak is listed for limestone ridges and slopes."),
    ("Which native plants do deer leave alone?",
     f"The database rates deer resistance high for {keynames(deer_high, 10)}, among others. No plant is deer-proof, and hungry deer will sample almost anything, but the high-rated plants are the ones they usually skip."),
    ("Which native plants like shade?",
     (f"The database lists shade among the light conditions for {keynames(shade, 8)}. " if shade else "") +
     "Most of the sun-loving plants in the tables flower less and lean in shade, so match the plant to the light before you buy."),
    ("When should I plant natives in Austin?",
     "Fall, from September through November, is best because the roots settle in before summer. Spring is second best. Avoid summer planting unless you will water on a schedule."),
    ("Do native plants need water and fertilizer?",
     "They need regular water through the first growing season so roots can spread, then far less after that. Most do not need routine fertilizer; feed only if a soil test or a clear symptom calls for it."),
    ("Are agaves and yuccas native to Austin?",
     "Some are. Red yucca, Texas sotol, twistleaf yucca, and yucca rostrata are native to Texas, and so are giant hesperaloe and artichoke agave, in the southern and western parts of the state. Many other agaves sold in Austin nurseries are not, so check a plant's native range before you assume. All of them need fast drainage."),
    ("Can I use native plants with concrete, steel, and stone?",
     "Yes. Plants that like full sun and fast drainage, such as red yucca, cenizo, Texas sotol, and gulf muhly, fit steel planters, steel-edged beds, gravel, and limestone boulders. Plan the bed at the plants' mature size so they do not outgrow the edges."),
    ("Will native plants attract pollinators and wildlife?",
     f"Yes. The database lists hummingbirds as visitors to {keynames(hummers, 6)}, among others. Oaks, cedar elm, and pecan feed and shelter birds and small mammals, and flowering natives feed bees and butterflies."),
]
faq_html = "".join(f'<div class="faq-item"><div class="faq-q">{esc(q)}</div><div class="faq-a">{esc(a)}</div></div>' for q, a in faq)
faq_section = f'<section class="sec" id="faq"><span class="s-eye">FAQs</span><h2 class="s-title">Native Plants Answered</h2>{faq_html}</section>'

cta = '''<div class="cta-section"><h3 class="s-title">Ready to Design With Natives?</h3><p class="content-body" style="margin-bottom:32px">Tell us about your yard. We offer a free consultation, a CAD plan, and an itemized written quote, and we build everything with our own crew.</p><a class="cta-button" href="/contact#bk-form">Book a Free Consultation</a></div>'''

BODY = intro + quick + "\n".join(group_sections) + adapted + hardscape + planting + more_guides + sources + faq_section + cta

# companion article on Austin Backyard Guide (published the same day, in different words and structure)
ABG = ('<div class="abg-note" style="max-width:1440px;margin:0 auto;padding:0 60px 48px;font-size:13px;line-height:1.7;color:rgba(240,234,214,0.75)">'
       'Also covered on Austin Backyard Guide: <a href="https://austinbackyardguide.com/native-plants-by-yard-condition/" rel="noopener" '
       'style="color:var(--gold);text-decoration:none">Choosing Native Plants for an Austin Yard: Start With the Spot, Then the Plant</a>.</div>')
BODY += "\n" + ABG

# ---------------------------------------------------------------- CSS
CSS = '''
section[id],tr[id]{scroll-margin-top:96px}
.ng-answer{border-left:3px solid var(--gold);background:rgba(201,168,76,.08);padding:18px 24px;margin:0 0 28px}
.ng-answer .content-body{margin:0;color:rgba(240,234,214,.88)}
.ng-toc{display:flex;flex-wrap:wrap;gap:10px;margin:28px 0 0}
.ng-toc a{font-size:12px;letter-spacing:1px;padding:8px 14px;border:1px solid rgba(201,168,76,.35);border-radius:20px;color:rgba(240,234,214,.85)}
.ng-toc a:hover{border-color:var(--gold);color:var(--gold)}
.ng-tbl{margin:8px 0 36px}
.ng-tbl table{width:100%;border-collapse:collapse;font-size:14px;line-height:1.55}
.ng-tbl th,.ng-tbl td{text-align:left;vertical-align:top;padding:14px 14px 14px 0;border-bottom:1px solid rgba(201,168,76,.15);color:rgba(240,234,214,.85)}
.ng-tbl thead th{font-size:10px;letter-spacing:3px;text-transform:uppercase;color:var(--gold);font-weight:600;border-bottom:1px solid rgba(201,168,76,.4)}
.ng-tbl tbody th{font-weight:400;min-width:190px}
.ng-tbl tbody th strong{display:block;font-family:'Bebas Neue',Impact,sans-serif;font-size:21px;letter-spacing:1px;color:var(--gold);font-weight:400;line-height:1.2}
.ng-sci,.ng-sci-plain{display:block;font-style:italic;font-size:13px;color:rgba(240,234,214,.85)}
a.ng-sci:hover{color:var(--gold)}
.ng-range{display:block;font-size:12px;color:rgba(240,234,214,.78);margin-top:4px}
.ng-tbl td a{color:var(--gold);white-space:nowrap}
.ng-quick th{min-width:240px}
.ng-quick td a{color:var(--gold);white-space:nowrap;margin-right:2px}
.ng-figs{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,340px));gap:20px;margin:8px 0 28px;align-items:start}
.ng-fig{margin:0}
.ng-fig img{width:100%;height:auto;aspect-ratio:auto;object-fit:cover;border-radius:4px}
.ng-fig figcaption{font-size:12px;line-height:1.5;color:rgba(240,234,214,.8);margin-top:8px}
.ng-fig figcaption a{color:var(--gold)}
.ng-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px;margin-top:12px}
.ng-card{background:rgba(201,168,76,.06);border:1px solid rgba(201,168,76,.2);border-radius:4px;overflow:hidden}
.ng-card img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}
.ng-card-body{padding:22px 24px 26px}
.ng-card h3{font-family:'Bebas Neue',Impact,sans-serif;font-size:24px;letter-spacing:1px;font-weight:400;color:var(--gold);margin:10px 0 2px}
.ng-card p{font-size:14px;line-height:1.65;color:rgba(240,234,214,.85);margin-top:10px}
.ng-card a{color:var(--gold)}
.ng-origin{color:var(--cream)!important;font-weight:600}
.ng-tag{display:inline-block;font-size:11px;letter-spacing:1px;padding:4px 12px;border-radius:20px;background:rgba(201,168,76,.18);color:var(--gold)}
.ng-links{list-style:none;columns:2;column-gap:40px;margin:8px 0 24px}
.ng-links li{break-inside:avoid;margin:0 0 14px;font-size:14px;line-height:1.5;color:rgba(240,234,214,.85)}
.ng-links a{color:var(--gold);font-weight:600}
@media(max-width:768px){
.ng-tbl table,.ng-tbl tbody,.ng-tbl tr,.ng-tbl th,.ng-tbl td{display:block;width:100%}
.ng-tbl thead{position:absolute;left:-9999px}
.ng-tbl tr{padding:18px 0;border-bottom:1px solid rgba(201,168,76,.2)}
.ng-tbl th,.ng-tbl td{border:none;padding:3px 0;min-width:0!important}
.ng-tbl td::before{content:attr(data-label) ": ";font-size:10px;letter-spacing:2px;text-transform:uppercase;color:var(--gold);display:inline-block;margin-right:6px}
.ng-tbl tbody th::before{content:none}
.ng-links{columns:1}
.ng-toc a{font-size:11px;padding:7px 12px}
}
'''

# ---------------------------------------------------------------- assemble
i = TEMPLATE.find('<section class="sec"><span class="s-eye">Why Go Native')
j = TEMPLATE.find("<footer>")
assert i != -1 and j != -1
head, tail = TEMPLATE[:i], TEMPLATE[j:]

# meta
DESC = "Native plants for Austin, TX: 70+ Texas natives with size, sun, water, bloom, and deer ratings, plus adapted plants, with Red Agave's own photos."
assert 100 <= len(DESC.replace("&", "&amp;")) <= 160, len(DESC)
head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + esc(DESC) + m.group(2), head, count=1)
head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + esc(DESC) + m.group(2), head, count=1)

# Article schema
art = json.dumps({
    "@context": "https://schema.org", "@type": "Article",
    "headline": "Native Plants for Austin Landscaping: Complete Species Guide",
    "description": DESC,
    "image": "https://www.redagaveatx.com/images/services/IMG_8293.webp",
    "datePublished": "2026-08-04", "dateModified": TODAY,
    "author": {"@type": "Organization", "name": "Red Agave Landscape", "url": "https://www.redagaveatx.com"},
    "publisher": {"@type": "Organization", "name": "Red Agave Landscape", "logo": {"@type": "ImageObject", "url": "https://www.redagaveatx.com/images/red-agave-logo.png"}},
    "mainEntityOfPage": {"@type": "WebPage", "@id": URL},
}, indent=2, ensure_ascii=False)
head = re.sub(r'(<script type="application/ld\+json">\s*)\{\s*"@context":"https://schema.org",\s*"@type":"Article".*?\n\}(\s*</script>)',
              lambda m: m.group(1) + art + m.group(2), head, count=1, flags=re.S)

# FAQ schema
fq = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
head, n = re.subn(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
                  lambda m: '<script type="application/ld+json">' + fq + "</script>", head, count=1, flags=re.S)
assert n == 1, "FAQ schema not found in template"

# CSS
k = head.rfind("</style>")
assert k != -1
head = head[:k] + CSS + head[k:]

page = head + BODY + "\n" + tail
page = page.replace("<!-- MOBILE CTA BUTTON", "<!-- MOBILE CTA BUTTON")
open(OUT, "w", encoding="utf-8").write(page)

text = re.sub(r"<script.*?</script>|<style.*?</style>", "", page[page.find("<body"):], flags=re.S)
words = len(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())
print(f"wrote {OUT}: {words} words, {n_native} natives, {n_adapted} adapted, {len(faq)} FAQs, {len(page)//1024} KB")
