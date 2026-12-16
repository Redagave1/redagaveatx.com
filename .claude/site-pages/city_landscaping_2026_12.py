"""One-time edit, 2026-12-16: city pages aimed at 'landscaping <city> TX', plus links to them.
Run from the repo root. Stops if any expected text is missing."""
import re, json, html, glob
S='../services/'
def L(slug,t): return f'<a href="{S}{slug}">{t}</a>'
C={
'georgetown':dict(name='Georgetown',
 title='Landscaping Georgetown TX | Low-Water Design | Red Agave',
 desc='Landscaping in Georgetown, TX: low-water design drawn for HOA review, patios, steel edging, and native planting, built by our own crew.',
 eyebrow='Low-Water Landscapes Drawn for Georgetown',
 old='Red Agave designs and builds low-water Georgetown landscapes, drawn for HOA review:',
 new='Red Agave does design-build landscaping in Georgetown, TX, with low-water plans drawn for HOA review:',
 swaps=[('native and adapted planting on drip, steel edging','native and adapted planting, steel edging'),
        ('drip on native and adapted plants, steel edging','native and adapted plants that need little of it, steel edging')],
 intro='One plan covers the whole yard, front and back. Georgetown homeowners can start with one part or build all of it at once.',
 cards=[('landscape-design-austin-tx','Landscape Design','A CAD plan of the whole yard, drawn before anything is built. In Sun City and other HOA communities, that drawing is what goes to the committee.'),
  ('xeriscape-austin-tx','Xeriscape','Agaves, yuccas, and Texas natives in gravel and decomposed granite, sized for two watering days a week.'),
  ('patios-austin-tx','Patios','Marbled concrete, pavers, and limestone. Over the recharge zone, gravel and decomposed granite let rain soak in around the slab.'),
  ('retaining-walls-austin-tx','Retaining Walls','Stone and 1/4-inch steel walls that turn a limestone slope into level ground you can use.'),
  ('pergolas-austin-tx','Pergolas','Steel frames with wood rafters, for shade on a lot where the trees are still small.'),
  ('landscape-lighting-austin-tx','Landscape Lighting','Low-voltage light along steel edges, steps, and planters, so the yard still works after dark.')],
 faq=('Do you do landscaping in Georgetown, TX?','Yes. Georgetown is in our service area. Red Agave Landscape designs and builds low-water yards, patios, retaining walls, pergolas, and lighting. Every plan is owner-designed and built by our own crew, and the consultation is free with the CAD plan included.')),
'cedar-park':dict(name='Cedar Park',
 title='Landscaping Cedar Park TX | Full Yard Redesign | Red Agave',
 desc='Landscaping in Cedar Park, TX for builder-grade yards on thin soil over limestone: drainage, patios, steel pergolas, and native planting.',
 eyebrow='From Builder Sod to a Finished Yard',
 old='Red Agave takes Cedar Park yards from builder sod to finished landscapes:',
 new='Red Agave does design-build landscaping in Cedar Park, TX, taking yards from builder sod to finished landscapes:',
 swaps=[],
 intro='A new-construction lot usually needs several of these at once. We draw them as one plan and build them in the right order.',
 cards=[('design-build-austin-tx','Full Yard Redesign','Sod out, grade fixed, then patio, paths, planting, and light. One crew from the first cut to the last plant.'),
  ('drainage-austin-tx','Drainage and Grading','Rock a few inches down leaves storm water nowhere to go. We grade the lot so it leaves the yard.'),
  ('marbled-concrete-patios-austin-tx','Marbled Concrete Patios','A poured patio with color worked through the slab, in place of the small pad the builder left.'),
  ('pergolas-austin-tx','Steel Pergolas','We built one in Cedar Park: square steel posts, a long steel beam, and wood rafters over a stone patio.'),
  ('turf-installation-austin-tx','Turf','Real sod or synthetic, kept to the part of the yard kids and dogs use.'),
  ('fire-pits-austin-tx','Fire Pits','Welded steel and boulder fire pits on gas, set in gravel or built into the patio.')],
 faq=('Do you do landscaping in Cedar Park, TX?','Yes. Red Agave Landscape built a steel pergola over a stone patio in Cedar Park, and the city is in our regular service area. We design and build full yards, patios, drainage, pergolas, and fire pits. Every plan is owner-designed and built by our own crew, and the consultation is free with the CAD plan included.')),
'pflugerville':dict(name='Pflugerville',
 title='Landscaping Pflugerville TX | Clay-Soil Yards | Red Agave',
 desc='Landscaping in Pflugerville, TX for Blackland clay: grading and drainage first, then patios, steel edging, and plants that run on rainfall.',
 eyebrow="Built for Pflugerville's Black Clay",
 old="Red Agave builds xeriscapes for Pflugerville's Blackland Prairie clay:",
 new='Red Agave does design-build landscaping in Pflugerville, TX, for yards on Blackland Prairie clay:',
 swaps=[],
 intro='On clay, the order matters as much as the work. Water gets handled first, then everything that sits on the ground.',
 cards=[('drainage-austin-tx','Drainage and Grading','Flat lots on clay hold water after a storm. We re-grade so it moves away from the house and off the beds.'),
  ('xeriscape-austin-tx','Xeriscape','Dead turf out. Agaves on raised ground, natives that take clay, and decomposed granite paths between them.'),
  ('patios-austin-tx','Patios','Concrete pads and pavers on a base prepared for soil that swells wet and shrinks dry.'),
  ('steel-edging-austin-tx','Steel Edging','1/4-inch mild steel, bent and welded on-site, holding gravel and beds apart.'),
  ('fire-pits-austin-tx','Fire Pits','Steel fire bowls and boulder fire pits on gas, with gravel around them where clay used to crack.'),
  ('landscape-lighting-austin-tx','Landscape Lighting','Light set along steel edges and gravel joints, the way we did it on the Axehandle project.')],
 faq=('Do you do landscaping in Pflugerville, TX?','Yes. Pflugerville is in our service area. Red Agave Landscape handles grading and drainage, xeriscape, patios, steel edging, fire pits, and lighting. Every plan is owner-designed and built by our own crew, and the consultation is free with the CAD plan included.')),
'leander':dict(name='Leander',
 title='Landscaping Leander TX | Fire Pits &amp; Low-Water | Red Agave',
 desc='Landscaping in Leander, TX for one watering day a week: gas fire pits in gravel and steel, patios, native beds, and lawn sized to the city&rsquo;s cap.',
 eyebrow='Built Around Fire, Not Lawn',
 old='Red Agave designs and builds landscapes for Leander around the city&rsquo;s water, lawn, and fire rules:',
 new='Red Agave does design-build landscaping in Leander, TX, planned around the city&rsquo;s water, lawn, and fire rules:',
 swaps=[('and every bed goes on drip, set for the one day your address is allowed.','and any automatic watering, drip included, is limited to the one day your address is allowed.')],
 intro='With lawn capped at half the lot, the rest of the yard has to earn its place. Here is what can fill it.',
 cards=[('fire-pits-austin-tx','Fire Pits','Floating welded steel, steel pans between boulders, and fire carved into stone. All on gas.'),
  ('patios-austin-tx','Patios','Marbled concrete, pavers, and limestone beside gravel courts that never need a watering day.'),
  ('xeriscape-austin-tx','Xeriscape','Agaves and yuccas on thin Hill Country soil to the west, clay-tolerant natives to the east.'),
  ('steel-edging-austin-tx','Steel Edging','1/4-inch mild steel, bent and welded on-site, that keeps gravel out of the beds.'),
  ('pergolas-austin-tx','Pergolas','Steel frames with wood rafters, for shade over the part of the yard you sit in.'),
  ('outdoor-kitchens-austin-tx','Outdoor Kitchens','A block base faced in stone or brick, with the grill and counter drawn into the same plan as the patio.')],
 faq=None),
}
def once(t,a,b,f):
    assert t.count(a)==1,(f,t.count(a),a[:80]); return t.replace(a,b)
for slug,c in C.items():
    f=f'locations/{slug}-tx.html'; t=open(f).read(); n=c['name']
    t=re.sub(r'<title>.*?</title>',lambda m:f"<title>{c['title']}</title>",t,count=1)
    for k in ('name="description"','property="og:description"','name="twitter:description"'):
        t=re.sub(rf'<meta {k} content="[^"]*"',lambda m:f'<meta {k} content="{c["desc"]}"',t)
    for k in ('property="og:title"','name="twitter:title"'):
        t=re.sub(rf'<meta {k} content="[^"]*"',lambda m:f'<meta {k} content="Landscaping in {n}, TX | Red Agave"',t)
    t=once(t,f'<div class="page-eyebrow">{n}, Texas</div>',f'<div class="page-eyebrow">{c["eyebrow"]}</div>',f)
    t,k=re.subn(r'<h1 class="page-title">.*?</h1>',f'<h1 class="page-title">Landscaping in<br>{n}, TX</h1>',t,flags=re.S); assert k==1
    t=once(t,c['old'],c['new'],f)
    for a,b in c['swaps']: t=once(t,a,b,f)
    cards=''.join(f'<div class="fact"><h3>{L(s,h)}</h3><p>{p}</p></div>' for s,h,p in c['cards'])
    sec=f'''<section class="sec">
  <div class="sec-inner rev">
    <div class="s-eye">What We Build</div>
    <h2 class="s-title">Landscaping Services<br>in {n}</h2>
    <p class="body-text">{c['intro']}</p>
    <div class="fact-grid svc-grid">{cards}</div>
  </div>
</section>

'''
    m=re.search(r'<section class="sec"[^>]*>\s*<div class="sec-inner rev">\s*<div class="s-eye">The Work</div>',t); assert m,f
    t=t[:m.start()]+sec+t[m.start():]
    t=once(t,'@media(max-width:900px){.fact-grid{grid-template-columns:1fr}}','.svc-grid h3 a{color:var(--gold);text-decoration:none}.svc-grid h3 a:hover{color:var(--gold-light)}\n@media(max-width:900px){.fact-grid{grid-template-columns:1fr}}',f)
    if c['faq']:
        q,a=c['faq']
        t=re.sub(r'(<div class="faq-item">)',lambda m:f'<div class="faq-item"><div class="faq-q">{q}</div><div class="faq-a">{a}</div></div>'+m[1],t,count=1)
        def ld(m):
            d=json.loads(m[1])
            if d.get('@type')!='FAQPage': return m[0]
            d['mainEntity'].insert(0,{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}})
            return '<script type="application/ld+json">'+json.dumps(d,ensure_ascii=False)+'</script>'
        t=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,t,flags=re.S)
    open(f,'w').write(t)

changed=[f'locations/{s}-tx' for s in C]
A=lambda s,n:f'<a href="../locations/{s}-tx">{n}</a>'
old='Cedar Park, Round Rock, and surrounding areas'
new=f"{A('cedar-park','Cedar Park')}, {A('leander','Leander')}, {A('georgetown','Georgetown')}, {A('round-rock','Round Rock')}, {A('pflugerville','Pflugerville')}, and surrounding areas"
n=0
for f in sorted(glob.glob('blog/*.html')):
    t=open(f).read()
    if old in t: open(f,'w').write(once(t,old,new,f)); changed.append(f[:-5]); n+=1
assert n==12,n
pf=f", and {A('pflugerville','Pflugerville')}.</p>"
npf=f", {A('pflugerville','Pflugerville')}, {A('georgetown','Georgetown')}, and {A('leander','Leander')}.</p>"
n=0
for f in sorted(glob.glob('services/*.html')):
    t=open(f).read()
    if pf in t and '_tmp_' not in f and 'driveways' not in f: open(f,'w').write(once(t,pf,npf,f)); changed.append(f[:-5]); n+=1
assert n==7,n
p='.claude/service-pages/svc_extra.py'; t=open(p).read()
open(p,'w').write(once(t,'and <a href=\\"../locations/pflugerville-tx\\">Pflugerville</a>.</p>','<a href=\\"../locations/pflugerville-tx\\">Pflugerville</a>, "\n         "<a href=\\"../locations/georgetown-tx\\">Georgetown</a>, and <a href=\\"../locations/leander-tx\\">Leander</a>.</p>',p))
f='blog/pergola-cost-austin-tx.html'; t=open(f).read()
t=once(t,'Lakeway, Bee Cave, Cedar Park, and Georgetown each have their own.',f"Lakeway, Bee Cave, {A('cedar-park','Cedar Park')}, and {A('georgetown','Georgetown')} each have their own.",f); open(f,'w').write(t); changed.append(f[:-5])
f='blog/austin-water-rebates-landscaping-austin-tx.html'; t=open(f).read()
t=once(t,'includes Cedar Park, Leander, Pflugerville, Travis',f"includes {A('cedar-park','Cedar Park')}, {A('leander','Leander')}, {A('pflugerville','Pflugerville')}, Travis",f); open(f,'w').write(t); changed.append(f[:-5])
f='services.html'; t=open(f).read()
m=re.search(r'    <a href="locations/georgetown-tx"[^\n]*\n',t); t=t[:m.end()]+m[0].replace('georgetown','leander').replace('Georgetown','Leander')+t[m.end():]; open(f,'w').write(t); changed.append('services')
s=open('sitemap.xml').read()
for u in changed:
    s,k=re.subn(rf'(<loc>https://www\.redagaveatx\.com/{re.escape(u)}</loc>\s*<lastmod>)[^<]*',r'\g<1>2026-12-16',s)
    if k!=1: print('sitemap?',u,k)
open('sitemap.xml','w').write(s); print(len(changed),'pages')
