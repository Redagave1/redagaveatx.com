#!/usr/bin/env python3
"""Builds the Austin Backyard Guide companion article for the native plants guide, as markdown.

    python3.14 make_companion_md.py <site root> <output .md path>

Reuses the helpers and the plant facts from make_native_plants.py (importing it rebuilds the guide page with identical output).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(sys.argv[1])
OUTMD = sys.argv[2]
sys.argv = [sys.argv[0], ROOT]
sys.path.insert(0, HERE)
import make_native_plants as m  # noqa: E402

E = {e[0]: e for e in m.entries}


def name(k):
    return m.name_of[k]


def cell(k, field):
    f = E[k][4]
    if field == "size":
        return m.first_sentence(f.get("Size Notes", ""), 90).rstrip(".") or "-"
    if field == "water":
        return (m.water_text(f) or "-").capitalize()
    if field == "light":
        return (m.light_text(f) or "-").capitalize()
    if field == "bloom":
        bl = ", ".join(x.lower() for x in m.toks(f.get("Bloom Color", "")))
        bm = m.months_text(f.get("Bloom Time", ""))
        return " ".join(x for x in [bl, bm] if x) or "-"
    if field == "range":
        r = m.native_range(f)
        r = r.replace("Native range: ", "")
        return (r[:1].upper() + r[1:]) if r else "-"
    if field == "habitat":
        h = m.first_sentence(f.get("Native Habitat", ""), 110).rstrip(".")
        if h.count(",") >= 5:
            return "Many habitats"
        return h or "-"
    return "-"


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "| " + " | ".join("---" for _ in headers) + " |"]
    out += ["| " + " | ".join(str(c).replace("|", "/") for c in r) + " |" for r in rows]
    return "\n".join(out)


SUN = ["cenizo", "autumn-sage", "flame-acanthus", "black-dalea", "damianita", "red-yucca", "texas-sotol", "little-bluestem", "mexican-feathergrass", "gulf-muhly"]
SOIL = ["live-oak", "texas-oak", "mountain-laurel", "red-cedar", "esperanza", "pink-fairy-duster", "gayfeather", "little-bluestem", "ocotillo"]
TREES = ["texas-redbud", "mountain-laurel", "mexican-plum", "texas-persimmon", "desert-willow", "yaupon", "live-oak", "cedar-elm", "texas-oak", "shumard-oak"]
RANGE = ["cenizo", "esperanza", "twistleaf-yucca", "red-yucca", "big-muhly", "texas-redbud"]
for k in SUN + SOIL + TREES + RANGE:
    assert k in E, k

deer_high = [k for k in m.deer_high if k in E]
deer_low = m.keys_where(lambda k, f: m.deer(f) in ("No", "Minimal"), habits=["Shrub", "Herb", "Grass", "Cactus", "Vine", "Subshrub"])

# colour calendar
cal = {"Late winter and spring": [], "Late spring and summer": [], "Late summer and fall": []}
for key, common, sci, group, f in m.entries:
    ms = [x for x in m.toks(f.get("Bloom Time", "")) if x in m.MONTHS]
    if not ms or len(ms) > 6 or group == "canopy":
        continue
    first = m.MONTHS.index(ms[0])
    bucket = "Late winter and spring" if first <= 3 else ("Late spring and summer" if first <= 6 else "Late summer and fall")
    cal[bucket].append((key, common, m.months_text(f.get("Bloom Time", ""))))
cal_lines = []
for bucket, items in cal.items():
    items = items[:9]
    cal_lines.append(f"- **{bucket}:** " + "; ".join(f"{c} ({mo})" for _, c, mo in items))

TITLE = "Choosing Native Plants for an Austin Yard: Start With the Spot, Then the Plant"

md = f"""# {TITLE}

Dec 21, 2026 · @Jensen

Most native plant lists start with the plant. A yard works better when you start with the spot: how much sun it gets, how fast the ground drains, whether deer walk through, and how much room the plant will have in ten years. Red Agave Landscape designs and builds Austin yards, and the plant-by-plant version of this guide, with photos, is at [redagaveatx.com](https://www.redagaveatx.com/blog/native-plants-austin-landscaping). This page works the other way around, in five decisions.

## The Short Version

Pick a native plant for Austin by the spot it will stand in, not by the name on the tag: sun, drainage, deer, mature size, and the season you want color.

- **Sun first.** Cenizo, autumn sage, red yucca, Texas sotol, and little bluestem are rated for full sun and low water.
- **Then drainage.** Limestone and caliche suit plants that grow wild on rock, such as Texas oak, Texas mountain laurel, and esperanza.
- **Then deer.** Cenizo, agarito, mealy blue sage, and gulf muhly are rated high for deer resistance.
- **Then size.** Texas live oak reaches 20 to 40 feet, while Texas redbud stops near 20.
- **Texas native is not Austin native.** Check where each plant grows wild.

## Decision 1: How Much Sun and Heat Does the Spot Get?

A west wall, a driveway edge, or a bed beside a steel planter bakes. The plants below are rated for full sun and low water use by the Lady Bird Johnson Wildflower Center database at the University of Texas at Austin.

{table(["Plant", "Grows to", "Sun", "Water", "Blooms"], [[name(k), cell(k, "size"), cell(k, "light"), cell(k, "water"), cell(k, "bloom")] for k in SUN])}

Water use here means the amount a plant needs once established. Every plant on this page needs regular water through its first growing season.

## Decision 2: How Fast Does the Soil Drain, and What Is It Made Of?

Austin ground is shallow, rocky, and alkaline over limestone, and in some neighborhoods it is clay that holds water. The database rates the plants below as highly tolerant of calcium carbonate (limestone) soil, or lists limestone as their native ground.

{table(["Plant", "Where it grows wild", "Native range"], [[name(k), cell(k, "habitat"), cell(k, "range")] for k in SOIL])}

If your soil holds water, build the bed up or plant in a steel planter. Plants that want fast drainage struggle when their roots sit in wet soil. The database rates tolerance for only some plants, so a plant that is not listed here can still do well.

## Decision 3: Do Deer Visit?

No plant is deer-proof. The database rates how often deer leave a plant alone, and the high-rated shrubs, flowers, grasses, and vines are the safest place to start: {m.and_list(m.names(deer_high, 12))}, among others.

The plants it rates low are the ones to fence or place near the house: {m.and_list(m.names(deer_low, 8))}.

## Decision 4: How Big Does It Get?

Plant for the size in the table, not the size of the pot. Sizes are the database's own numbers.

{table(["Tree", "Grows to", "Leaves", "Native range"], [[name(k), cell(k, "size"), (m.leaf(k, E[k][4]) or "-").capitalize(), cell(k, "range")] for k in TREES])}

Texas live oak (*Quercus fusiformis*) is the live oak native to the Austin area. The coastal live oak, *Quercus virginiana*, is a different species that nurseries often sell under the same name. Oaks can get oak wilt, so check the Texas A&M Forest Service pruning guidance before cutting any oak.

## Decision 5: What Season Do You Want Color?

Bloom times below are from the database, and a plant can start earlier or run later in a mild year.

{chr(10).join(cal_lines)}

Fall color from leaves comes from Texas oak, Shumard oak, bur oak, bald cypress, big muhly, little bluestem, and sideoats grama.

## Texas Native Is Not the Same as Austin Native

Texas covers piney woods, coastal prairie, and desert, and a plant that is native to one part can struggle in another. Austin sits where the Edwards Plateau meets the Blackland Prairie. The database gives each plant's native range:

{table(["Plant", "Native range"], [[name(k), cell(k, "range")] for k in RANGE])}

Twistleaf yucca grows wild only on the Edwards Plateau, the limestone Hill Country west of Austin. Cenizo grows from the Rio Grande Plain and the Trans-Pecos to the Edwards Plateau. When a plant comes from far west or far south in Texas, give it the sun and drainage of its home ground.

## Plants From Elsewhere That Earn a Spot

A good design does not need to be all native. We also plant these, and each comes with a source for where it grows wild.

- **Chilean mesquite** is a South American tree. It grows faster and has finer leaves than the native honey mesquite, but the native takes far more cold.
- **Arroyo sweetwood** is native to northeastern Mexico and is a fast-growing small tree with vanilla-scented white flowers.
- **Windmill palm** is native to mountain forests in China. NC State Extension calls it one of the more cold-hardy palms.
- **Blue Mediterranean fan palm** is native to the Mediterranean coast of Europe and North Africa and withstands drought and heat once established.
- **Japanese maple** is native to Korea and Japan and wants dappled shade and evenly moist, well-drained soil, so it needs afternoon shade in Austin.

## When and How to Plant

Plant in fall, from September through November, so roots settle in before summer. Spring is second best. Water regularly through the first growing season, then taper. Keep a 2 to 3 inch layer of mulch pulled back from the trunk or crown. Most of these plants do not need routine fertilizer.

## Questions People Ask

**Do I have to use only natives?** No. Natives are the backbone, and a few adapted plants add form and evergreen structure.

**Which native shrub is the easiest to start with?** Cenizo and autumn sage are both rated for full sun, low water, and high deer resistance.

**Which native grass should I plant first?** Gulf muhly for pink fall plumes, or little bluestem for fall color and limestone tolerance.

**Can native plants go next to steel and stone?** Yes. Plants that like full sun and fast drainage, such as red yucca, cenizo, and Texas sotol, sit well in steel planters, steel-edged beds, and gravel.

## Sources

- Lady Bird Johnson Wildflower Center, [Native Plants Database](https://www.wildflower.org/plants/): size, sun, water, bloom, deer, soil, and native range for every native plant here
- NC State Extension, [Plant Toolbox](https://plants.ces.ncsu.edu/): facts about the adapted plants
- Red Agave Landscape plant guides, for Chilean mesquite and arroyo sweetwood

## Plan Your Project

The full plant-by-plant guide, with 75 native plants and our own photos, is at **[redagaveatx.com/blog/native-plants-austin-landscaping](https://www.redagaveatx.com/blog/native-plants-austin-landscaping)**. For layout, see our [xeriscape work](https://www.redagaveatx.com/services/xeriscape-austin-tx).

Request a free consultation at **[redagaveatx.com](https://www.redagaveatx.com)** or text **512-695-7566**. The CAD plan is included, and our own crew builds it.

Red Agave Landscape · Austin, Texas · Est. 2009
"""
open(OUTMD, "w", encoding="utf-8").write(md)
words = len(md.split())
print("wrote", OUTMD, words, "words")
