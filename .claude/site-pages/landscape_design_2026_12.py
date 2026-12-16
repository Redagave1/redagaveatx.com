"""One-time edit, 2026-12-16: landscape design page, design cost guide, related links, stray guide note fix.
Run from the repo root."""
import re, json, html, subprocess, sys, os
def rd(p): return open(p,encoding='utf-8').read()
def wr(p,s): open(p,'w',encoding='utf-8').write(s)
def once(t,a,b):
    assert t.count(a)==1,(t.count(a),a[:90]); return t.replace(a,b)

# 1. builder: never copy the retaining wall page's guide note onto other pages
p='.claude/service-pages/svc_lib.py'; t=rd(p)
t=once(t,'    s = s[:a] + main + s[b:]\n','    s = s[:a] + main + s[b:]\n    s = re.sub(r\'\\n*<div class="abg-note".*?</div>\', "", s, flags=re.S)  # belongs to the retaining wall page only\n'); wr(p,t)
# xeriscape page: put its own note back
NOTE=re.compile(r'<div class="abg-note".*?</div>',re.S)
orig=NOTE.search(subprocess.check_output(['git','show','0c19993~1:services/xeriscape-austin-tx.html'],text=True))
x=rd('services/xeriscape-austin-tx.html'); print('old xeriscape note:', re.sub('<[^>]+>','',orig[0]) if orig else None)
wr('services/xeriscape-austin-tx.html', NOTE.sub(lambda m: orig[0] if orig else '',x,count=1))

# 2. service page source
p='.claude/service-pages/make_landscape_design.py'; t=rd(p)
t=once(t,'title="Landscape Design Austin TX | Red Agave Landscape"','title="Landscape Design Austin TX | Landscape Designer | Red Agave"')
t=once(t,'answer_h2="Who Designs Landscapes in Austin, TX?"','answer_h2="A Landscape Designer in Austin, TX Who Also Builds"')
t=once(t,'Page updated November 25, 2026.','Page updated December 16, 2026.')
t=once(t,'For what drives the price of a design and a build, see our <a href="../blog/landscape-design-cost-austin-tx">landscape design cost guide</a>.',
 'For what drives the price of a design and a build, see <a href="../blog/landscape-design-cost-austin-tx">what landscape design costs in Austin</a>.')
t=once(t,'    ("Is the landscape design consultation free?",','''    ("Is it worth hiring a landscape designer?",
     "It is when the yard has more than one part. A plan settles the grade, the drainage, and the size of every slab and bed before anything is ordered, and it lets you build in phases without tearing up finished work. A single bed or a simple planting swap does not need one."),
    ("Is the landscape design consultation free?",''')
wr(p,t)
subprocess.run([sys.executable,p,os.getcwd()],check=True)

# 3. cost guide
p='blog/landscape-design-cost-austin-tx.html'; t=rd(p)
EXT='target="_blank" rel="noopener"'
LL=f'<a href="https://lawnlove.com/blog/landscape-design-cost/" {EXT}>Lawn Love</a>'
def para(start,new):
    global t
    t,n=re.subn(r'<p>'+re.escape(start)+r'.*?</p>',lambda m:new,t,flags=re.S); assert n==1,(n,start)
t=once(t,' The average Austin homeowner spends $1,500 to $4,000 on landscape design.',f' Nationally, {LL} puts the average at $4,590 (updated October 2026).')
t=once(t,'<h2>Design Cost by Scope</h2>','''<h2>What Does Red Agave Charge for a Design?</h2>
<p><strong>Nothing separate.</strong> The on-site consultation is free, and a dimensioned 2D CAD plan is included with your project. The owner draws the plan and our own crew builds it. See six of our plans beside the finished yards on our <a href="/services/landscape-design-austin-tx">landscape design in Austin</a> page.</p>
<p>The rest of this guide covers what designers charge when the plan is its own purchase.</p>
<h2>Design Cost by Scope</h2>''')
t=once(t,'<h2>Pricing Models</h2>',f'''<h2>What Do Austin Companies Publish?</h2>
<p>Few Austin companies put a design price on their site. These are the ones we found, read on December 16, 2026:</p>
<table class="cost-table">
<thead><tr><th>What Is Sold</th><th>Published Price</th></tr></thead>
<tbody>
<tr><td><strong>2D master plan</strong> &mdash; credited toward the build</td><td>$850</td></tr>
<tr><td><strong>2D and 3D package</strong> &mdash; credited toward the build</td><td>$1,250</td></tr>
<tr><td><strong>Design priced by lot size</strong> &mdash; credited toward the build</td><td>$1,500 &ndash; $4,500</td></tr>
<tr><td><strong>Design as a share of the build</strong></td><td>5% &ndash; 15% of construction</td></tr>
<tr><td><strong>Hourly design time in Austin</strong> &mdash; estimate from <a href="https://www.promatcher.com/landscape-designers/landscape-design-costs-prices-austin-tx" {EXT}>ProMatcher</a>, October 2026</td><td>$74 &ndash; $85 per hour</td></tr>
</tbody>
</table>
<p>When you compare them, ask three things: is the fee credited if you build, how many revisions are included, and do you keep the plan if you build with someone else.</p>
<h2>Pricing Models</h2>''')
t=once(t,'some designers charge 10% to 20% of the total installation budget','some designers charge a share of the installation budget, usually somewhere between 5% and 20%')
t=once(t,'Handles engineering</td>','Trained in grading, planting, and site planning</td>') if 'Handles engineering</td>' in t else t
para('<strong>When you need a landscape architect:</strong>','<p><strong>When a landscape architect helps:</strong> large or complicated sites, commercial work, and projects where a reviewer asks for a registered professional. Some jobs need an engineer instead. In Austin, a <a href="retaining-wall-permit-austin-tx">retaining wall over 4 feet</a> takes a building permit and a design stamped by a Texas-licensed engineer.</p>')
t=once(t,' and change orders during construction that cost 3 to 5 times what they would have cost to get right in the design phase',' and change orders once construction has started')
FAQ=[('How much do landscape designers charge for a design?','In Austin, expect $500 to $8,000 or more when the plan is sold on its own, depending on scope. Designers who bill by the hour charge about $50 to $150. Red Agave has no separate design fee: the consultation is free, and the CAD plan is included with your project.'),
('Is it worth paying a landscape designer?','It is when the yard has more than one part. A $2,000 design on a $50,000 project is 4 percent of the budget, and it settles the grade, the drainage, and the layout before anything is built. A single bed or a simple planting swap may not need a full plan.'),
('How much does a small yard design cost in Austin?','A basic planting plan, with plants, sizes, and spacing but no hardscape, costs about $400 to $800. Adding a patio, walls, or lighting moves it to a mid-level design at $1,500 to $4,000.'),
('Is the design fee credited toward the build?','Often, with design-build companies. Two Austin companies that publish their design prices say they credit the fee when they build the project. Ask before you sign, because not every designer does.'),
('Can I buy a design from one company and have another build it?','Yes, if you own the plan. Ask who owns the drawings and whether you can share them before you pay for a design.'),
('How long does landscape design take?','A basic planting plan takes 1 to 2 weeks and a mid-level design takes 2 to 4 weeks. Complex projects with engineering and permits run 8 to 12 weeks. Red Agave\'s design stage is 2 to 4 weeks, depending on scope.'),
('What is the difference between a landscape designer and a landscape architect?','In Texas, only a person registered with the state uses the title landscape architect. Landscape designers and contractors can draw plans without that registration, and anyone can draw plans for a single-family home.')]
vis='<h2>Landscape Design Cost Questions</h2>\n'+''.join(f'<h3>{q}</h3>\n<p>{a}</p>\n' for q,a in FAQ)
t=once(t,'<h2>Start Your Design</h2>',vis+'<h2>Start Your Design</h2>')
t,n=re.subn(r'<script type="application/ld\+json">(?:(?!</script>).)*?"FAQPage".*?</script>\n?','',t,flags=re.S); assert n==1,n  # old FAQ data was never visible on the page
ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
t=t.replace('</head>','<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>\n</head>',1)
t=once(t,'<div class="article-date">June 30, 2026</div>','<div class="article-date">June 30, 2026 &middot; Updated December 16, 2026</div>')
t=once(t,'"dateModified":"2026-06-30"','"dateModified":"2026-12-16"')
t=once(t,'content="Landscape design costs $500 to $8,000+ in Austin TX. Designer vs architect fees, pricing models, and what is included at each level of service."','content="Landscape design costs $500 to $8,000+ in Austin, TX. See prices by scope, what Austin companies publish, hourly rates, and when the plan is included."')
wr(p,t)

# 4. links
SP='../services/landscape-design-austin-tx'
def link(f,a,b):
    q=f'blog/{f}.html'; wr(q,once(rd(q),a,b))
L=lambda s:f'<a href="{SP}">{s}</a>'
link('gas-vs-wood-fire-pit-austin-tx','should be part of the initial landscape design, not','should be part of the initial '+L('landscape design')+', not')
link('gravel-landscaping-ideas-austin-tx','versatile materials in landscape design. It serves',f'versatile materials in {L("landscape design")}. It serves')
link('pool-landscaping-ideas-austin-tx','strongest visual contrast in landscape design. The fire',f'strongest visual contrast in {L("landscape design")}. The fire')
link('steel-planter-ideas','without requiring a full formal landscape design',f'without requiring a full formal {L("landscape design")}')
card='''    <a href="landscape-design-cost-austin-tx" class="related-card">
      <div class="related-card-title">Landscape Design Cost in Austin, TX</div>
      <p class="related-card-excerpt">What a plan costs on its own, and when it comes with the build.</p>
      <span class="related-card-link">Read Article &rarr;</span>
    </a>
'''
for f in ('landscape-designer','landscape-design-build','backyard-design'):
    q=f'blog/{f}-austin-tx.html'; s=rd(q); i=s.index('<div class="related-grid">'); j=s.index('\n  </div>',i)+1
    print(f,'cards',s[i:j].count('class="related-card"')); wr(q,s[:j]+card+s[j:])
ch=['services/landscape-design-austin-tx','services/xeriscape-austin-tx']+['blog/'+b for b in ('landscape-design-cost-austin-tx','gas-vs-wood-fire-pit-austin-tx','gravel-landscaping-ideas-austin-tx','pool-landscaping-ideas-austin-tx','steel-planter-ideas','landscape-designer-austin-tx','landscape-design-build-austin-tx','backyard-design-austin-tx')]
s=rd('sitemap.xml')
for u in ch:
    s,k=re.subn(rf'(<loc>https://www\.redagaveatx\.com/{re.escape(u)}</loc>\s*<lastmod>)[^<]*',r'\g<1>2026-12-16',s); assert k==1,u
wr('sitemap.xml',s)
