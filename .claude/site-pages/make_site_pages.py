#!/usr/bin/env python3
"""Build /suppliers and /work-with-us from the Our Process page shell.

Run from the repo root:  python3 -I .claude/site-pages/make_site_pages.py
Both pages stay out of the main menu (Jensen, 2026-12-14). They are linked from the
About page and from each other, and they are in sitemap.xml.

Suppliers come from suppliers.json. Jensen names each supplier; the description comes
only from the supplier's own site or from Jensen. Never put prices on the page.

WORK_FORM_LIVE: the upload form posts to the "Booking" Google Apps Script. That script
has to carry the additions in booking-script-additions.gs first, or a submission is
lost without a trace. Leave this False until the script is updated and tested.
"""
import json, re, html, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://www.redagaveatx.com'
WORK_FORM_LIVE = False

shell = open(os.path.join(ROOT, 'process.html'), encoding='utf-8').read()
MAILTO = re.search(r'href="(mailto:[^"?]+)"', shell).group(1)          # the address already in the footer
SCRIPT_URL = re.search(r"var SCRIPT_URL = '([^']+)'", open(os.path.join(ROOT, 'contact.html'), encoding='utf-8').read()).group(1)


def plain(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def page(slug, title, desc, og_title, header_img, eyebrow, h1, sub, body, extra_css, schema, tail_script=''):
    t = shell
    url = f'{SITE}/{slug}'
    assert len(title) <= 60, (slug, len(title))
    assert 120 <= len(desc) <= 155, (slug, len(desc))
    t = t.replace('images/projects/blazyk/court-fire-pit-benches-1200.webp', header_img)
    t = re.sub(r'<title>.*?</title>', f'<title>{title}</title>', t, count=1, flags=re.S)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', t, count=1)
    t = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, count=1)
    t = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{og_title}">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', t, count=1)
    t = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', t, count=1)
    # replace the three JSON-LD blocks of the shell with this page's own
    blocks = list(re.finditer(r'<script type="application/ld\+json">.*?</script>\n?', t, flags=re.S))
    assert len(blocks) == 3, len(blocks)
    ld = ''.join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + '</script>\n' for s in schema)
    t = t[:blocks[0].start()] + ld + t[blocks[-1].end():]
    # page-specific css goes after the shell's own page css
    i = t.index('</style>', t.index('.pg-sec{'))
    t = t[:i] + extra_css + t[i:]
    # main content
    a = t.index('<main>'); b = t.index('</main>')
    main = f'''<main>
<div class="page-header">
  <div class="page-header-bg" id="ph-bg"></div>
  <div class="page-header-ov"></div>
  <div class="page-header-inner">
    <div class="page-eyebrow">{eyebrow}</div>
    <h1 class="page-title">{h1}</h1>
    <p class="page-sub">{sub}</p>
  </div>
</div>

<div class="about-body">
{body}
</div>
'''
    t = t[:a] + main + t[b:]
    if tail_script:
        i = t.rindex('<!-- MOBILE CTA BUTTON')
        t = t[:i] + tail_script + '\n' + t[i:]
    assert 'Our Process' not in t and '/process"' not in t.split('<main>')[0].split('ld+json')[0], slug
    open(os.path.join(ROOT, f'{slug}.html'), 'w', encoding='utf-8').write(t)
    words = len(plain(t[t.index('<main>'):t.index('</main>')]).split())
    print(f'{slug}.html  title {len(title)}  description {len(desc)}  words {words}')


def crumbs(name, slug):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{slug}"}]}


def webpage(name, slug, desc, img):
    return {"@context": "https://schema.org", "@type": "WebPage", "@id": f"{SITE}/{slug}#webpage", "url": f"{SITE}/{slug}",
            "name": name, "description": desc, "about": {"@id": f"{SITE}/#business"},
            "isPartOf": {"@type": "WebSite", "name": "Red Agave Landscape", "url": f"{SITE}/"},
            "primaryImageOfPage": f"{SITE}/{img}"}


def faq_html(faqs):
    return ''.join(f'<div class="faq-item"><h3 class="faq-q">{q}</h3><p class="faq-a">{a}</p></div>' for q, a in faqs)


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs]}


# ───────────────────────── suppliers ─────────────────────────
data = json.load(open(os.path.join(HERE, 'suppliers.json'), encoding='utf-8'))
all_sup = [s for g in data['groups'] for s in g['suppliers']]
cards = ''
for g in data['groups']:
    cards += f'\n<div class="pg-sec rev">\n<div class="pg-eye">Suppliers</div>\n<h2>{g["title"]}</h2>\n'
    for s in g['suppliers']:
        chips = ''.join(f'<li>{x}</li>' for x in s['supplies'])
        cards += f'''<div class="sup-card">
  <div class="pg-tag">{s["tag"]}</div>
  <h3>{s["name"]}</h3>
  <p>{s["about"]}</p>
  <ul class="sup-list" aria-label="What {s["name"]} supplies">{chips}</ul>
  <a class="pg-link" href="{s["url"]}" target="_blank" rel="noopener">Visit {s["site_label"]} &rarr;</a>
</div>
'''
    cards += '</div>\n'

first = all_sup[0]
sup_faqs = [
    ('Who supplies the decorative pebbles Red Agave builds with?',
     f'{first["name"]} is one of our stone suppliers. It is a veteran-owned direct importer of Mexican beach pebbles with a warehouse in Anaheim, California.'),
    ('Who installs the materials?',
     'Our own crew. Every Red Agave Landscape project is designed by the owner and built by our own crew in the Austin area.'),
    ('How does a supplier get in touch with Red Agave?',
     'Call or text <a href="sms:5126957566">(512) 695-7566</a> and tell us what you make or sell.'),
]
sup_desc = ('The suppliers Red Agave Landscape builds with in Austin, TX, starting with Oasis Stoneworks for Mexican beach pebbles, '
            'each with a link to its own site.')
sup_body = f'''
<div class="pg-sec rev">
<h2>Who Supplies Red Agave's Materials?</h2>
<div class="pg-answer"><strong>Red Agave Landscape builds with materials from the suppliers on this page.</strong> Each one is listed with what it supplies, where it is based, and a link to its own site, so you can look at the material yourself. We add suppliers to this list as we go. Every project is designed by the owner and built by our own crew in Austin, TX.</div>
</div>
{cards}
<div class="pg-sec rev">
<h2>See the Materials in Finished Yards</h2>
<p>The best way to judge a material is to see it built. Our <a href="featured">signature projects</a> and <a href="gallery">gallery</a> show stone, steel, turf, and light in finished Austin yards, and our <a href="services">services</a> pages explain how each part is built.</p>
</div>

<div class="pg-sec rev">
<h2>For Suppliers</h2>
<p>If you make or sell a material we should know about, call or text <strong><a href="sms:5126957566">(512) 695-7566</a></strong> and tell us what it is.</p>
<p>Looking for work instead? See <a href="work-with-us">Work With Us</a>.</p>
</div>

<div class="pg-sec rev">
<h2>Supplier Questions</h2>
{faq_html(sup_faqs)}
</div>
'''
sup_css = '''
.sup-card{border:1px solid rgba(201,168,76,0.16);border-top:2px solid var(--gold);background:rgba(201,168,76,0.03);padding:32px 34px;margin-top:20px}
.sup-card h3{font-family:'Bebas Neue',Impact,sans-serif;font-weight:400;font-size:34px;letter-spacing:1.5px;line-height:1.05;color:var(--cream);margin-bottom:14px}
.about-body .sup-card p{margin-bottom:16px}
.about-body ul.sup-list{list-style:none;margin:0 0 6px;display:flex;flex-wrap:wrap;gap:8px}
.about-body ul.sup-list li{margin:0;border:1px solid rgba(240,234,214,0.14);border-radius:9999px;padding:7px 16px;font-size:10px;letter-spacing:2px;text-transform:uppercase;line-height:1.4;color:rgba(240,234,214,0.6)}
@media(max-width:768px){.sup-card{padding:24px 20px}.sup-card h3{font-size:28px}}
'''
sup_img = 'images/projects/padua/zoom-triangle-pavers-obsidian-gravel-1125.webp'
page('suppliers', 'Our Suppliers | Landscape Materials | Red Agave', sup_desc,
     'Our Suppliers | Red Agave Landscape, Austin TX', sup_img,
     'Materials &middot; Austin, Texas', 'Our Suppliers', 'The companies behind the stone and materials in our projects.',
     sup_body, sup_css,
     [webpage('Our Suppliers', 'suppliers', sup_desc, sup_img), crumbs('Our Suppliers', 'suppliers'),
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Red Agave Landscape suppliers",
       "itemListElement": [{"@type": "ListItem", "position": i + 1,
                            "item": {"@type": "Organization", "name": s['name'], "url": s['url']}} for i, s in enumerate(all_sup)]},
      faq_schema(sup_faqs)])

# ───────────────────────── work with us ─────────────────────────
work_faqs = [
    ('How do I show Red Agave my work?',
     ('Fill in the form on this page and add photos of projects you built yourself. ' if WORK_FORM_LIVE else
      'Text photos of projects you built yourself to <a href="sms:5126957566">(512) 695-7566</a>, with your name and the kind of work you do. ')
     + 'Everything you send goes to the owner.'),
    ('What photos should I send?',
     'Photos of finished work you did with your own hands: welds, stone, concrete, decks, pergolas, planting, or lighting. A few clear photos of one job tell us more than many photos of different jobs.'),
    ('What kind of work does Red Agave do?',
     'Red Agave Landscape designs and builds landscapes in the Austin area: welded steel, stone, concrete, decks and pergolas, fire and water features, lighting, planting, and turf. See our <a href="featured">signature projects</a>.'),
]
work_desc = ('Looking for landscape construction work in Austin, TX? Send Red Agave Landscape your details and photos of the projects you have built.')
trades = ['Welding &amp; Steel', 'Stone &amp; Masonry', 'Concrete', 'Decks &amp; Carpentry', 'Planting', 'Lighting', 'Equipment Operator', 'Turf &amp; Sod', 'Design &amp; CAD', 'Other']
form = f'''
<form id="wk-form" novalidate>
  <div class="wk-row">
    <div class="wk-field"><label for="wk-name">Full name *</label><input type="text" id="wk-name" autocomplete="name" required></div>
    <div class="wk-field"><label for="wk-phone">Phone *</label><input type="tel" id="wk-phone" autocomplete="tel" required></div>
  </div>
  <div class="wk-row">
    <div class="wk-field"><label for="wk-email">Email</label><input type="email" id="wk-email" autocomplete="email"></div>
    <div class="wk-field"><label for="wk-city">City you live in</label><input type="text" id="wk-city" autocomplete="address-level2"></div>
  </div>
  <div class="wk-field wk-trap" aria-hidden="true"><label for="wk-company">Company</label><input type="text" id="wk-company" tabindex="-1" autocomplete="off"></div>
  <div class="wk-q">
    <span class="wk-q-label">Kind of work you do <span>(pick all that apply)</span></span>
    <div class="wk-opts" role="group" aria-label="Kind of work you do">{''.join(f'<button type="button" class="wk-opt" aria-pressed="false">{x}</button>' for x in trades)}</div>
  </div>
  <div class="wk-row">
    <div class="wk-field"><label for="wk-years">Years doing this work</label><select id="wk-years"><option value="">Choose</option><option>Under 2 years</option><option>2 to 5 years</option><option>5 to 10 years</option><option>Over 10 years</option></select></div>
    <div class="wk-field"><label for="wk-link">Link to more of your work</label><input type="url" id="wk-link" placeholder="Instagram, website, or album"></div>
  </div>
  <div class="wk-field"><label for="wk-about">Tell us about the projects in your photos</label><textarea id="wk-about" rows="4"></textarea></div>
  <div class="wk-upload">
    <input type="file" id="wk-files" multiple accept="image/*,.heic,.pdf" aria-label="Photos of projects you have done">
    <div class="wk-upload-title">Add Photos of Your Work</div>
    <div class="wk-upload-sub">Up to 10 photos &middot; JPG, PNG, HEIC, or PDF</div>
    <div class="wk-preview" id="wk-preview"></div>
  </div>
  <p class="wk-note">Send only photos of work you did yourself.</p>
  <button type="submit" class="wk-submit" id="wk-submit">Send My Work &rarr;</button>
  <p class="wk-done" id="wk-done" role="status" hidden>Received. Thank you. If your work fits what we build, we will call or text you.</p>
</form>
'''
fallback = f'''
<div class="wk-send">
  <div class="pg-tag">Send Your Work</div>
  <h3>Text Your Photos to (512) 695-7566</h3>
  <p>Add your name and the kind of work you do. You can also <a href="{MAILTO}?subject=Work%20with%20Red%20Agave">email your photos</a>.</p>
  <a class="wk-btn" href="sms:5126957566">Text Us Your Work &rarr;</a>
</div>
'''
work_body = f'''
<div class="pg-sec rev">
<h2>Looking for Work in Landscape Construction?</h2>
<div class="pg-answer"><strong>Red Agave Landscape designs and builds landscapes in Austin, TX with its own crew.</strong> If you weld, set stone, pour concrete, build decks, plant, or run equipment, show us what you have built. Send your name, your phone number, and photos of projects you did yourself. Everything you send goes to the owner.</div>
</div>

<div class="pg-sec rev">
<div class="pg-eye">What to Send</div>
<h2>Show Us Projects You Have Done</h2>
<ul>
<li><strong>Your name and phone number,</strong> so we can call or text you.</li>
<li><strong>The kind of work you do,</strong> and how long you have done it.</li>
<li><strong>Photos of finished work</strong> you did with your own hands.</li>
<li><strong>A link</strong> to more of your work, if you have one.</li>
</ul>
{form if WORK_FORM_LIVE else fallback}
</div>

<div class="pg-sec rev">
<div class="pg-eye">The Standard</div>
<h2>What We Build</h2>
<p>Look at the work before you write. Our <a href="featured">signature projects</a> show the level we build to: <a href="services/steel-retaining-walls-austin-tx">welded steel walls</a> and planters, <a href="services/fire-pits-austin-tx">fire pits</a>, water features, <a href="services/pergolas-austin-tx">pergolas</a>, decks, lighting, planting, and turf. The <a href="gallery">gallery</a> has more.</p>
<p>Do you sell materials instead? See <a href="suppliers">Our Suppliers</a>.</p>
</div>

<div class="pg-sec rev">
<h2>Questions</h2>
{faq_html(work_faqs)}
</div>
'''
work_css = '''
.wk-send{border:1px solid rgba(201,168,76,0.16);border-top:2px solid var(--gold);background:rgba(201,168,76,0.03);padding:32px 34px;margin-top:28px}
.wk-send h3{font-family:'Bebas Neue',Impact,sans-serif;font-weight:400;font-size:32px;letter-spacing:1.5px;line-height:1.05;color:var(--cream);margin-bottom:12px}
.about-body a.wk-btn,.wk-submit{display:inline-block;background:var(--gold);color:var(--dark);border:none;border-radius:9999px;padding:16px 38px;font-family:'Montserrat',sans-serif;font-size:10px;font-weight:700;letter-spacing:3px;text-transform:uppercase;cursor:pointer;transition:transform .25s,background .25s}
.about-body a.wk-btn:hover,.wk-submit:hover{background:var(--gold-light);transform:translateY(-2px)}
#wk-form{margin-top:32px}
.wk-row{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.wk-field{margin-bottom:18px}
.wk-field label,.wk-q-label{display:block;font-size:10px;letter-spacing:3px;text-transform:uppercase;color:var(--gold);margin-bottom:8px}
.wk-q-label span{color:rgba(240,234,214,0.35);letter-spacing:1px}
.wk-field input,.wk-field textarea,.wk-field select{width:100%;background:rgba(240,234,214,0.03);border:1px solid rgba(240,234,214,0.16);color:var(--cream);font-family:'Montserrat',sans-serif;font-size:15px;padding:14px 14px;outline:none;border-radius:0;-webkit-appearance:none}
.wk-field input:focus,.wk-field textarea:focus,.wk-field select:focus{border-color:var(--gold)}
.wk-field select option{background:#0d120a}
.wk-trap{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.wk-q{margin:6px 0 24px}
.wk-opts{display:flex;flex-wrap:wrap;gap:8px}
.wk-opt{background:transparent;font-family:'Montserrat',sans-serif;font-size:10px;letter-spacing:2px;text-transform:uppercase;padding:10px 18px;border:1px solid rgba(240,234,214,0.16);border-radius:9999px;cursor:pointer;color:rgba(240,234,214,0.55);transition:all .2s}
.wk-opt:hover,.wk-opt.on{border-color:var(--gold);color:var(--gold);background:rgba(201,168,76,0.07)}
.wk-upload{position:relative;border:1px dashed rgba(201,168,76,0.35);padding:30px 20px;text-align:center;margin-top:6px}
.wk-upload input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer}
.wk-upload-title{font-family:'Bebas Neue',Impact,sans-serif;font-size:24px;letter-spacing:2px;color:var(--cream)}
.wk-upload-sub{font-size:10px;letter-spacing:2px;text-transform:uppercase;color:rgba(240,234,214,0.4);margin-top:6px}
.wk-preview{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:14px}
.wk-preview span{font-size:11px;color:var(--gold);border:1px solid rgba(201,168,76,0.25);padding:5px 10px}
.about-body .wk-note{font-size:12px;color:rgba(240,234,214,0.45);margin:12px 0 22px}
.about-body .wk-done{margin-top:20px;color:var(--cream);border-left:3px solid var(--gold);padding:14px 18px;background:rgba(201,168,76,0.06)}
@media(max-width:768px){.wk-row{grid-template-columns:1fr;gap:0}.wk-send{padding:24px 20px}.wk-send h3{font-size:26px}}
'''
work_js = '''<script>
(function(){
  var form=document.getElementById('wk-form'); if(!form) return;
  var SCRIPT_URL='%s';
  var $=function(id){return document.getElementById(id)};
  form.querySelectorAll('.wk-opt').forEach(function(b){b.addEventListener('click',function(){var on=b.classList.toggle('on');b.setAttribute('aria-pressed',on?'true':'false')})});
  var input=$('wk-files'),prev=$('wk-preview');
  input.addEventListener('change',function(){prev.innerHTML='';Array.from(input.files).slice(0,10).forEach(function(f){var s=document.createElement('span');s.textContent=f.name;prev.appendChild(s)})});
  function raw(file){return new Promise(function(res,rej){var r=new FileReader();r.onload=function(){var s=String(r.result||''),i=s.indexOf(',');res({name:file.name,type:file.type||'application/octet-stream',data:i>=0?s.slice(i+1):s})};r.onerror=rej;r.readAsDataURL(file)})}
  // Phone photos are large. Shrink them in the browser so ten photos fit in one email.
  function shrink(file){
    if(!/^image\\/(jpeg|png|webp)$/.test(file.type)) return raw(file);
    return new Promise(function(res){
      var url=URL.createObjectURL(file),img=new Image();
      img.onload=function(){
        try{
          var m=2000,k=Math.min(1,m/Math.max(img.naturalWidth,img.naturalHeight)),c=document.createElement('canvas');
          c.width=Math.round(img.naturalWidth*k);c.height=Math.round(img.naturalHeight*k);
          c.getContext('2d').drawImage(img,0,0,c.width,c.height);
          var s=c.toDataURL('image/jpeg',0.85);URL.revokeObjectURL(url);
          res({name:file.name.replace(/\\.[^.]+$/,'')+'.jpg',type:'image/jpeg',data:s.slice(s.indexOf(',')+1)});
        }catch(e){URL.revokeObjectURL(url);raw(file).then(res)}
      };
      img.onerror=function(){URL.revokeObjectURL(url);raw(file).then(res)};
      img.src=url;
    });
  }
  form.addEventListener('submit',function(e){
    e.preventDefault();
    var btn=$('wk-submit');
    if(!$('wk-name').value.trim()||!$('wk-phone').value.trim()){alert('Please add your name and phone number.');return}
    var files=Array.from(input.files||[]);
    if(files.length>10){alert('Please send 10 photos or fewer.');return}
    for(var i=0;i<files.length;i++){if(files[i].size>20*1024*1024){alert('"'+files[i].name+'" is too large. Please send a smaller file.');return}}
    btn.disabled=true;btn.textContent='Sending...';
    Promise.all(files.map(shrink)).then(function(payload){
      var total=payload.reduce(function(n,f){return n+f.data.length},0);
      if(total>30*1024*1024){btn.disabled=false;btn.innerHTML='Send My Work &rarr;';alert('These files are too large together. Please send fewer photos.');return}
      var data={formType:'work',name:$('wk-name').value,phone:$('wk-phone').value,email:$('wk-email').value,city:$('wk-city').value,company:$('wk-company').value,
        trades:Array.from(form.querySelectorAll('.wk-opt.on')).map(function(b){return b.textContent}).join(', '),
        years:$('wk-years').value,link:$('wk-link').value,about:$('wk-about').value,files:payload};
      return fetch(SCRIPT_URL,{method:'POST',mode:'no-cors',body:JSON.stringify(data),headers:{'Content-Type':'text/plain'}}).then(function(){
        btn.textContent='Sent';$('wk-done').hidden=false;
        if(window.gtag)gtag('event','form_submission',{event_category:'contact',event_label:'work_inquiry',value:1});
      });
    }).catch(function(){btn.disabled=false;btn.innerHTML='Send My Work &rarr;';alert('Could not send. Please text your photos to 512-695-7566.')});
  });
})();
</script>''' % SCRIPT_URL
work_img = 'images/projects/east-austin-steel-boulders/02-steel-edging-through-boulders-install-1200.webp'
page('work-with-us', 'Work With Us | Landscape Jobs in Austin | Red Agave', work_desc,
     'Work With Us | Red Agave Landscape, Austin TX', work_img,
     'Careers &middot; Austin, Texas', 'Work With Us', 'Show us what you have built.',
     work_body, work_css,
     [webpage('Work With Us', 'work-with-us', work_desc, work_img), crumbs('Work With Us', 'work-with-us'), faq_schema(work_faqs)],
     work_js if WORK_FORM_LIVE else '')
