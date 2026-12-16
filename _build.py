#!/usr/bin/env python3
"""Generate every page of hirehybryd.com 2.0 from _site.py (and _posts.py for the blog).
Run from the repo root:  python3 _build.py
Outputs: index.html, partners.html, professionals.html, our-story.html, pricing.html, stories.html,
industries/*.html, talent/*.html, privacy-policy.html, terms-of-use.html, 404.html, blog/*, sitemap.xml, llms.txt
"""
import html as H, json, os, re, datetime
from _site import *
from _posts import POSTS

TODAY = datetime.date.today().isoformat()
MANIFEST = json.load(open("videos/manifest.json")) if os.path.exists("videos/manifest.json") else {}
INDUSTRY_BY = {i["slug"]: i for i in INDUSTRIES}
COUNTRY_BY = {c["slug"]: c for c in COUNTRIES}
PAGES = []  # (path, lastmod, priority) for the sitemap

ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
QM = '<svg class="qm" width="28" height="22" viewBox="0 0 28 22" fill="currentColor" aria-hidden="true"><path d="M0 22V12.4C0 5.3 3.8 1.2 11.5 0l1.3 3.2c-3.8.9-5.9 3-6.2 6.2H12V22H0zm16 0V12.4C16 5.3 19.8 1.2 27.5 0l1.3 3.2c-3.8.9-5.9 3-6.2 6.2H28V22H16z"/></svg>'
GRAD = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 3 2 8l10 5 10-5-10-5zM6 10v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/></svg>'
MARK = open("images/v2/mark-inline.svg").read().strip()
WORDMARK = open("images/v2/wordmark-inline.svg").read().strip()
MARK_BODY = re.sub(r"<circle[^>]*/>", "", MARK)
PLAY = '<svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>'

def esc(s): return H.escape(str(s), quote=True)
def img(name, alt="", attrs=""): return f'<img src="/images/v2/{name}" alt="{esc(alt)}" loading="lazy" decoding="async" {attrs}>'

# ---------------------------------------------------------------- JSON-LD entities
PERSON_RUSSELL = {"@type": "Person", "@id": SITE + "/#russell", "name": "Russell Mathias", "jobTitle": "Founder and CEO", "url": SITE + "/our-story",
                  "image": SITE + "/images/v2/russell.png", "worksFor": {"@id": SITE + "/#organization"}, "sameAs": [LINKEDIN]}
ORG = {"@type": "Organization", "@id": SITE + "/#organization", "name": "Hybryd", "legalName": "Hybryd LLC", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/images/logo-group-120.png"}, "image": SITE + "/images/og-image.png",
       "description": f"International remote staffing agency connecting U.S. small businesses with vetted, full-time professionals based in {COUNTRIES_LINE}, for office operations, customer support, and administrative roles. ${RATE_HOUR} an hour flat, employer of record and payroll included.",
       "foundingDate": "2023", "founder": {"@id": SITE + "/#russell"}, "areaServed": {"@type": "Country", "name": "United States"},
       "address": {"@type": "PostalAddress", "addressRegion": "UT", "addressCountry": "US"},
       "email": EMAIL, "sameAs": [FACEBOOK, INSTAGRAM, LINKEDIN, DENTERRA],
       "knowsAbout": ["Remote staffing", "Employer of record", "Philippines", "Nigeria", "Kenya", "Mexico", "Colombia", "Brazil", "Virtual assistants", "Customer support outsourcing"],
       "makesOffer": {"@type": "Offer", "@id": SITE + "/pricing#offer", "name": "Full-time remote team member", "price": str(RATE_HOUR), "priceCurrency": "USD",
                      "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(RATE_HOUR), "priceCurrency": "USD", "unitText": "hour", "referenceQuantity": {"@type": "QuantitativeValue", "value": 1, "unitCode": "HUR"}},
                      "url": SITE + "/pricing", "availability": "https://schema.org/InStock"}}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Hybryd", "publisher": {"@id": SITE + "/#organization"}}

def crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate([("Home", "/")] + list(items))]}

def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a, *_ in items]}

def video_ld(slot_id, page_path):
    v = VIDEOS[slot_id]; m = MANIFEST.get(v["file"])
    if not m: return None
    p = PEOPLE[v["who"]]
    d = {"@type": "VideoObject", "@id": f"{SITE}{page_path}#video-{v['file']}", "name": v["title"], "description": v["quote"],
         "thumbnailUrl": SITE + f"/videos/posters/{v['file']}.jpg", "uploadDate": m.get("uploadDate", TODAY), "duration": f"PT{m.get('sec', v['sec'])}S",
         "contentUrl": VIDEO_BASE + v["file"] + ".mp4", "publisher": {"@id": SITE + "/#organization"}, "inLanguage": "en-US"}
    if m.get("transcript"): d["transcript"] = m["transcript"]
    return d

# ---------------------------------------------------------------- components
def vslot(slot_id, mode="card", page_path="/"):
    """mode: card (video or quote card), wide (video left, quote right), mini (compact quote)"""
    v = VIDEOS[slot_id]; p = PEOPLE[v["who"]]; m = MANIFEST.get(v["file"])
    line2 = ", ".join(x for x in [p["title"], p["company"]] if x)
    cap = f'<figcaption class="cap"><b>{esc(p["name"])}</b><span>{esc(line2)}</span></figcaption>'
    attr = f' <span class="small">{esc(v["attr"])}</span>' if v.get("attr") else ""
    quote = f'<blockquote>&ldquo;{esc(v["quote"])}&rdquo;{attr}</blockquote>'
    if m:
        poster = f"/videos/posters/{v['file']}.jpg"
        frame = (f'<div class="frame"><video preload="none" poster="{poster}" playsinline controls aria-label="{esc(v["title"])}">'
                 f'<source src="{VIDEO_BASE}{v["file"]}.mp4" type="video/mp4"></video>'
                 f'<button class="play" type="button" aria-label="Play: {esc(v["title"])}"><span>{PLAY}</span></button></div>')
        tr = f'<details><summary>Read transcript</summary><p>{esc(m["transcript"])}</p></details>' if m.get("transcript") else ""
        if mode == "wide":
            return f'<figure class="vslot wide" data-slot="{slot_id}">{frame}<div class="side">{QM}{quote}{cap}</div></figure>'
        return f'<figure class="vslot" data-slot="{slot_id}">{frame}{cap}{tr}</figure>'
    if mode == "wide":
        return f'<figure class="vslot wide quote-mode" data-slot="{slot_id}"><div class="side">{QM}{quote}{cap}</div></figure>'
    return f'<figure class="vslot quote-mode{" mini" if mode == "mini" else ""}" data-slot="{slot_id}">{QM}{quote}{cap}</figure>'

def nav(active="", dark=False):
    ind = "".join(f'<a href="/industries/{i["slug"]}">{esc(i["name"])}</a>' for i in INDUSTRIES)
    cty = "".join(f'<a href="/talent/{c["slug"]}">{esc(c["short"])}</a>' for c in COUNTRIES)
    def L(href, label, key, extra=""):
        return f'<a class="link{" active" if active == key else ""}" href="{href}">{label}{extra}</a>'
    caret = ' <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
    logo = "logo-white.svg" if dark else "logo-dark.svg"
    btn = "btn-light" if dark else "btn-primary"
    return f'''<header class="nav{" on-dark" if dark else ""}"><div class="wrap">
<a class="logo" href="/" aria-label="Hybryd home"><img src="/images/v2/{logo}" alt="Hybryd" width="120" height="28"></a>
<nav aria-label="Main"><ul>
<li>{L("/partners", "For businesses", "partners", caret)}<div class="menu"><span class="mh">By industry</span>{ind}<span class="mh">By country</span>{cty}<span class="mh">More</span><a href="/pricing">Pricing</a><a href="/stories">Client stories</a></div></li>
<li>{L("/professionals", "For professionals", "professionals")}</li>
<li>{L("/pricing", "Pricing", "pricing")}</li>
<li>{L("/our-story", "Our story", "our-story")}</li>
<li>{L("/blog/", "Blog", "blog")}</li>
</ul></nav>
<a class="btn {btn} btn-sm cta" href="{BOOK}">Book a call</a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav" onclick="var m=document.getElementById('mnav');m.classList.toggle('open');this.setAttribute('aria-expanded',m.classList.contains('open'))"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div></header>
<div class="mnav" id="mnav"><a href="/partners">For businesses</a><div class="sub">{ind}{cty}</div><a href="/professionals">For professionals</a><a href="/pricing">Pricing</a><a href="/stories">Client stories</a><a href="/our-story">Our story</a><a href="/blog/">Blog</a><a href="{BOOK}" class="btn btn-primary" style="margin-top:20px;display:inline-flex;border:0">Book a call</a></div>'''

def footer():
    posts = sorted(POSTS, key=lambda x: x["date"], reverse=True)[:3]
    res = "".join(f'<a href="/blog/{p["slug"]}">{esc(p["title"])}</a>' for p in posts)
    ind = "".join(f'<a href="/industries/{i["slug"]}">{esc(i["name"])}</a>' for i in INDUSTRIES[:5])
    cty = "".join(f'<a href="/talent/{c["slug"]}">{esc(c["short"])}</a>' for c in COUNTRIES)
    return f'''<footer class="footer"><div class="wrap" style="padding:0">
<div class="cols">
<div class="col" style="gap:16px;max-width:360px"><img src="/images/v2/logo-white.svg" alt="Hybryd" width="120" height="28" style="align-self:flex-start">
<p class="small" style="color:var(--on-dark)">International remote staffing for U.S. small businesses. Full-time team members from {COUNTRIES_LINE}. ${RATE_HOUR} an hour flat, HR and payroll included.</p>
<span style="display:inline-flex;align-items:center;gap:8px;font-size:13px;color:var(--on-dark)"><span style="color:var(--lav)">{GRAD}</span>Proud BYU-Pathway employer</span></div>
<div class="col"><span class="eyebrow">Company</span><a href="/partners">For businesses</a><a href="/professionals">For professionals</a><a href="/pricing">Pricing</a><a href="/stories">Client stories</a><a href="/our-story">Our story</a><a href="/blog/">Blog</a></div>
<div class="col"><span class="eyebrow">Industries</span>{ind}<span class="eyebrow" style="margin-top:8px">Talent by country</span>{cty}</div>
<div class="col"><span class="eyebrow">Contact</span><a href="{BOOK}">Book a call</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}" rel="noopener">LinkedIn</a><a href="{INSTAGRAM}" rel="noopener">Instagram</a><span class="eyebrow" style="margin-top:8px">Resources</span>{res}<a href="{DENTERRA}" rel="noopener">Denterra, dental staffing</a></div>
</div>
<div class="legal"><span>&copy; Hybryd LLC {datetime.date.today().year}</span><span style="display:flex;gap:20px"><a href="/privacy-policy">Privacy policy</a><a href="/terms-of-use">Terms of use</a></span></div>
</div></footer>
<script>document.querySelectorAll('.vslot .play').forEach(function(b){{b.addEventListener('click',function(){{var f=b.closest('.vslot'),v=f.querySelector('video');f.classList.add('playing');v.play();}});}});</script>'''

def head(title, desc, path, graph, og_type="website", noindex=False, image="/images/og-image.png"):
    url = SITE + path; t = esc(title); d = esc(desc)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else ''
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{t}</title><meta name="description" content="{d}"><meta name="viewport" content="width=device-width, initial-scale=1">{robots}
<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="Hybryd"><meta property="og:locale" content="en_US"><meta property="og:url" content="{url}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{SITE}{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{SITE}{image}">
<link rel="canonical" href="{url}"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/css/v2.css"><link rel="icon" href="/images/group-119.png"><link rel="apple-touch-icon" href="/images/logo-group-120.png">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script></head>'''

def page(path, outfile, title, desc, graph, body, active="", dark=False, noindex=False, og_type="website", priority="0.7"):
    html = head(title, desc, path, graph, og_type, noindex) + f'<body>{nav(active, dark)}<main>{body}</main>{footer()}</body></html>'
    os.makedirs(os.path.dirname(outfile) or ".", exist_ok=True)
    open(outfile, "w", encoding="utf-8").write(html)
    if not noindex: PAGES.append((path, priority))

def faq_block(items, page_path="/"):
    out = []
    for q, a, *rest in items:
        slot = rest[0] if rest else None
        vid = vslot(slot, "card", page_path) if slot else ""
        out.append(f'<details><summary><h3 style="font-size:18px;font-weight:600">{esc(q)}</h3></summary><div class="a"><p>{a}</p>{vid}</div></details>')
    return f'<div class="faq">{"".join(out)}</div>'

def cta_box(h2, p, buttons, slot=None, bg="dark", page_path="/"):
    extra = vslot(slot, "card", page_path) if slot else ""
    cls = {"dark": "dark", "teal": "on-teal"}[bg]
    return f'<section class="sec" style="padding-top:0"><div class="wrap" style="padding:0"><div class="ctabox {cls}"><h2 class="h-m">{h2}</h2><p>{p}</p><div class="row" style="justify-content:center">{buttons}</div>{extra}</div></div></section>'

def logo_band():
    imgs = "".join(img(f, n, 'height="34"') for n, f in CLIENTS)
    ghost = "".join(f'<img src="/images/v2/{f}" alt="" aria-hidden="true" loading="lazy" height="34">' for n, f in CLIENTS)
    return f'<section class="band on-xl" aria-label="Companies we work with"><div class="wrap" style="width:100%"><span class="eyebrow" style="color:var(--muted)">Companies we work with</span></div><div class="marquee-wrap"><div class="marquee">{imgs}{ghost}</div></div></section>'

def quote_card(name, text, line2=""):
    l2 = f"<span>{esc(line2)}</span>" if line2 else ""
    return f'<figure class="quote">{QM}<blockquote>{esc(text)}</blockquote><figcaption><b>{esc(name)}</b>{l2}</figcaption></figure>'

def flags(names): return '<span class="flags" aria-label="' + ", ".join(names) + '">' + "".join(FLAGS[n] for n in names) + "</span>"

def comparison_table():
    return f'''<table class="cmp"><thead><tr><th>Monthly cost</th><th>Local office hire</th><th>Hybryd team member</th></tr></thead><tbody>
<tr><td>Wage</td><td>$3,200 to $4,200</td><td class="hy">Included</td></tr>
<tr><td>Employer payroll taxes, workers comp, unemployment</td><td>$400 to $700</td><td class="hy">Included</td></tr>
<tr><td>Health benefits</td><td>$0 to $600</td><td class="hy">Included</td></tr>
<tr><td>Recruiting, vetting, replacement if it does not work out</td><td>Your time, every time</td><td class="hy">Included</td></tr>
<tr><td>HR, payroll admin, international employment law</td><td>Yours</td><td class="hy">Hybryd, as employer of record</td></tr>
<tr><td>Ongoing coaching, weekly goal setting, community</td><td>Rarely</td><td class="hy">Included</td></tr>
</tbody><tfoot><tr><td>Total</td><td>$4,000 to $5,500+</td><td class="hy">${RATE_HOUR}/hr, about {RATE_MONTH_TXT}</td></tr></tfoot></table>
<p class="small" style="margin-top:12px">Local figures are typical U.S. small-business ranges for an office manager or customer support rep and exclude equipment, workspace, and turnover. Run your own numbers on a call; we will tell you if it does not pencil out.</p>'''

def related_industries(slugs):
    return '<div class="g3">' + "".join(f'<a class="card" href="/industries/{s}" style="padding:24px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:8px"><b>{esc(INDUSTRY_BY[s]["name"])}</b><span class="small">Roles, proof, and pricing for {esc(INDUSTRY_BY[s]["name"].lower())}.</span><span style="color:var(--purple);font-weight:600">Read more {ARROW}</span></a>' for s in slugs) + "</div>"

# ================================================================ HOME
def build_home():
    path = "/"
    hero = f'''<section class="sec" style="padding-top:88px;padding-bottom:72px;background:radial-gradient(900px 520px at 85% 0%, #e9e4fa 0%, rgba(233,228,250,0) 70%), #fff"><div class="wrap g-11-9" style="padding:0">
<div class="stack stack-l"><span class="eyebrow">International remote staffing agency</span><h1 class="h-xl" style="max-width:600px">Connecting and backing hybrid teams that thrive</h1>
<p class="lede" style="max-width:540px">Take the direct path to better office operations and scale with our career seeking international community of skilled, supported, English-speaking professionals.</p>
<div class="row"><a class="btn btn-primary" href="{BOOK}">Book a call {ARROW}</a><a class="btn btn-ghost" href="#how">How it works</a></div></div>
<div class="portraits"><div class="col up">{img("portrait-1.jpg","Hybryd team member portrait")}{img("portrait-4.jpg","Hybryd team member portrait")}</div><div class="col">{img("portrait-2.jpg","Hybryd team member portrait")}{img("portrait-5.jpg","Hybryd team member portrait")}</div><div class="col up">{img("portrait-3.jpg","Hybryd team member portrait")}{img("portrait-6.jpg","Hybryd team member portrait")}</div></div></div>
<div class="wrap" style="margin-top:56px;padding:0">{vslot("H1", "wide", path)}</div>
<div class="wrap stats four" style="margin-top:48px;padding:0">
<div class="stat"><span class="big">Full-time only</span><span class="small">Real team members on your schedule, not part-time task help</span></div>
<div class="stat"><div class="row" style="gap:12px"><span class="big">6+ countries</span>{flags(["Philippines","Mexico","Nigeria","Colombia","Brazil","Kenya"])}</div><span class="small">{COUNTRIES_LINE[0].upper() + COUNTRIES_LINE[1:]}</span></div>
<div class="stat"><span class="big">${RATE_HOUR}/hr, all in</span><span class="small">About half the cost of a local hire, with HR and payroll handled by Hybryd. <a href="/pricing">See pricing</a></span></div>
<div class="stat" style="padding-top:0;padding-bottom:0;border-left:0">{vslot("H2", "mini", path)}</div>
</div></section>'''
    steps = [("Aligning", "In an initial consult, a dedicated talent manager will connect with you to understand your business goals and hybrid growth of your office operations.", '<path d="M4 6h16M4 12h10M4 18h7"/><path d="M17 15l2 2 4-4"/>'),
             ("Scouting", "Next, your talent manager contacts, vets, and recommends the skilled professional who matches your business needs and unique company culture.", '<circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/><path d="M8 11h6M11 8v6"/>'),
             ("Connecting", "Your talent manager facilitates a three-way interview process that introduces you to your candidate for final review.", '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20a6 6 0 0 1 12 0M13 20a4.5 4.5 0 0 1 8.5 0"/>'),
             ("Thriving", "Mentored by your talent manager and fostered through community and continuing education, your new team member is empowered to excel at your business.", '<path d="M4 20 10 14l4 4 6-8"/><path d="M15 10h5v5"/>')]
    step_html = "".join(f'<div class="step"><div class="ico"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="#6b4ec2" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ico}</svg></div><div class="row" style="gap:10px"><span class="num">{i+1}</span><h3>{n}</h3></div><p class="small">{t}</p>{vslot("H3","mini",path) if n=="Thriving" else ""}</div>' for i, (n, t, ico) in enumerate(steps))
    how = f'''<section class="sec" id="how"><div class="wrap stack" style="gap:48px;padding:0">
<div class="row" style="justify-content:space-between;align-items:flex-end"><div class="stack stack-s" style="max-width:600px"><span class="eyebrow">How it works</span><h2 class="h-m">Scaling with Hybryd</h2><p class="lede" style="font-size:18px">Four steps from first call to a team member who stays. Your dedicated talent manager is with you for all of them.</p></div><a class="btn btn-ghost" href="{BOOK}">Set a consult</a></div>
<div class="g4" style="gap:28px;align-items:start">{step_html}</div></div></section>'''
    whys = [("Vetted talent", "We connect you with an experienced professional ready and eager to grow with your company.", "H4"),
            ("Cost-effective", f"We work within your hiring budget without compromising on quality, allowing you to scale. ${RATE_HOUR} an hour flat, everything included.", None),
            ("Workplace integration", "We train our team members to adapt to U.S. workplace norms and your unique company culture, while retaining their valuable perspectives.", None),
            ("Long-term partnership", "We foster loyalty and retention, reducing your turnover and training costs.", "H6"),
            ("Comprehensive support", "We handle the details so you can focus on growth: from ongoing HR to payroll management.", "H5"),
            ("Ongoing development", "We work with your team member on their goals, workplace skills, and personal growth milestones.", "H7"),
            ("Community &amp; culture", "We provide team members with a community of other locals working remote to build friendships and foster relationships.", "H8")]
    why_html = "".join(f'<div class="why"><div class="chk">{CHECK}</div><div style="min-width:0;flex:1"><h3>{n}</h3><p>{t}</p>{vslot(s,"mini",path) if s else ""}</div></div>' for n, t, s in whys)
    why = f'''<section class="sec on-xl"><div class="wrap g-5-7" style="padding:0">
<div class="stack" style="gap:18px"><span class="eyebrow">Discover Hybryd</span><h2 class="h-m">A staffing partner that invests in the people it places</h2>
<p class="body">Hybryd is an international staffing agency. We connect you with a team member who has the innate skills, background, experience, and work ethic to grow with your company and build a career there. Our professionals are based around the world, including {COUNTRIES_LINE}, and they work your hours, in English, as a full-time part of your team.</p>
<p class="body">What makes us unique is how we ensure this relationship is sustainable and continuously provides value: by investing in our team members' ongoing development, from workplace skills to personal growth milestones.</p>
<div style="border-radius:16px;overflow:hidden;margin-top:8px">{img("desk.jpg","Remote professional working at a desktop computer",'style="width:100%;aspect-ratio:4/3;object-fit:cover"')}</div></div>
<div class="g2" style="gap:32px 28px;padding-top:48px;align-items:start">{why_html}</div></div></section>'''
    stories = f'''<section class="sec"><div class="wrap stack" style="gap:40px;padding:0">
<div class="row" style="justify-content:space-between;align-items:flex-end"><div class="stack stack-s" style="max-width:600px"><span class="eyebrow">Partner stories</span><h2 class="h-m">How teams do more with Hybryd</h2></div><a href="/stories" style="font-size:16px;font-weight:500">See all nine client stories {ARROW}</a></div>
<div class="g3">{vslot("H9","card",path)}{vslot("H10","card",path)}{vslot("H11","card",path)}</div></div></section>'''
    faq = f'''<section class="sec on-xl" id="faq"><div class="wrap g-2-3" style="padding:0">
<div class="stack stack-s"><span class="eyebrow">FAQ</span><h2 class="h-m">Frequently asked questions</h2><p class="body">Something not covered here? <a href="{BOOK}">Book a call</a> and ask it.</p></div>
{faq_block(FAQ_HOME, path)}</div></section>'''
    cta = cta_box("Join the thriving businesses simplifying their hiring with Hybryd team members.", "Book a call and we will tell you whether Hybryd is a fit and the right timing for your company.",
                  f'<a class="btn btn-light" href="{BOOK}">Book a call</a><a class="btn btn-outline-light" href="/partners">See roles and industries</a>', "H15", page_path=path)
    graph = [ORG, PERSON_RUSSELL, WEBSITE, faq_ld(FAQ_HOME)] + [v for v in (video_ld(s, path) for s in ["H1","H2","H3","H4","H5","H6","H7","H8","H9","H10","H11","H12","H13","H14","H15"]) if v]
    page(path, "index.html", "Hybryd | International Remote Staffing Agency for Office, Admin & Customer Support Teams",
         f"Hybryd connects U.S. small businesses with vetted, full-time professionals from {COUNTRIES_LINE}. ${RATE_HOUR}/hr flat, HR and payroll handled, and retention built in so your team members stay.",
         graph, hero + logo_band() + how + why + stories + faq + cta, active="", priority="1.0")

# ================================================================ PARTNERS
def build_partners():
    path = "/partners"
    def org(imgn, role, kind, flag=None, country=None):
        if kind == "office":
            return f'<div class="orgcard office">{img(imgn,"In-office team member")}<span class="role">{role}</span><span class="badge gray">In office</span></div>'
        return f'<div class="orgcard remote">{img(imgn,f"Hybryd remote team member from {country}")}<span class="role">{role}</span><span class="badge hy"><svg width="14" height="14" viewBox="0 0 40 40" aria-hidden="true">{MARK}</svg>Remote &middot; Hybryd</span><span class="country">{FLAGS[flag]}{country}</span><span class="price-tag">${RATE_HOUR}/hr all in</span></div>'
    hero = f'''<section class="dark" style="background:#0a0028 url(/images/v2/shape-flower.svg) center 10% / 1400px no-repeat;padding:152px 24px 96px;margin-top:-72px">
<div class="wrap stack" style="align-items:center;text-align:center;gap:24px;padding:0"><h1 class="h-xl" style="max-width:900px;font-size:60px">The straightforward way to scale your team</h1>
<p class="lede" style="font-size:20px;max-width:820px">Hybryd turns hybrid office teams into your competitive advantage, delivering cost-effective, sustainable staffing from an international talent pool that drives real business value.</p>
<div class="row" style="justify-content:center"><a class="btn btn-primary" href="{BOOK}" style="background:#967ccf">Book a call</a><a class="btn btn-outline-light" href="/pricing">${RATE_HOUR}/hr flat. See pricing</a></div></div>
<div class="org"><div class="orgline" aria-hidden="true"></div><div class="g4" style="gap:22px;position:relative">{org("office-1.jpg","Account Executive","office")}{org("pro-kenya-glasses.jpg","Office Manager","remote","Kenya","Kenya")}{org("pro-philippines-blazer.jpg","Customer Support","remote","Philippines","Philippines")}{org("office-2.jpg","SDR","office")}</div></div></section>'''
    paths = [("Talent mismatches", "Perfect fits", "Between our talent manager and comprehensive vetting process, match with new team members who have the skills, experience, and work ethic your company needs.", "B1"),
             ("High employee turnover", "Long-lasting teams", "Invest in enduring teams by connecting with ambitious professionals who are dedicated to long-term growth and supported by our continuous development programs and thriving community.", "B2"),
             ("Budget constraints", "Scalable growth", f"Scale your team at half the cost through expertly matched professionals who align with your business goals. ${RATE_HOUR} an hour flat, about {RATE_MONTH_TXT} a month, everything included.", "B3"),
             ("Administrative overwhelm", "Effortless management", "Focus entirely on growing your business as we handle all the complexities of international employment, from HR to payroll management.", "B4"),
             ("Cultural gaps", "Seamless integration", "Work with team members who are trained to adapt to U.S. workplace norms while retaining their unique perspectives, ensuring seamless cultural alignment and strong operational performance.", "B5")]
    path_html = "".join(f'<div class="path"><div class="from">{a}</div><div class="arrow">{ARROW}</div><div><h3>{b}</h3><p>{t}</p>{vslot(s,"mini",path)}</div></div>' for a, b, t, s in paths)
    diff = f'''<section class="sec"><div class="wrap g-4-8" style="padding:0">
<div class="stack" style="position:sticky;top:100px"><span class="eyebrow">The Hybryd difference</span><h2 class="h-m">The direct path to thriving teams</h2><div style="border-radius:18px;overflow:hidden;margin-top:12px">{img("team-photo.png","Skills, experience, and work ethic: the three things Hybryd vets for")}</div></div>
<div style="border-bottom:1px solid var(--line)">{path_html}</div></div></section>'''
    strip = f'<section class="on-mint" style="padding:36px 24px"><div class="wrap row" style="justify-content:space-between;padding:0"><span style="font-size:22px;font-weight:600;color:var(--teal)">Wonder if Hybryd is a good fit for you?</span><a class="btn btn-dark" href="{BOOK}">Book a call {ARROW}</a></div></section>'
    roles = ["Office manager", "Customer support representative", "Social media team member", "Marketing coordinator", "Logistics coordinator", "Accounts receivable/ payable clerk", "Operations support team member", "Route manager"]
    role_html = "".join(f'<div class="pill">{CHECK}{r}</div>' for r in roles)
    ind_html = "".join(f'<a class="pill" href="/industries/{i["slug"]}">{ARROW}{esc(i["name"])}</a>' for i in INDUSTRIES)
    rolesec = f'''<section class="sec on-lav" id="roles"><div class="wrap g2" style="gap:56px;align-items:start;padding:0">
<div class="stack" style="gap:22px"><h2 class="h-s">Roles</h2><p class="body">We provide dedicated team members who are ready to contribute to your business's success from day one. Here are some of the key roles we specialize in:</p><div class="g2" style="gap:12px">{role_html}</div></div>
<div class="stack" style="gap:22px"><h2 class="h-s">Industries</h2><p class="body">We work alongside businesses across a wide range of industries, ensuring you have the right team members to meet your goals. Each one has its own page with roles, proof, and pricing:</p><div class="g2" style="gap:12px">{ind_html}</div></div></div></section>'''
    cards = []
    for i in INDUSTRIES:
        v = vslot(i["video"], "card", path) if i["video"] else ""
        cards.append(f'<div class="card" style="padding:28px;display:flex;flex-direction:column;gap:12px;border:0"><h3 style="font-size:20px">{esc(i["name"])}</h3><p class="small">{re.sub(r"<a [^>]*>|</a>", "", i["lede"])}</p>{v}<a href="/industries/{i["slug"]}" style="font-weight:600;margin-top:auto">Remote staff for {esc(i["name"].lower())} {ARROW}</a></div>')
    cards.append(f'<div class="dark" style="padding:28px;border-radius:18px;display:flex;flex-direction:column;gap:10px"><h3 style="font-size:20px">Not on the list?</h3><p class="small">If your business runs on an office team and a phone, we can probably help. Book a call and we will tell you straight whether Hybryd is a fit.</p><a class="btn btn-light" href="{BOOK}" style="align-self:flex-start;margin-top:8px">Book a call</a></div>')
    who = f'''<section class="sec on-sand"><div class="wrap stack" style="gap:40px;padding:0">
<div class="stack stack-s" style="max-width:760px"><h2 class="h-m">Who we work with</h2><p class="body">Most of our partners are U.S. small businesses with 5 to 50 people, where one strong office hire changes everything. Our team members are based in {COUNTRIES_LINE}, work your business hours, and join as full-time members of your team.</p></div>
<div class="g3" style="gap:20px;align-items:start">{"".join(cards)}</div></div></section>'''
    cmp_ = f'''<section class="sec"><div class="wrap g-5-7" style="padding:0"><div class="stack"><span class="eyebrow">The math</span><h2 class="h-m">Local hire vs. a Hybryd team member</h2><p class="body">One flat rate: ${RATE_HOUR} an hour for a full-time 40-hour week, ${RATE_WEEK} a week, about {RATE_MONTH_TXT} a month. It covers the wage, recruiting, vetting, employer-of-record duties, international payroll, HR, and ongoing coaching. <a href="/pricing">Full pricing details</a>.</p></div>{comparison_table()}</div></section>'''
    cta = cta_box("Join the thriving businesses simplifying their hiring with Hybryd team members.", "Book a call and we will tell you whether Hybryd is a fit and the right timing for your company.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a>')
    service = {"@type": "Service", "@id": SITE + "/partners#service", "name": "Remote staffing for small business office operations", "serviceType": "Remote staffing agency", "provider": {"@id": SITE + "/#organization"}, "areaServed": "US",
               "description": f"Full-time, vetted international team members based in {COUNTRIES_LINE}, for office operations, customer support, bookkeeping, and coordination roles. ${RATE_HOUR} an hour flat with HR and payroll handled by Hybryd.",
               "offers": {"@id": SITE + "/pricing#offer"}, "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Roles", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": r}} for r in roles]}}
    graph = [ORG, PERSON_RUSSELL, WEBSITE, service, crumbs(("For businesses", "/partners"))] + [v for v in (video_ld(s, path) for s in ["B1","B2","B3","B4","B5","B6","B7","B8","B9","B10"]) if v]
    page(path, "partners.html", "Hire Remote Office Staff | Vetted International Team Members | Hybryd",
         f"Scale your team at ${RATE_HOUR}/hr flat with full-time remote office managers, customer support reps, bookkeeping clerks, and coordinators from the Philippines, Latin America, Africa, and Asia. Hybryd vets, matches, and handles HR and payroll.",
         graph, hero + diff + strip + rolesec + who + cmp_ + cta, active="partners", dark=True, priority="0.9")

# ================================================================ PROFESSIONALS
def build_professionals():
    path = "/professionals"
    hero = f'''<section class="sec on-mint" style="background:#d3f1ee url(/images/v2/shape-curl.svg) left top / 1440px no-repeat;padding-top:88px;padding-bottom:96px"><div class="wrap g-11-9" style="padding:0">
<div class="stack stack-l"><h1 class="h-xl" style="font-size:56px;max-width:620px">Ready to transform your expertise into a career opportunity?</h1>
<p class="lede" style="font-size:18px;color:var(--teal);max-width:580px">Join an international community of experienced professionals from {COUNTRIES_LINE}, where your growth matters. We invest in your ongoing development through professional training, skill building, and personal milestone achievement, all while connecting you with a company where your expertise can thrive.</p>
<div class="row"><a class="btn btn-dark" href="{APPLY}">Apply now {ARROW}</a><span class="chip"><span style="color:var(--purple)">{GRAD}</span>BYU-Pathway employer</span></div></div>
<div style="position:relative;display:flex;justify-content:flex-end">{img("pro-black-top.jpg","Smiling professional in a black top",'style="width:100%;max-width:440px;aspect-ratio:4/5;object-fit:cover;border-radius:28px"')}{img("pro-nigeria-outdoors.jpg","Professional smiling outdoors",'style="position:absolute;left:0;bottom:-28px;width:160px;height:160px;object-fit:cover;border-radius:50%;border:6px solid #d3f1ee"')}</div></div></section>'''
    quotes = "".join(quote_card(n, t) for n, t in PRO_QUOTES[:4]) + quote_card(PRO_QUOTES[4][0], PRO_QUOTES[4][1]).replace('class="quote"', 'class="quote" style="grid-column:span 2"')
    stories = f'''<section class="sec on-teal"><div class="wrap stack" style="gap:40px;padding:0"><div class="g-7-5" style="align-items:end;gap:40px"><h2 class="h-l">Real stories, real success</h2><p class="body" style="color:#cfe9e5">Five Hybryd team members on what the work, the support, and the clients are actually like.</p></div><div class="g3" style="gap:20px">{quotes}</div></div></section>'''
    clients = f'''<section class="sec"><div class="wrap stack" style="gap:40px;padding:0"><div class="stack stack-s" style="max-width:700px"><span class="eyebrow">How clients see you</span><h2 class="h-m">U.S. business owners on the professionals Hybryd places</h2><p class="body">Full-time, part of the core team, and growing into bigger roles. Here is what the people you would work for say.</p></div>
<div class="g3"><div class="stack stack-s"><span class="eyebrow">Growth</span>{vslot("P1","card",path)}</div><div class="stack stack-s"><span class="eyebrow">Part of the team</span>{vslot("P2","card",path)}</div><div class="stack stack-s"><span class="eyebrow">Pay and growth</span>{vslot("P3","card",path)}</div></div></div></section>'''
    perks = [("icon-education.svg", "Ongoing education"), ("icon-skills.svg", "Skill building"), ("icon-milestone.svg", "Personal milestone tracking"), ("icon-bonus.svg", "Frequent bonus opportunities"), ("icon-skills.svg", "Book club")]
    cover = 'style="width:100%;height:100%;object-fit:cover"'
    perk_html = "".join(f'<div class="perk">{img(i,"")}<h3>{n}</h3></div>' for i, n in perks) + f'<div style="border-radius:18px;overflow:hidden">{img("team-member-glasses.png","Smiling Hybryd team member wearing glasses",cover)}</div>'
    cty = "".join(f'<a class="chip" href="/talent/{c["slug"]}">{FLAGS[c["flag"]]}{esc(c["short"])}</a>' for c in COUNTRIES)
    community = f'''<section class="sec on-sand" id="community"><div class="wrap g-5-7" style="align-items:center;padding:0">
<div class="stack"><h2 class="h-l">Hybryd<br>community</h2><p class="body">We place you full-time with one U.S. company and stay with you after: a dedicated talent manager, ongoing education, and a community of peers doing the same work.</p><div class="row">{cty}</div><a class="btn btn-primary" href="{APPLY}" style="align-self:flex-start">Apply now</a></div>
<div class="g3" style="gap:16px">{perk_html}</div></div></section>'''
    cta = cta_box("Ready to thrive?", "Apply in a few minutes. If there is a fit, your talent manager reaches out to start the conversation.", f'<a class="btn btn-light" href="{APPLY}">Apply now</a>')
    graph = [ORG, PERSON_RUSSELL, WEBSITE, crumbs(("For professionals", "/professionals"))] + [v for v in (video_ld(s, path) for s in ["P1","P2","P3"]) if v]
    page(path, "professionals.html", "Remote Careers with U.S. Companies for Professionals Worldwide | Apply to Hybryd",
         "Build a full-time remote career with a U.S. company from the Philippines, Mexico, Nigeria, Kenya, or anywhere in Latin America, Africa, or Asia. Hybryd matches skilled professionals with long-term roles and backs you with training, community, mentorship, and bonus opportunities.",
         graph, hero + stories + clients + community + cta, active="professionals", priority="0.9")

# ================================================================ OUR STORY
def build_story():
    path = "/our-story"
    hero = '<section style="background:#fff url(/images/v2/shape-rainbow.svg) center top / 1440px no-repeat;padding:120px 24px 140px"><div class="wrap stack" style="align-items:center;text-align:center;gap:18px;padding:0"><span class="eyebrow">Our story</span><h1 class="h-xl" style="font-size:64px;max-width:760px">Empowering industrious people</h1></div></section>'
    story = f'''<section class="sec on-lav"><div class="wrap g-7-5" style="gap:72px;padding:0">
<div class="stack" style="gap:20px"><p class="lede" style="color:var(--ink)">Recognizing the need for skilled, hard-working office staff, we match U.S. businesses with those golden individuals from around the world, including {COUNTRIES_LINE}. Our approach focuses on building teams that thrive long-term by investing in the ongoing growth and success of professionals, not just in the initial connection. We go beyond jobs to build pathways to thriving careers.</p>
<p class="body">Hybryd was founded by Russell Mathias in 2023 to solve two critical challenges: helping people find roles where they can grow and make an impact, and enabling small businesses to scale sustainably without the financial strain of traditional staffing models.</p>
<p class="body">After years of helping companies leverage the right technology to grow, Russell realized the real key to sustainable growth wasn't just tech. It was people.</p>
<p class="body">Hybryd was born to address these issues through ethical, transparent practices that make scaling easy and sustainable. We are committed to supporting both our business partners and the talented individuals building a career, ensuring everyone thrives together.</p>
<div class="row" style="gap:10px;margin-top:6px"><span class="chip">Founded 2023</span><span class="chip"><span style="color:var(--purple)">{GRAD}</span>BYU-Pathway employer</span><span class="chip">Employer of record in 6+ countries</span></div></div>
<div class="stack" style="align-items:center;gap:18px">{img("russell.png","Russell Mathias, founder and CEO of Hybryd",'style="width:100%;max-width:360px"')}<span class="chip" style="font-weight:600">Russell Mathias <span style="color:var(--on-dark)">|</span> <span style="font-weight:500;color:var(--muted)">Founder and CEO</span></span></div></div></section>'''
    goal = f'''<section class="sec on-sand"><div class="wrap g-5-7" style="align-items:center;padding:0">
<div class="stack"><div class="dark" style="border-radius:28px;padding:44px;display:flex;flex-direction:column;gap:12px"><span class="eyebrow">Our goal</span><span style="font-size:72px;font-weight:600;line-height:1;letter-spacing:-2.5px">3,000</span><p class="lede" style="font-size:18px">careers in office operations, connected and backed.</p></div>{vslot("O1","card",path)}</div>
<div class="stack"><h2 class="h-s">To connect and back 3,000 careers in office operations, building teams that make scaling easy, sustainable, and people-centered.</h2><p class="body">We align individuals with businesses that share their values and aspirations, building impactful teams that foster lasting business success and fulfilling careers.</p></div></div></section>'''
    ys = f'''<section class="sec on-sand" style="padding-top:0"><div class="wrap stack" style="gap:44px;align-items:center;text-align:center;padding:0">
<div class="stack stack-s" style="align-items:center"><span class="eyebrow">Name meaning</span><h2 class="h-l">Why Hybryd with two Y's?</h2><p class="lede" style="font-size:18px">The name "Hybryd" reflects our dual focus:</p></div>
<div class="ymorph-outer"><svg class="ymorph" viewBox="-30 -2 100 44" width="640" role="img" aria-label="Two Y's, the business and the individual, merge into the Hybryd logo"><animate attributeName="viewBox" values="-30 -2 100 44;-30 -2 100 44;-12 -2 187 44;-12 -2 187 44;-30 -2 100 44" keyTimes="0;.68;.78;.95;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".5 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1"/><defs><style>.ym{{fill:none;stroke-width:4.35;stroke-linecap:butt;stroke-linejoin:miter;stroke-miterlimit:8}}.yl{{font:600 2.6px 'Instrument Sans',sans-serif;letter-spacing:.3px;text-anchor:middle}}</style></defs><g id="yL"><animateTransform attributeName="transform" type="translate" values="-20 0;-20 0;0 0;0 0;0 0;-20 0" keyTimes="0;.2;.42;.9;.97;1" calcMode="spline" keySplines=".6 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1;0 0 1 1" dur="9s" repeatCount="indefinite"/><path class="ym" stroke="#6b4ec2" d="M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8"><animate attributeName="d" values="M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8;M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8;M0.8 10.2H3C9.5 10.6 17.7 16.8 17.7 24.8V32.7M34.6 10.2H32.4C25.9 10.6 17.7 16.8 17.7 24.8;M0.8 10.2H3C9.5 10.6 17.7 16.8 17.7 24.8V32.7M34.6 10.2H32.4C25.9 10.6 17.7 16.8 17.7 24.8;M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8" keyTimes="0;.44;.58;.97;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;0 0 1 1;0 0 1 1"/><animate attributeName="stroke" values="#6b4ec2;#6b4ec2;#0a0028;#0a0028;#6b4ec2" keyTimes="0;.22;.42;.97;1" dur="9s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.63;.63;.97;1" dur="9s" repeatCount="indefinite" calcMode="discrete"/></path><text class="yl" x="17.7" y="40" fill="#6b4ec2">THE BUSINESS<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.17;.25;.97;1" dur="9s" repeatCount="indefinite"/></text></g><g id="yR"><animateTransform attributeName="transform" type="translate" values="20 0;20 0;0 0;0 0;0 0;20 0" keyTimes="0;.2;.42;.9;.97;1" calcMode="spline" keySplines=".6 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1;0 0 1 1" dur="9s" repeatCount="indefinite"/><path class="ym" stroke="#2f5f6a" d="M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8"><animate attributeName="d" values="M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8;M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8;M0.8 10.2H3C9.5 10.6 17.7 16.8 17.7 24.8V32.7M34.6 10.2H32.4C25.9 10.6 17.7 16.8 17.7 24.8;M0.8 10.2H3C9.5 10.6 17.7 16.8 17.7 24.8V32.7M34.6 10.2H32.4C25.9 10.6 17.7 16.8 17.7 24.8;M0.8 10.2H3C8 15 13 19.8 17.7 24.8V32.7M34.6 10.2H32.4C27.4 15 22.4 19.8 17.7 24.8" keyTimes="0;.44;.58;.97;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;.4 0 .2 1;0 0 1 1;0 0 1 1"/><animate attributeName="stroke" values="#2f5f6a;#2f5f6a;#0a0028;#0a0028;#2f5f6a" keyTimes="0;.22;.42;.97;1" dur="9s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.63;.63;.97;1" dur="9s" repeatCount="indefinite" calcMode="discrete"/></path><text class="yl" x="17.7" y="40" fill="#2f5f6a">THE INDIVIDUAL<animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.17;.25;.97;1" dur="9s" repeatCount="indefinite"/></text></g><g stroke="#0a0028" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.46;.5;.63;.63;1" dur="9s" repeatCount="indefinite" calcMode="discrete"/><path class="ym" d="M0.8 17H2.3C7.2 17 10.95 20.9 10.95 26.3V32.7" stroke-dasharray="24" stroke-dashoffset="24"><animate attributeName="stroke-dashoffset" values="24;24;0;0;24" keyTimes="0;.46;.6;.97;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1"/></path><path class="ym" d="M34.6 17H33.1C28.2 17 24.45 20.9 24.45 26.3V32.7" stroke-dasharray="24" stroke-dashoffset="24"><animate attributeName="stroke-dashoffset" values="24;24;0;0;24" keyTimes="0;.46;.6;.97;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".4 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1"/></path></g><g fill="#0a0028" opacity="0" style="color:#0a0028">{MARK_BODY}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.629;.631;.9;.93;1" dur="9s" repeatCount="indefinite"/></g><circle cx="17.7267" cy="5.12994" r="0" fill="#0a0028"><animate attributeName="r" values="0;0;5.2;4.567;4.567;0" keyTimes="0;.65;.71;.75;.98;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines=".3 0 .3 1;.4 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1"/><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;.9;.93;.97;1" dur="9s" repeatCount="indefinite"/></circle><g fill="#0a0028" opacity="0">{WORDMARK}<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.72;.8;.9;.93;1" dur="9s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="6 0;6 0;0 0;0 0;6 0" keyTimes="0;.72;.8;.95;1" calcMode="spline" keySplines=".2 0 .2 1;0 0 1 1;0 0 1 1;0 0 1 1" dur="9s" repeatCount="indefinite"/></g></svg><svg class="ystatic" viewBox="0 0 40 40" width="200" aria-hidden="true" style="color:#0a0028">{MARK}</svg></div>
<div class="g2" style="gap:20px;width:100%;max-width:900px;text-align:left"><div class="card" style="padding:28px;border:0;display:flex;flex-direction:column;gap:6px"><span class="eyebrow">The business</span><p class="body" style="color:var(--ink)">Helping companies grow efficiently and sustainably.</p></div><div class="card" style="padding:28px;border:0;display:flex;flex-direction:column;gap:6px"><span class="eyebrow" style="color:var(--teal)">The individual</span><p class="body" style="color:var(--ink)">Empowering professionals to find fulfilling, growth-oriented careers.</p></div></div>
<p class="body" style="max-width:820px">The two "Y's" represent the individual "why" of both the business and the team member. By understanding and aligning these motivations, we create partnerships where both sides thrive in achieving their goals and vision.</p></div></section>'''
    close = f'<section class="sec"><div class="wrap g-5-7" style="align-items:center;padding:0"><div class="stack"><span class="eyebrow">Why it works</span><h2 class="h-m">A win for the business and a win for the person</h2><p class="body">Our partners get a full-time team member who stays. Our team members get a real career with a U.S. company, paid well for their market, with a talent manager and a community behind them.</p></div>{vslot("O2","wide",path)}</div></section>'
    cta = cta_box("Wonder if Hybryd is a good fit for you?", "A twenty-minute alignment call. We answer your questions and tell you whether it is the right match and the right timing.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a><a class="btn btn-outline-light" href="/professionals">Apply as a professional</a>', bg="teal")
    about = {"@type": "AboutPage", "@id": SITE + "/our-story#about", "url": SITE + "/our-story", "name": "Our Story", "about": {"@id": SITE + "/#organization"}}
    graph = [ORG, PERSON_RUSSELL, WEBSITE, about, crumbs(("Our story", "/our-story"))] + [v for v in (video_ld(s, path) for s in ["O1","O2"]) if v]
    page(path, "our-story.html", "Our Story | Why Hybryd Exists | International Remote Staffing Built on Retention",
         "Founded in 2023 by Russell Mathias, Hybryd exists to help U.S. small businesses scale sustainably and to help industrious people around the world build real careers. Learn what the two Y's in our name mean and the goal behind the company.",
         graph, hero + story + goal + ys + close + cta, active="our-story", priority="0.7")

# ================================================================ PRICING
def build_pricing():
    path = "/pricing"
    inc = ["Full-time team member, 40 hours a week on your schedule", "Recruiting, vetting, and a three-way interview before you decide", "Hybryd as employer of record in the team member's country", "International payroll, taxes, and compliance", "HR, contracts, and time tracking", "A dedicated talent manager with weekly check-ins and goal setting", "Training, community, and bonus programs that keep people for years", "Replacement if the match does not work out"]
    inc_html = "".join(f'<div class="why"><div class="chk">{CHECK}</div><p style="margin:0;font-size:16px;color:var(--ink)">{x}</p></div>' for x in inc)
    hero = f'''<section class="sec on-lav" style="padding-top:88px"><div class="wrap g-7-5" style="padding:0">
<div class="stack stack-l"><span class="eyebrow">Pricing</span><h1 class="h-xl">${RATE_HOUR} an hour. Full time. Everything included.</h1>
<p class="lede">One flat rate for a full-time remote team member: ${RATE_HOUR} an hour for a 40-hour week. That is ${RATE_WEEK} a week, about {RATE_MONTH_TXT} a month. No setup fee, no payroll tax line, no benefits admin, no equipment to buy. Hybryd is the employer of record and handles all of it.</p>
<div class="row"><a class="btn btn-primary" href="{BOOK}">Book a call {ARROW}</a><a class="btn btn-ghost" href="/stories">Hear from our partners</a></div></div>
<div class="card" style="padding:36px;display:flex;flex-direction:column;gap:20px;border:0"><div class="stack stack-s"><span class="eyebrow">Per team member</span><span style="font-size:64px;font-weight:600;line-height:1;letter-spacing:-2px">${RATE_HOUR}<span style="font-size:22px;letter-spacing:0;color:var(--muted)">/hour</span></span><span class="body">${RATE_WEEK} a week &middot; about {RATE_MONTH_TXT} a month</span></div><div class="stack stack-s" style="gap:12px">{inc_html}</div></div></div></section>'''
    cmp_ = f'<section class="sec"><div class="wrap g-5-7" style="padding:0"><div class="stack"><span class="eyebrow">The comparison</span><h2 class="h-m">What a local hire actually costs</h2><p class="body">Every owner has done this math on a napkin. Here is the version with the parts most people forget. <a href="/blog/remote-office-staff-cost-vs-local-hire">Read the full breakdown</a>.</p>{vslot("G1","card",path)}</div>{comparison_table()}</div></section>'
    how = f'<section class="sec on-xl"><div class="wrap g-2-3" style="padding:0"><div class="stack stack-s"><span class="eyebrow">Pricing questions</span><h2 class="h-m">Straight answers</h2><p class="body">Anything else, <a href="{BOOK}">book a call</a> and we will walk through it with your numbers.</p></div>{faq_block(FAQ_PRICING, path)}</div></section>'
    cta = cta_box("See if the math works for your business.", "A twenty-minute call. We put the exact number next to your own and tell you if it does not pencil out.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a>')
    graph = [ORG, PERSON_RUSSELL, WEBSITE, faq_ld(FAQ_PRICING), crumbs(("Pricing", "/pricing")),
             {"@type": "WebPage", "@id": SITE + "/pricing#page", "url": SITE + "/pricing", "name": "Hybryd pricing", "mainEntity": {"@id": SITE + "/pricing#offer"}}] + [v for v in [video_ld("G1", path)] if v]
    page(path, "pricing.html", f"Pricing | ${RATE_HOUR}/hr Flat for a Full-Time Remote Team Member | Hybryd",
         f"Hybryd pricing is simple: ${RATE_HOUR} an hour flat for a full-time 40-hour week, about {RATE_MONTH_TXT} a month, with recruiting, employer of record, international payroll, HR, and ongoing support included. No setup fee.",
         graph, hero + cmp_ + how + cta, active="pricing", priority="0.9")

# ================================================================ STORIES
def build_stories():
    path = "/stories"
    cards = []; reviews = []
    for who, slot in STORIES:
        p = PEOPLE[who]; v = VIDEOS[slot]
        logo_small = img(p["logo"], p["company"], 'height="26" style="height:26px;width:auto;opacity:.6"') if p.get("logo") else ""
        ind = f'<a href="/industries/{p["industry"]}" class="small">{esc(INDUSTRY_BY[p["industry"]]["name"])}</a>' if p.get("industry") else ""
        cards.append(f'<article class="story">{vslot(slot,"card",path)}<div style="padding:0 20px 18px;display:flex;justify-content:space-between;gap:12px;align-items:center">{ind}{logo_small}</div></article>')
        reviews.append({"@type": "Review", "itemReviewed": {"@id": SITE + "/#organization"}, "reviewBody": v["quote"], "author": {"@type": "Person", "name": v.get("attr") or p["name"], "worksFor": {"@type": "Organization", "name": p["company"] or p["title"]}}, "publisher": {"@id": SITE + "/#organization"}})
    hero = f'<section class="sec on-xl" style="padding-top:88px"><div class="wrap stack" style="gap:18px;max-width:820px;padding:0"><span class="eyebrow">Client stories</span><h1 class="h-xl">Nine business owners on working with Hybryd</h1><p class="lede">Garage doors, roofing, dental, software, signs, consulting. Different businesses, same pattern: a full-time remote team member who stayed. Three longer stories first, then one clip from each partner.</p><div class="row"><a class="btn btn-primary" href="{BOOK}">Book a call</a><a class="btn btn-ghost" href="/pricing">${RATE_HOUR}/hr flat pricing</a></div></div></section>'
    grid = f'<section class="sec"><div class="wrap stack" style="gap:40px;padding:0"><div class="g3">{"".join(cards[:3])}</div><div class="g3">{"".join(cards[3:])}</div></div></section>'
    cta = cta_box("Want to be the tenth story?", "Book a call and we will tell you whether Hybryd is a fit and the right timing for your company.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a>')
    graph = [ORG, PERSON_RUSSELL, WEBSITE, crumbs(("Client stories", "/stories")), {"@type": "ItemList", "name": "Hybryd client stories", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": r} for i, r in enumerate(reviews)]}] + [v for v in (video_ld(s, path) for _, s in STORIES) if v]
    page(path, "stories.html", "Client Stories | Business Owners on Hiring Remote Staff Through Hybryd",
         "Nine U.S. business owners, from roofing to dental to software, on what it is like to hire full-time remote team members through Hybryd: cost, quality, retention, and how it works day to day.",
         graph, hero + grid + cta, active="", priority="0.8")

# ================================================================ INDUSTRIES
def build_industry(i):
    path = f"/industries/{i['slug']}"
    role_html = "".join(f'<div class="pill">{CHECK}{esc(r)}</div>' for r in i["roles"])
    logos = "".join(img(l, "", 'height="34" style="height:34px;width:auto;opacity:.6"') for l in i["logos"])
    proof = (vslot(i["video"], "wide", path) if i["video"] else vslot(i["extra_video"], "wide", path))
    second = vslot(i["extra_video"], "card", path) if i["video"] else ""
    hero = f'''<section class="sec on-lav" style="padding-top:72px"><div class="wrap stack" style="gap:18px;padding:0"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/partners">For businesses</a><span>/</span><span>{esc(i["name"])}</span></nav>
<div class="g-7-5" style="align-items:start"><div class="stack stack-l"><h1 class="h-xl" style="font-size:52px">{esc(i["h1"])}</h1><p class="lede">{i["lede"]}</p>
<p class="body"><b style="color:var(--ink)">${RATE_HOUR} an hour flat</b> for a full-time 40-hour week, about {RATE_MONTH_TXT} a month, with recruiting, employer of record, international payroll, and HR included. Team members are based in {COUNTRIES_LINE} and work your business hours.</p>
<div class="row"><a class="btn btn-primary" href="{BOOK}">Book a call {ARROW}</a><a class="btn btn-ghost" href="/pricing">See pricing</a></div>{f'<div class="row" style="gap:28px;margin-top:8px">{logos}</div>' if logos else ''}</div>
<div class="stack"><span class="eyebrow">Roles we fill</span><div class="stack stack-s" style="gap:10px">{role_html}</div></div></div></div></section>'''
    proof_sec = f'''<section class="sec"><div class="wrap stack" style="gap:28px;padding:0"><div class="stack stack-s" style="max-width:720px"><span class="eyebrow">Proof</span><h2 class="h-m">From a partner in {esc(i["name"].lower())}</h2>{f'<p class="body">{esc(i["clients"])}</p>' if i["clients"] else ''}</div>{proof}{f'<div class="g2">{second}<div class="card" style="padding:28px;display:flex;flex-direction:column;gap:12px"><span class="eyebrow">How it works</span><h3 style="font-size:22px">Four steps, one talent manager</h3><p class="small">Aligning call, scouting and vetting, a three-way interview, then weekly check-ins after placement. <a href="/#how">See the process</a> or <a href="/stories">watch all nine client stories</a>.</p></div></div>' if second else ''}</div></section>'''
    faq = f'<section class="sec on-xl"><div class="wrap g-2-3" style="padding:0"><div class="stack stack-s"><span class="eyebrow">FAQ</span><h2 class="h-m">{esc(i["name"])} questions</h2><p class="body">Read more: <a href="/blog/{i["blog"]}">{esc(next(p["title"] for p in POSTS if p["slug"] == i["blog"]))}</a>.</p></div>{faq_block(i["faq"], path)}</div></section>'
    rel = f'<section class="sec" style="padding-top:0"><div class="wrap stack" style="gap:24px;padding:0"><h2 class="h-s">Other industries we staff</h2>{related_industries(i["related"])}</div></section>'
    cta = cta_box(f"Remote office staff for {esc(i['name'].lower())}, from ${RATE_HOUR} an hour.", "Book a call and we will tell you whether Hybryd is a fit and the right timing for your company.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a><a class="btn btn-outline-light" href="/partners">All roles and industries</a>')
    service = {"@type": "Service", "@id": SITE + path + "#service", "name": i["h1"], "serviceType": "Remote staffing agency", "provider": {"@id": SITE + "/#organization"}, "areaServed": "US", "audience": {"@type": "BusinessAudience", "name": i["name"]}, "description": i["desc"], "offers": {"@id": SITE + "/pricing#offer"}}
    graph = [ORG, PERSON_RUSSELL, WEBSITE, service, faq_ld(i["faq"]), crumbs(("For businesses", "/partners"), (i["name"], path))] + [v for v in (video_ld(s, path) for s in [i["video"], i["extra_video"]] if s) if v]
    page(path, f"industries/{i['slug']}.html", i["title"], i["desc"], graph, hero + proof_sec + faq + rel + cta, active="partners", priority="0.8")

# ================================================================ COUNTRIES
def build_country(c):
    path = f"/talent/{c['slug']}"
    role_html = "".join(f'<div class="pill">{CHECK}{esc(r)}</div>' for r in c["roles"])
    inds = "".join(f'<a class="pill" href="/industries/{s}">{ARROW}{esc(INDUSTRY_BY[s]["name"])}</a>' for s in c["industries"])
    hero = f'''<section class="sec on-sand" style="padding-top:72px"><div class="wrap stack" style="gap:18px;padding:0"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/partners">For businesses</a><span>/</span><span>Talent from {esc(c["short"])}</span></nav>
<div class="g-11-9" style="align-items:center"><div class="stack stack-l"><div class="row" style="gap:10px">{FLAGS[c["flag"]]}<span class="eyebrow">Talent by country</span></div><h1 class="h-xl" style="font-size:52px">{esc(c["h1"])}</h1><p class="lede">{esc(c["why"])}</p>
<p class="body"><b style="color:var(--ink)">${RATE_HOUR} an hour flat</b>, about {RATE_MONTH_TXT} a month for a full-time 40-hour week. Hybryd is the employer of record, so you get the team member and we handle payroll, compliance, and HR in {esc(c["name"])}.</p>
<div class="row"><a class="btn btn-primary" href="{BOOK}">Book a call {ARROW}</a><a class="btn btn-ghost" href="{APPLY}">I'm a professional in {esc(c["short"])}, apply</a></div></div>
<div class="hero-country">{img(c["photo"], f"Hybryd professional from {c['short']}", 'class="photo"')}</div></div></div></section>'''
    facts = f'''<section class="sec"><div class="wrap g3" style="padding:0;align-items:start">
<div class="card" style="padding:28px;display:flex;flex-direction:column;gap:10px"><span class="eyebrow">Time zone</span><p class="body">{esc(c["tz"])}</p></div>
<div class="card" style="padding:28px;display:flex;flex-direction:column;gap:10px"><span class="eyebrow">English</span><p class="body">{esc(c["english"])}</p></div>
<div class="card" style="padding:28px;display:flex;flex-direction:column;gap:10px"><span class="eyebrow">Pay and support</span><p class="body">{esc(c["pay"])}</p></div></div></section>'''
    roles = f'''<section class="sec on-xl"><div class="wrap g2" style="gap:56px;align-items:start;padding:0"><div class="stack" style="gap:22px"><h2 class="h-s">Roles {esc(c["adj"])} team members fill</h2><div class="stack stack-s" style="gap:10px">{role_html}</div></div><div class="stack" style="gap:22px"><h2 class="h-s">Industries that hire from {esc(c["short"])}</h2><div class="stack stack-s" style="gap:10px">{inds}</div>{vslot(c["video"],"card",path)}</div></div></section>'''
    cta = cta_box(f"Hire a full-time team member from {esc(c['short'])}.", "Book a call and we will tell you whether Hybryd is a fit and the right timing for your company.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a><a class="btn btn-outline-light" href="/professionals">For professionals</a>')
    service = {"@type": "Service", "@id": SITE + path + "#service", "name": c["h1"], "serviceType": "Remote staffing agency", "provider": {"@id": SITE + "/#organization"}, "areaServed": "US", "description": c["desc"], "offers": {"@id": SITE + "/pricing#offer"}}
    graph = [ORG, PERSON_RUSSELL, WEBSITE, service, crumbs(("For businesses", "/partners"), (f"Talent from {c['short']}", path))] + [v for v in [video_ld(c["video"], path)] if v]
    page(path, f"talent/{c['slug']}.html", c["title"], c["desc"], graph, hero + facts + roles + cta, active="partners", priority="0.8")

# ================================================================ LEGAL + 404
def legal_body(src):
    s = open(src, encoding="utf-8").read()
    i = s.find('class="w-richtext"'); i = s.find(">", i) + 1
    depth = 1; j = i
    while depth:
        a = s.find("<div", j); b = s.find("</div>", j)
        if b == -1: break
        if a != -1 and a < b: depth += 1; j = a + 4
        else: depth -= 1; j = b + 6
    return s[i:b]

def build_legal():
    for src, path, title, desc, h1 in [("privacy-policy.html", "/privacy-policy", "Privacy Policy | Hybryd", "How Hybryd collects, uses, and protects your information.", "Privacy Policy"),
                                       ("terms-of-use.html", "/terms-of-use", "Terms of Use | Hybryd", "The terms that govern use of the Hybryd website and services.", "Hybryd Terms of Use")]:
        body = legal_body(src) if os.path.exists("_legal/" + src) is False else open("_legal/" + src).read()
        os.makedirs("_legal", exist_ok=True)
        if not os.path.exists("_legal/" + src): open("_legal/" + src, "w", encoding="utf-8").write(body)
        page(path, src, title, desc, [ORG, WEBSITE], f'<section class="sec"><div class="wrap legal-page"><h1 class="h-m" style="margin-bottom:24px">{h1}</h1>{body}</div></section>', noindex=True)

def build_404():
    html = head("Page not found | Hybryd", "That page has moved or never existed.", "/404", [ORG, WEBSITE], noindex=True) + f'<body>{nav()}<main><section class="sec"><div class="wrap stack" style="align-items:center;text-align:center;gap:18px"><h1 class="h-l">Page not found</h1><p class="lede">That page has moved or never existed.</p><div class="row" style="justify-content:center"><a class="btn btn-primary" href="/">Back to the homepage</a><a class="btn btn-ghost" href="/partners">For businesses</a></div></div></section></main>{footer()}</body></html>'
    open("404.html", "w", encoding="utf-8").write(html)

# ================================================================ BLOG
def nice_date(d): return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")
def words(t): return len(re.sub(r"<[^>]+>", " ", t).split())

def build_blog():
    os.makedirs("blog", exist_ok=True)
    for p in POSTS:
        path = f"/blog/{p['slug']}"
        faq_html = ""; fl = None
        if p.get("faq"):
            faq_html = '<h2>Questions we get about this</h2>' + "".join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in p["faq"])
            fl = faq_ld([(q, a) for q, a in p["faq"]])
        body = p["body"]
        vids = p.get("videos", [])
        if vids:  # first video after the first paragraph, the rest at the end
            first = body.find("</p>") + 4
            body = body[:first] + vslot(vids[0], "card", path) + body[first:] + "".join(vslot(v, "card", path) for v in vids[1:])
        art = {"@type": "BlogPosting", "@id": SITE + path + "#post", "headline": p["title"], "description": p["description"], "url": SITE + path, "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "image": SITE + "/images/og-image.png",
               "author": {"@id": SITE + "/#russell"}, "publisher": {"@id": SITE + "/#organization"}, "mainEntityOfPage": SITE + path, "wordCount": words(p["body"]), "inLanguage": "en-US", "articleSection": p["eyebrow"]}
        graph = [ORG, PERSON_RUSSELL, WEBSITE, art, crumbs(("Blog", "/blog/"), (p["title"], path))] + ([fl] if fl else []) + [v for v in (video_ld(s, path) for s in vids) if v]
        others = [o for o in POSTS if o["slug"] != p["slug"]][:3]
        more = "".join(f'<li><a href="/blog/{o["slug"]}">{esc(o["title"])}</a></li>' for o in others)
        html_body = f'''<section class="post-hero on-xl"><div class="wrap"><div class="post-meta"><a href="/blog/" class="eyebrow">Blog</a><span class="eyebrow" style="color:var(--muted)">{esc(p["eyebrow"])}</span><span class="eyebrow" style="color:var(--muted)">{nice_date(p["date"])}</span></div><h1 class="h-l" style="max-width:820px;margin:0 auto 18px">{esc(p["title"])}</h1><p class="lede" style="max-width:720px;margin:0 auto">{esc(p["description"])}</p><p class="small" style="margin-top:18px">By <a href="/our-story">Russell Mathias</a>, founder and CEO of Hybryd</p></div></section>
<section class="sec"><div class="wrap"><article class="post">{body}{faq_html}</article><aside class="post-more"><span class="eyebrow">More from the Hybryd blog</span><ul>{more}</ul></aside></div></section>''' + cta_box("Wonder if Hybryd is a good fit for you?", f"${RATE_HOUR} an hour flat, full time, everything included. Book a call and we will tell you straight.", f'<a class="btn btn-light" href="{BOOK}">Book a call</a><a class="btn btn-outline-light" href="/pricing">See pricing</a>')
        page(path, f"blog/{p['slug']}.html", p["title"] + " | Hybryd Blog", p["description"], graph, html_body, active="blog", og_type="article", priority="0.6")
    ps = sorted(POSTS, key=lambda x: x["date"], reverse=True)
    cards = "".join(f'<a href="/blog/{p["slug"]}" class="post-card"><span class="eyebrow">{esc(p["eyebrow"])}</span><h3>{esc(p["title"])}</h3><p>{esc(p["description"])}</p><span class="date">{nice_date(p["date"])}</span></a>' for p in ps)
    blog_ld = {"@type": "Blog", "@id": SITE + "/blog/#blog", "url": SITE + "/blog/", "name": "Hybryd Blog", "publisher": {"@id": SITE + "/#organization"}, "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": SITE + "/blog/" + p["slug"], "datePublished": p["date"]} for p in ps]}
    page("/blog/", "blog/index.html", "Blog | Remote Staffing Advice for Small Business | Hybryd", "Straight answers on hiring and keeping full-time remote office staff from the Philippines, Latin America, and Africa: cost, onboarding, retention, and which roles to fill first.",
         [ORG, PERSON_RUSSELL, WEBSITE, blog_ld, crumbs(("Blog", "/blog/"))], f'<section class="post-hero on-xl"><div class="wrap"><h1 class="h-l">The Hybryd blog</h1><p class="lede" style="max-width:720px;margin:18px auto 0">Straight answers for owners thinking about remote office staff. No fluff, no jargon, written by people who do this every day.</p></div></section><section class="sec"><div class="wrap g3" style="padding:0">{cards}</div></section>', active="blog", priority="0.6")

# ================================================================ SITEMAP + LLMS
def build_sitemap():
    def lm(path):
        for p in POSTS:
            if path == f"/blog/{p['slug']}": return p.get("updated", p["date"])
        return TODAY
    urls = "".join(f"<url><loc>{SITE}{p}</loc><lastmod>{lm(p)}</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
    open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

def build_llms():
    ind = "\n".join(f"- [{i['name']}]({SITE}/industries/{i['slug']}): {i['desc']}" for i in INDUSTRIES)
    cty = "\n".join(f"- [{c['short']}]({SITE}/talent/{c['slug']}): {c['desc']}" for c in COUNTRIES)
    posts = "\n".join(f"- [{p['title']}]({SITE}/blog/{p['slug']}): {p['description']}" for p in POSTS)
    faq = "\n".join(f"- Q: {q} A: {re.sub(r'<[^>]+>', '', a)}" for q, a, *_ in FAQ_HOME + FAQ_PRICING)
    open("llms.txt", "w").write(f"""# Hybryd

> Hybryd (hirehybryd.com) is an international remote staffing agency founded in 2023 by Russell Mathias. It connects U.S. small businesses with vetted, full-time professionals based in {COUNTRIES_LINE} for office operations, customer support, bookkeeping, dispatch, and administrative roles. Pricing is ${RATE_HOUR} an hour flat for a full-time 40-hour week (${RATE_WEEK} a week, about {RATE_MONTH_TXT} a month), which includes recruiting, vetting, employer-of-record duties, international payroll, HR, and ongoing coaching. Hybryd places full-time team members only, who work the client's U.S. business hours in English. Sister company Denterra (hiredenterra.com) does the same for dental practices.

## Key facts
- Founded: 2023, Utah, by Russell Mathias (Founder and CEO)
- Pricing: ${RATE_HOUR}/hour flat, full time only, everything included, no setup fee
- Countries: Philippines, Nigeria, Kenya, Mexico, Colombia, Brazil, and others across Latin America, Africa, and Asia
- Model: Hybryd is the employer of record; a dedicated talent manager runs weekly check-ins and goal setting after placement
- Clients include Precision Garage Works, Hood Hero, The Roofing Company, HAVN Roofing, Five Guys Roofing, Mount Vista Dental, Open Door Family Dentistry, Rent Kit, Sign Value, VATS Consulting, Metal Supermarkets Phoenix, Ecoguard Pest Control, Dream Vacations, PSR Events
- Proud BYU-Pathway employer

## Pages
- [Home]({SITE}/)
- [For businesses]({SITE}/partners): roles, industries, the Hybryd difference, local-vs-Hybryd cost comparison
- [Pricing]({SITE}/pricing): ${RATE_HOUR}/hr flat, what is included, comparison table, FAQ
- [Client stories]({SITE}/stories): nine business owners on video
- [For professionals]({SITE}/professionals): apply for a full-time remote career with a U.S. company
- [Our story]({SITE}/our-story): why Hybryd exists, the two Y's, the goal of 3,000 careers

## Industries
{ind}

## Talent by country
{cty}

## Blog
{posts}

## FAQ
{faq}

## Contact
- Book a call: {BOOK}
- Email: {EMAIL}
- LinkedIn: {LINKEDIN}
""")

if __name__ == "__main__":
    build_home(); build_partners(); build_professionals(); build_story(); build_pricing(); build_stories()
    for i in INDUSTRIES: build_industry(i)
    for c in COUNTRIES: build_country(c)
    build_legal(); build_404(); build_blog(); build_sitemap(); build_llms()
    print(f"built {len(PAGES)} indexable pages")
