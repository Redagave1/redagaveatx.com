"""One-time change, 2026-12-21: make /services/pergolas-austin-tx the only "pergola builder" page.

Run:  python3 pergola_builder_2026_12_21.py <repo root>
Then: python3 .claude/service-pages/make_pergolas.py <repo root>

What it does
- Renames blog/pergola-builder-austin-tx as the Cedar Park build story (URL unchanged) and adds a Cedar Park question.
- Updates that post's title on cards, the blog index and llms.txt.
- Home page: three small links to the pergola service page.
- make_pergolas.py: built pergolas move up to second on the page, intro says "installs", new description and date.
- Pergola cost guide: the last "choosing a pergola builder" link now names the build.
"""
import sys, os, re, json

ROOT = sys.argv[1]
P = lambda *a: os.path.join(ROOT, *a)
POSTS = ".claude/weekly-posts/posts"


def edit(path, pairs, count=None):
    s = open(P(path), encoding="utf-8").read()
    for old, new, n in pairs:
        c = s.count(old)
        assert (c == n) if n is not None else (c >= 1), (path, c, old[:80])
        s = s.replace(old, new)
    open(P(path), "w", encoding="utf-8").write(s)
    print("ok", path)


SLUG = "pergola-builder-austin-tx"
SVC = "../services/pergolas-austin-tx"
OLD_TITLE = "Pergola Builder in Austin, TX: Built in Steel | Red Agave"
NEW_TITLE = "Steel Pergola in Cedar Park, TX: Built From Scratch"
OLD_H1 = "Pergola Builder in Austin, TX: Build New in Steel or Rebuild the One You Have?"
NEW_H1 = "Steel Pergola in Cedar Park, TX: Built From Scratch, and One Rebuilt in Circle C"
OLD_DESC = ("Red Agave builds custom pergolas across the Austin area. See a steel pergola built from scratch in Cedar Park "
            "and a worn pergola rebuilt in Circle C.")
NEW_DESC = ("Red Agave built a steel pergola from scratch in Cedar Park, TX: square steel posts, steel beams, and wood rafters. "
            "Plus a worn pergola rebuilt in Circle C.")
OLD_CRUMB, NEW_CRUMB = "Pergola Builder in Austin", "Steel Pergola in Cedar Park"
OLD_CARD, NEW_CARD = "Pergola Builder in Austin, TX", "Steel Pergola in Cedar Park, TX"
FAQ_Q = "Does Red Agave build pergolas in Cedar Park, TX?"
FAQ_A = ("Yes. We built this steel pergola from scratch in Cedar Park, and the city is in our regular service area. "
         "Cedar Park has its own permit rules, and we handle the permit and the plans.")
assert len(NEW_TITLE) <= 60 and 120 <= len(NEW_DESC) <= 155, (len(NEW_TITLE), len(NEW_DESC))

# ---------------------------------------------------------------- 1. the build post
f = f"blog/{SLUG}.html"
s = open(P(f), encoding="utf-8").read()
for old, new, n in [(OLD_TITLE, NEW_TITLE, 1), (OLD_H1, NEW_H1, 3), (OLD_DESC, NEW_DESC, 3),
                    (f'"name": "{OLD_CRUMB}", "item"', f'"name": "{NEW_CRUMB}", "item"', 1),
                    (f'&nbsp;&rsaquo;&nbsp; {OLD_CRUMB}</div>', f'&nbsp;&rsaquo;&nbsp; {NEW_CRUMB}</div>', 1),
                    ('"datePublished": "2026-11-11", "dateModified": "2026-12-16"', '"datePublished": "2026-11-11", "dateModified": "2026-12-21"', 1),
                    ("<h3>Does Red Agave build pergolas from scratch?</h3>", f"<h3>{FAQ_Q}</h3>\n\n<p>{FAQ_A}</p>\n\n<h3>Does Red Agave build pergolas from scratch?</h3>", 1)]:
    assert s.count(old) == n, (f, s.count(old), old[:70])
    s = s.replace(old, new)
lines = s.split("\n")
hit = [i for i, l in enumerate(lines) if l.startswith('<script type="application/ld+json">{"@context": "https://schema.org", "@type": "FAQPage"')]
assert len(hit) == 1
raw = lines[hit[0]][len('<script type="application/ld+json">'):-len("</script>")]
faq = json.loads(raw)
faq["mainEntity"].insert(0, {"@type": "Question", "name": FAQ_Q, "acceptedAnswer": {"@type": "Answer", "text": FAQ_A}})
lines[hit[0]] = '<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=("\\u" in raw)) + "</script>"
s = "\n".join(lines)
for d in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
    json.loads(d)
open(P(f), "w", encoding="utf-8").write(s)
print("ok", f)

edit(f"{POSTS}/2026-11-11-{SLUG}.md", [
    (f"title: {OLD_TITLE}", f"title: {NEW_TITLE}", 1),
    (f"h1: {OLD_H1}", f"h1: {NEW_H1}", 1),
    (f"crumb: {OLD_CRUMB}", f"crumb: {NEW_CRUMB}", 1),
    (f"description: {OLD_DESC}", f"description: {NEW_DESC}", 1),
    ("target: pergola builder austin; pergola builder; custom pergola builder; pergola installation austin tx; pergola installation cedar park",
     "target: steel pergola cedar park; pergola installation cedar park; pergolas cedar park; pergola builder cedar park (pergola builder austin now belongs to the service page)", 1),
    ("### Does Red Agave build pergolas from scratch?", f"### {FAQ_Q}\n\n{FAQ_A}\n\n### Does Red Agave build pergolas from scratch?", 1)])

# cards and lists that show the post's title
for slug in ["backyard-makeover-austin-tx", "custom-pergola-build-south-austin-tx", "steel-pergola-rebuild-circle-c-austin-tx", "privacy-fence-austin-tx"]:
    edit(f"blog/{slug}.html", [(f'<div class="related-card-title">{OLD_CARD}</div>', f'<div class="related-card-title">{NEW_CARD}</div>', 1)])
for name in ["2026-11-12-backyard-makeover-austin-tx", "2026-11-12-custom-pergola-build-south-austin-tx",
             "2026-11-20-steel-pergola-rebuild-circle-c-austin-tx", "2026-11-22-privacy-fence-austin-tx"]:
    edit(f"{POSTS}/{name}.md", [(f"- {SLUG} | {OLD_CARD} |", f"- {SLUG} | {NEW_CARD} |", 1)])
edit("blog/index.html", [(OLD_H1, NEW_H1, None)])
edit("llms.txt", [(OLD_H1, NEW_H1, 1)])

# ---------------------------------------------------------------- 2. pergola cost guide: last mislabelled link
edit("blog/pergola-cost-austin-tx.html", [
    (f'See our <a href="{SVC}">custom pergolas</a> page for every style we build, and our post on <a href="{SLUG}">choosing a pergola builder</a>.',
     f'See our <a href="{SVC}">pergola builder page</a> for every style we build, and <a href="{SLUG}">a steel pergola we built new in Cedar Park</a>.', 1)])
edit(f"{POSTS}/2026-12-08-pergola-cost-austin-tx.md", [
    (f"See our [custom pergolas]({SVC}) page for every style we build, and our post on [choosing a pergola builder]({SLUG}).",
     f"See our [pergola builder page]({SVC}) for every style we build, and [a steel pergola we built new in Cedar Park]({SLUG}).", 1)])

# ---------------------------------------------------------------- 3. home page: three small links
HOME = "/services/pergolas-austin-tx"
edit("index.html", [
    ('<li>Custom cedar decks &amp; pergolas</li>',
     f'<li>Custom cedar decks &amp; <a href="{HOME}" style="color:var(--gold)">pergolas</a></li>', 1),
    ('<li><a href="/services/landscape-lighting-austin-tx">Landscape Lighting</a></li><li><a href="/services">All Services</a></li>',
     f'<li><a href="/services/landscape-lighting-austin-tx">Landscape Lighting</a></li><li><a href="{HOME}">Pergola Builder</a></li><li><a href="/services">All Services</a></li>', 1),
    ('<a href="/services/custom-planters-austin-tx">Custom Planters</a></div>',
     f'<a href="/services/custom-planters-austin-tx">Custom Planters</a><a href="{HOME}">Pergolas</a></div>', 1)])

# ---------------------------------------------------------------- 4. the pergola page script
f = ".claude/service-pages/make_pergolas.py"
s = open(P(f), encoding="utf-8").read()
for old, new in [
    ('DATE = "2026-12-16"\nDATE_TXT = "December 16, 2026"', 'DATE = "2026-12-21"\nDATE_TXT = "December 21, 2026"'),
    ('DESC = ("Custom pergolas in Austin, TX: welded steel, steel with cedar, cedar, IPE, and louvered aluminum. "\n        "Shade, spans, footings, permits, and build times.")',
     'DESC = ("Pergola builder in Austin, TX: custom welded steel, cedar, IPE, and louvered aluminum pergolas, "\n        "built by our own crew. Free consultation and CAD plan.")'),
    ('B("Red Agave Landscape designs and builds custom pergolas in Austin, TX:', 'B("Red Agave Landscape designs, builds, and installs custom pergolas in Austin, TX:'),
    ('("questions-to-ask", "Questions to ask"), ("our-work", "Our work"), ("areas", "Where we build")', '("questions-to-ask", "Questions to ask"), ("areas", "Where we build")'),
    ('TOC = [("what-is-a-pergola", "What a pergola is"),', 'TOC = [("our-work", "Our work"), ("what-is-a-pergola", "What a pergola is"),'),
    ('<section class="sec pg-sec pg-tocsec" style="background:var(--dark)">', '<section class="sec pg-sec pg-tocsec" style="background:var(--dark2)">'),
]:
    assert s.count(old) == 1, (f, s.count(old), old[:70])
    s = s.replace(old, new)
a = s.index("# 22. our work (kept block)\n")
b = s.index("_n[0] += 1\n", a) + len("_n[0] += 1\n")
block = s[a:b]
assert block.count("\n") == 6 and 'id="our-work"' in block, block
s = s[:a] + s[b:].lstrip("\n")
t = s.index("TOC = [(")
s = s[:t] + block.replace("# 22. our work (kept block)", "# 1b. our work (kept block), moved up 2026-12-21 so built pergolas come before the guide") + "\n" + s[t:]
open(P(f), "w", encoding="utf-8").write(s)
print("ok", f)

edit(".claude/service-pages/pergolas_projects.html", [("See how this pergola was built", "See how the Cedar Park pergola was built", 1)])
print("done. Now run make_pergolas.py")
