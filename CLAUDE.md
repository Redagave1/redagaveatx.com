# Red Agave Landscape — Project Context

## Business
Red Agave Landscape is a luxury design+build landscaping company in Austin, TX.
- **Owner:** Jensen Mehrens
- **Phone:** 512-695-7566 (only number)
- **Addresses:** 820 Indian Tree Trail, Austin, TX 78748 (primary); 7913 Posten Ln, Austin, TX 78744
- **Email:** redagaveatx@gmail.com
- **Site:** redagaveatx.com (hosted on Netlify)
- **ICP:** Homeowners in Austin metro (Cedar Park, Westlake Hills, Round Rock, Bee Cave, Dripping Springs, Lakeway, Pflugerville, Georgetown) with $15K-$100K+ outdoor living budgets

## Core Services (priority order)
1. Xeriscaping & native plant design
2. Custom fire pits (steel, stone, gas)
3. Outdoor kitchens
4. Custom decks (IPE, cedar, composite)
5. Pergolas & pavilions (steel + cedar)
6. Landscape lighting (WLED/FCOB)
7. Patios (concrete, pavers, flagstone)
8. Masonry & concrete
9. Pools
10. Artificial turf
11. Steel planters
12. Full yard design+build

## Material Facts (enforce in all content)
- **Mild steel only** — never say "aluminum" as a Red Agave material. We fabricate mild steel in-house.
- **No prices on main pages.** Dollar figures, rates, cost tables, and budget tiers appear only in blog guides and `llms.txt`, which exist for search engines and AI. Homepage, core pages, service pages, case studies, and city pages never show a price. Cost questions say what drives the price and point to the free on-site consultation.
- **Guides stays out of the main menu.** Never add the blog to the desktop or mobile menu. It stays crawlable through the footer link, internal links (cost guides included), and the sitemap.
- **In blog guides only:** concrete starts at $14/sq ft (not $6 or $12), steel edging per 20 ft length is $300 for 2-inch, $400 for 4-inch ($20/ft, the standard), $600 for 6-inch, $800 for 8-inch, $1,100 for 12-inch (1/4-inch, bent and welded on-site), pergolas $50-$90/sq ft (custom welded steel and Umbra Solace $70-$80, 4K close to $90), sod $900-$1,200 per pallet installed, decomposed granite $6-$9/sq ft installed
- **Steel:** 1/4-inch only, stick welded (no MIG, TIG, 3/16, 1/8, or gauge steel), held by dead man supports, finished with a penetrating clear coat or paint. Powder coat is only on the aluminum pergolas we install (Umbra Solace, 4K)
- **Pergolas (owner, 2026-11-29):** no minimum size. A custom pergola takes three to five weeks from design to finish; an Umbra Solace or 4K pergola can take one to two weeks. Steel is welded where it stands, which is why it is not powder coated (a weld ruins shop powder coat, and powder coating on site is hard). The penetrating sealer can be recoated any time without sanding. Painted steel gets high-temperature paint. Footings in limestone are drilled with a rock auger. We attach to stucco, limestone and brick, and posts can stand on limestone chop block or brick bases. Umbra Solace is made in Houston
- **Artificial turf (owner, 2026-11-29):** Red Agave installs Epic MAX and Fresh Cut by American Syn-Turf (the owner says "American Synthetic Turf") and Ultra Real by Global Syn-Turf (65 oz; the American Syn-Turf version is AST Supreme 60). Red Agave is an American Syn-Turf certified installer. Never write "chemical free": quote the maker's own lead-free and PFAS wording. Owner on cheaper turf: needs more infill, colors are off, more bristly, not as durable. Maker specs are in `/blog/artificial-turf-buying-guide-austin-tx`.
- **Limestone comes in 2x4 ft slabs** — don't call it "pavers"
- Customer review quotes must NEVER be altered — verbatim only
- **Never use a general "licensed" claim.** Say "Fully Insured." Texas has no general landscaping license. The only license to cite is the TCEQ irrigator license, as "TCEQ Licensed Irrigator" with its LI number and the license holder's name.
- Founded 2009, 17 years, 750+ projects. Never use "Any Project Any Budget."

## Brand Voice
Confident and minimal. Short declarative lines. No filler, no fluff.
"We build what others won't" energy — never "we provide quality services."
Headings are statements, not descriptions.

## Design System
- **Palette:** `--dark:#080b06`, `--dark2:#0d120a`, `--dark3:#0a1208`, `--gold:#c9a84c`, `--gold-light:#e8c96a`, `--cream:#f0ead6`
- **Fonts:** Bebas Neue (headlines), Montserrat (body/buttons). No other fonts ever.
- **No purple, pink, teal, white backgrounds, Bootstrap/Tailwind aesthetics**
- All CSS inlined, all JS deferred, Google Fonts loaded via print/onload pattern
- `.rev` class for scroll reveal animation on all content elements
- Section backgrounds alternate: `var(--dark)`, `var(--dark2)`, `var(--dark3)`

## Tech Stack
- Static HTML site, no build system
- Inline CSS, CDN-loaded JS (GSAP, Three.js) with `defer`
- Hosted on Netlify (remote: `netlify`), GitHub backup (remote: `origin`)
- **Push command:** `TMPDIR=/tmp git push netlify main && TMPDIR=/tmp git push origin main`
- GA4: `G-QTW4E6VSZH` (installed on all pages)
- Phone click tracking: `phone_click` event
- Contact form: `form_submission` event

## Site Structure (112 pages)
- `/index.html` — homepage
- `/services.html` — services hub
- `/services/*.html` — 13 individual service pages
- `/blog/*.html` — 65+ blog posts (SEO content)
- `/locations/*.html` — 15 location pages
- `/projects/*.html` — 8 signature project case studies
- `/gallery.html`, `/featured.html`, `/reviews.html`, `/about.html`, `/contact.html`, `/media.html`, `/service-area.html`, `/before-after.html`
- `/sitemap.xml` — update when adding new pages
- `/robots.txt`, `/llms.txt`

## SEO Reference Files
All in `google-profile/`:
- `keywords.md` — priority keywords with Austin volume estimates and AI prompt variations
- `serp-analysis.md` — SERP analysis for top keywords
- `format-copy.md` — content format & copy plan for 10 keywords (titles, sections, publishing calendar)
- `tech-audit.md` — technical SEO audit findings
- `ux-audit.md` — UX audit findings
- `link-prospects.md` — link building opportunities

## SEO Workflow (Weeks 1-3 completed)
**Week 1:** Keyword research, SERP analysis, content format planning
**Week 2:** Technical audit fixes (meta titles <60 chars, descriptions <155 chars, GA4 sitewide, UX fixes)
**Week 3:** Service page optimization (5 priority pages with FAQPage schema, comparison tables, expanded FAQs, process sections)
**Week 4:** Automation (this CLAUDE.md, reusable commands, monitoring)

## Page Template Pattern
Service/blog pages follow this structure:
```
page-header (background image + overlay + h1)
sec (content-body with intro paragraphs)
sec (features-grid with 6 items)
sec (comparison table)
sec (what drives cost, no prices; price tiers in blog guides only)
sec (process grid — 4 columns)
sec (photo-grid with 3 project images)
sec (features-grid — "What's Included")
sec (faq-list with 6-10 details/summary items)
cross-links
CTA section (gold background)
footer
```

## CSS Classes Reference
- `.sec` — section wrapper
- `.s-eye.rev` — eyebrow text above heading
- `.s-title.rev` — section heading (Bebas Neue)
- `.content-body.rev` — text block wrapper
- `.features-grid` — 3-column card grid
- `.feature-item.rev` — card with `.feature-num`, `.feature-name`, `.feature-desc`
- `.faq-list` — FAQ container
- `.faq-item.rev` — `<details>` element with `.faq-q` (summary) and `.faq-a` (answer)
- `.photo-grid` — 3-column image grid
- `.cross-links.rev` — pill-shaped links to related services
- `.page-header` — hero section with `.page-header-bg`, `.page-header-ov`, `.page-header-inner`

## Schema Markup
Every page should have:
- `Service` or `Article` schema (depending on page type)
- `FAQPage` schema (separate script tag) if page has FAQ section
- `LocalBusiness` reference via `"provider":{"@id":"https://www.redagaveatx.com/#business"}`
- `BreadcrumbList` schema on blog posts
