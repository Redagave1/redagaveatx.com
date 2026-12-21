"""Fetches plant facts from the Lady Bird Johnson Wildflower Center Native Plants Database into facts.json.
    python3 fetch_facts.py            (from this folder; skips plants already in facts.json)
curl is used because this Python has no certificate bundle. Be polite: one request every 0.7 s."""
import json, os, re, subprocess, sys, time, html, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from plants import PLANTS
OUT = os.path.join(HERE, "facts.json")
facts = json.load(open(OUT)) if os.path.exists(OUT) else {}


def curl(url):
    r = subprocess.run(["curl", "-s", "-L", "-A", "Mozilla/5.0", "--max-time", "25", url], capture_output=True)
    return r.stdout.decode("utf-8", "replace")


def lookup(sci):
    data = json.loads(curl("https://www.wildflower.org/plants/autocomplete-data.php?q=" + urllib.parse.quote_plus(sci)) or "[]")
    exact = [d for d in data if d["sn"].lower() == sci.lower()]
    return (exact or data or [None])[0]


def clean(s):
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S)
    s = html.unescape(re.sub(r"<[^>]+>", "|", s))
    return re.sub(r"\s+", " ", re.sub(r"(\|\s*)+", "|", s))


FIELDS = ["Duration", "Habit", "Leaf Retention", "Size Notes", "Bloom Color", "Bloom Time", "USA", "Native Distribution", "Native Habitat",
          "Water Use", "Light Requirement", "Soil Moisture", "Soil pH", "CaCO3 Tolerance", "Cold Tolerant", "Heat Tolerant",
          "Conditions Comments", "Use Ornamental", "Use Wildlife", "Use Other", "Warning", "Deer Resistant", "Interesting Foliage", "Autumn Foliage", "Fruit"]


def parse(page):
    t = clean(page)
    i = t.find("Plant Characteristics")
    j = t.find("Propagation", i)
    seg = t[i:j] if i >= 0 else ""
    labels = "|".join(re.escape(f) for f in FIELDS)
    out = {}
    for m in re.finditer(r"\|(" + labels + r"):\|(.*?)(?=\|(?:[A-Z][A-Za-z0-9 /]+):\||$)", seg):
        v = m.group(2).replace("|", " ").strip(" |")
        v = re.sub(r"\s+,", ",", v)
        out.setdefault(m.group(1), re.sub(r"\s+", " ", v))
    nm = re.search(r"<title>(.*?)</title>", page, re.S)
    return out


for key, common, sci, group in PLANTS:
    if key in facts and facts[key].get("code"):
        continue
    hit = lookup(sci)
    time.sleep(0.7)
    if not hit:
        facts[key] = {"sci": sci, "missing": True}
        print("NO MATCH", key, sci); continue
    code = hit["value"]
    page = curl("https://www.wildflower.org/plants/result.php?id_plant=" + code)
    time.sleep(0.7)
    f = parse(page)
    f.update({"sci": sci, "wf_name": hit["sn"], "code": code, "url": "https://www.wildflower.org/plants/result.php?id_plant=" + code})
    facts[key] = f
    print("ok", key, code, hit["sn"], "|", f.get("USA", "")[:40], "|", f.get("Size Notes", "")[:50])
    json.dump(facts, open(OUT, "w"), indent=1, ensure_ascii=False)
json.dump(facts, open(OUT, "w"), indent=1, ensure_ascii=False)
print("done", len(facts))
