#!/usr/bin/env python3
"""Builds the Tee'sTechNet multi-page site into ./site
Set your contact email before building:  CONTACT_EMAIL=you@domain python3 build.py
"""
import json, os, pathlib

OUT = pathlib.Path(__file__).parent / "site"
BASE = "https://olwethuthando.github.io/teestechnet-site/"
EMAIL = os.environ.get("CONTACT_EMAIL", "your-email@example.com")
PHONE = "073 358 6281"
PHONE_INTL = "+27733586281"
WA = "https://wa.me/27733586281"
WA_MSG = "?text=" + "Hi%20Tee%27sTechNet%2C%20I%27d%20like%20to%20ask%20about%20a%20project."
WA_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.3z"/></svg>'
LINKEDIN = "https://www.linkedin.com/in/olwethuthando-phile-337416190"

PAGES = [
    ("index.html", "Home"), ("services.html", "Services"), ("work.html", "Work"),
    ("pricing.html", "Pricing"), ("about.html", "About"), ("contact.html", "Contact"),
]

LD = {
    "@context": "https://schema.org", "@type": "ProfessionalService",
    "name": "Tee'sTechNet", "url": BASE, "logo": BASE + "assets/icon-512.png",
    "image": BASE + "assets/og-image.png",
    "description": "Software development, mobile apps, Power BI dashboards and custom business systems.",
    "email": EMAIL, "telephone": PHONE_INTL,
    "address": {"@type": "PostalAddress", "addressLocality": "Piet Retief", "addressRegion": "Mpumalanga", "addressCountry": "ZA"},
    "founder": {"@type": "Person", "name": "Nkosingiphile Olwethuthando Nhlengethwa"},
    "sameAs": [LINKEDIN],
}


def head(file, title, desc):
    url = BASE + ("" if file == "index.html" else file)
    full = "Tee'sTechNet — Software Development & Digital Solutions" if file == "index.html" else f"{title} — Tee'sTechNet"
    ld = f'<script type="application/ld+json">{json.dumps(LD)}</script>' if file == "index.html" else ""
    return f"""<!DOCTYPE html>
<html lang="en-ZA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="assets/icon.svg" type="image/svg+xml">
<link rel="icon" href="assets/icon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#141017">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tee'sTechNet">
<meta property="og:title" content="{full}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
{ld}
</head>
<body>"""


def header(file):
    links = "".join(
        f'<a href="{f}"{" aria-current=page" if f == file else ""}>{n}</a>'
        for f, n in PAGES if f not in ("index.html", "contact.html")
    )
    return f"""
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Tee'sTechNet home">
      <img src="assets/icon.svg" alt="" width="38" height="38">
      <span><b>Tee's<span>TechNet</span></b><small>Software development &amp; digital solutions</small></span>
    </a>
    <button class="menu" aria-expanded="false" aria-controls="nav" aria-label="Open menu">&#9776;</button>
    <nav class="nav" id="nav">{links}<a class="btn btn-pink" href="contact.html">Request a consultation</a></nav>
  </div>
</header>
<main>"""


FOOT = f"""</main>
<footer class="foot">
  <div class="wrap">
    <div class="grid">
      <div>
        <a class="brand" href="index.html" style="margin-bottom:14px"><img src="assets/icon.svg" alt="" width="38" height="38"><span><b>Tee's<span>TechNet</span></b></span></a>
        <p style="max-width:40ch">Websites, mobile apps, dashboards and custom business systems — built to keep working long after launch.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul><li><a href="services.html">Services</a></li><li><a href="work.html">Work</a></li><li><a href="pricing.html">Pricing</a></li><li><a href="about.html">About</a></li><li><a href="contact.html">Contact</a></li></ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_INTL}">{PHONE}</a></li>
          <li><a href="{WA}{WA_MSG}" target="_blank" rel="noopener">WhatsApp {PHONE}</a></li>
          <li>Piet Retief, Mpumalanga</li>
          <li><a href="{LINKEDIN}" rel="noopener" target="_blank">LinkedIn</a></li>
        </ul>
      </div>
    </div>
    <div class="base"><span>&copy; <span id="yr">2026</span> Tee'sTechNet. All rights reserved.</span><span>Prices in South African rand (ZAR).</span></div>
  </div>
</footer>
<a class="wa-float" href="{WA}{WA_MSG}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{WA_ICON}<span>Chat on WhatsApp</span></a>
<script>
{{
  const b=document.querySelector('.menu'),n=document.getElementById('nav');
  b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.innerHTML=o?'&#10005;':'&#9776;'}});
  document.getElementById('yr').textContent=new Date().getFullYear();
}}
</script>
</body>
</html>
"""

CTA = f"""
<section class="band"><div class="wrap">
  <div class="cta">
    <div><h2>Have a process that still runs on paper or spreadsheets?</h2>
    <p>Tell me what it needs to do. You'll get a written scope, a fixed quote and a realistic timeline.</p></div>
    <div class="actions" style="margin-top:0"><a class="btn btn-pink" href="contact.html">Request a consultation</a><a class="btn btn-wa" href="{WA}{WA_MSG}" target="_blank" rel="noopener">{WA_ICON}WhatsApp me</a></div>
  </div>
</div></section>"""

# ---------------------------------------------------------------- content
PROJECTS = [
    dict(id="plant", name="Plant inspection & maintenance platform", kind="Enterprise system · Internal",
         text="A three-tier platform that replaced paper inspection sheets on a production plant. Artisans complete inspections on an Android device in the field; supervisors manage equipment, schedules and findings in a web admin app; everything syncs through Web APIs into SQL Server and feeds Power BI.",
         points=["Equipment lifecycle tracking from install to retirement", "Scheduled inspections with findings captured on site", "One database shared by field app, web app and reports"],
         stack=["ASP.NET MVC", "Xamarin (Android)", "Web API", "SQL Server", "Power BI"],
         metric=("100%", "regulatory inspection adherence, plant-wide", "Statutory inspections completed on schedule, tracked in the platform's own compliance reporting.")),
    dict(id="autoglow", name="Auto Glow — car wash management system", kind="Client system · Live",
         text="A car wash management system, now running at two car washes. Attendants log each car on an Android phone, either by scanning the licence disc or picking make, body type and model from a list, which also sets the price. The customer gets an SMS when the wash starts, including any damage noted at drop-off, and another when the car is ready for collection. The owner manages prices and staff and sees the reports in a web app.",
         points=["Android app for attendants and a web app for the owner", "Licence-disc scanning and make, body and model pick-lists", "SMS updates to car owners at drop-off and collection", "Staff roles, login lockout and admin-only reports"],
         stack=["ASP.NET Web API", "Android app", "Web app", "SQL Server", "BulkSMS"],
         note="Live at two car washes.",
         metric=None),
    dict(id="hair", name="Potential Hair Trader", kind="Client website · Live",
         text="Website for a wigs and hair studio in Piet Retief, run by founder Promise Mncube since 2020. Clients browse services and book an appointment online in three steps: choose a service, pick an open slot, then wait for the studio to confirm.",
         points=["Three-step online booking", "Services for installs, customisation, treatments, revamps and custom wigs", "Before-and-after galleries, WhatsApp and Instagram links"],
         stack=["HTML/CSS/JS", "Multi-page site", "WhatsApp links", "GitHub Pages"],
         link=("Visit the live site", "https://olwethuthando.github.io/potential-hair-trader/"),
         metric=None),
    dict(id="repairables", name="Repairables tracking system", kind="Enterprise system · Internal",
         text="Tracks repairable components — motors, pumps, gearboxes and similar spares — from the moment they leave the plant for an external repairer until they are back on the stores shelf. Replaces email threads and spreadsheets with one record per item.",
         points=["Dispatch, quote, approval and return recorded per item", "Repairer turnaround and cost history per component", "Open-repairs view for stores and maintenance planners"],
         stack=["ASP.NET MVC", "SQL Server", "Power BI"],
         metric=None),
    dict(id="beautyplug", name="Beauty Plug by Tivetonkhe", kind="Client website · Live",
         text="Website and booking system for a lash extension studio in Emagadeni. Clients choose a lash style and an open time slot; taken slots are blocked; each booking stays pending until the owner accepts it, then is confirmed on WhatsApp.",
         points=["Online booking with live time slots", "Admin dashboard to accept or decline bookings", "Price list, gallery of recent sets and WhatsApp click-to-chat"],
         stack=["HTML/CSS/JS", "Firebase (bookings)", "WhatsApp links", "GitHub Pages"],
         link=("Visit the live site", "https://olwethuthando.github.io/BeautyPlug-by-Tive/"),
         metric=None),
    dict(id="sganzo", name="Sganzo Mag", kind="Client website & platform",
         text="A competition website with a management back-end for the organisers: entries, payments and results in one place, with the client on a monthly maintenance plan after launch.",
         points=["Competition entry and management platform", "Payfast payment integration", "Domain, hosting and ongoing maintenance"],
         stack=["SQL database", "Payfast", "Hosting setup"],
         metric=None),
    dict(id="labels", name="Stores labelling system", kind="Enterprise system · Internal",
         text="A web app the stores team uses to print bin and location labels straight to networked label printers. Staff search the parts catalogue, choose a label template and a printer, set the quantity and print — no more handwritten or spreadsheet labels.",
         points=["Search items by number, description or bin location", "Barcode labels from ZPL templates, sent to network printers", "Sign-in with company network accounts, with admin and stores-admin roles", "Admin pages for printers, templates and users"],
         stack=["Blazor (.NET 8)", "Entity Framework Core", "SQL Server", "Active Directory", "ZPL printing"],
         metric=None),
    dict(id="bi", name="Operational Power BI reporting", kind="Business intelligence · Internal",
         text="Rolling 365-day dashboards for downtime, equipment performance, production and maintenance backlog. Python and VBA scripts collect and clean the source data automatically, so reports are ready without being rebuilt by hand.",
         points=["Downtime and equipment performance trends", "Production and maintenance backlog views", "Automated data preparation in Python and VBA"],
         stack=["Power BI", "DAX", "Python", "VBA", "SQL Server"],
         metric=("~70%", "less manual reporting effort", "Hours spent compiling the same reports before and after automation.")),
]
OTHER = [
    ("Motor lifecycle system", "History of every motor: installs, failures, rewinds and replacements."),
    ("Canteen ticket system", "Digital meal tickets — now being upgraded with facial biometric verification."),
    ("Fleet maintenance system", "Service schedules and job cards for vehicles. In development."),
    ("Work order digitisation", "Moving paper work orders to digital — product owner role."),
    ("Store assistance parts lookup", "Quick lookup tool so artisans find the right part number first time."),
]
STAT_COUNT = len(PROJECTS) + len(OTHER)

SERVICES = [
    ("Websites", "web", "Fast, mobile-first websites that look professional and are easy to update.",
     ["Responsive design and build", "Online payments (Payfast and other gateways)", "Bookings, forms and WhatsApp integration", "Content management so you can edit text yourself", "Domain, hosting and email set-up"]),
    ("Mobile apps", "app", "Android apps for staff in the field or customers on the go, connected to the same data as your website.",
     ["Native Android apps", "Shared back-end and APIs with your web system", "Designed for use on site, with gloves on and in poor light", "Device roll-out support"]),
    ("Dashboards & business intelligence", "bi", "Power BI reporting that answers the questions management actually asks — updated automatically.",
     ["Power BI dashboards and KPI scorecards", "Data modelling and DAX measures", "Automated data refresh with Python or VBA", "Report design for boardroom and shop floor"]),
    ("Custom systems & databases", "sys", "When off-the-shelf software doesn't fit the way your business works.",
     ["SQL Server database design", "ASP.NET MVC web applications", "Web APIs to connect your systems", "Replacing spreadsheets and paper processes"]),
    ("Testing & go-live", "qa", "Every build is tested before your customers or staff see it.",
     ["Functional testing and bug fixing", "User acceptance testing with your team", "Data migration from old systems", "Go-live support and training"]),
    ("Ongoing support", "sup", "Software needs looking after. Monthly plans keep it secure, backed up and up to date.",
     ["Monthly maintenance plans", "Hourly rates for new features and fixes", "After-hours emergency support", "Hosting and renewals managed for you"]),
]

ICONS = {
    "web": '<rect x="3" y="5" width="26" height="20" rx="3"/><path d="M3 10h26"/>',
    "app": '<rect x="9" y="3" width="14" height="26" rx="3"/><path d="M14 25h4"/>',
    "bi": '<path d="M5 27V15M12 27V9M19 27V18M26 27V5"/>',
    "sys": '<ellipse cx="16" cy="7" rx="10" ry="3.5"/><path d="M6 7v18c0 1.9 4.5 3.5 10 3.5s10-1.6 10-3.5V7M6 16c0 1.9 4.5 3.5 10 3.5s10-1.6 10-3.5"/>',
    "qa": '<path d="M6 16.5l6 6 14-14"/>',
    "sup": '<path d="M16 4a12 12 0 1 0 12 12"/><path d="M16 9v7l5 3"/>',
}


def icon(k):
    return f'<svg viewBox="0 0 32 32" width="30" height="30" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'


STAGES = [
    ("Discovery", "A call or site visit to understand the process, the people who'll use the system and what success looks like."),
    ("Scope & quote", "A written scope with a fixed price and timeline. Nothing starts until you've approved it."),
    ("Design", "Screens and data structure agreed with you before any code is written."),
    ("Build & test", "Regular progress you can see and click through, tested against real scenarios."),
    ("Launch & support", "Go-live, training and handover — then a maintenance plan if you want one."),
]


def card(p, i, full=True):
    tags = "".join(f"<span>{s}</span>" for s in p["stack"])
    pts = "".join(f"<li>{x}</li>" for x in p["points"])
    met = ""
    if p.get("metric") and full:
        v, l, src = p["metric"]
        met = f'<div class="met"><b>{v}</b><span>{l}</span><small>{src}</small></div>'
    link = ""
    if p.get("note") and full:
        link = f'<p class="note live">{p["note"]}</p>'
    if p.get("link"):
        link = f'<a class="btn btn-line" href="{p["link"][1]}" target="_blank" rel="noopener">{p["link"][0]} &#8599;</a>'
    elif "Internal" in p["kind"] and full:
        link = '<p class="note">Internal system — not publicly accessible. A walkthrough can be arranged on request.</p>'
    body = f'<ul>{pts}</ul>{met}<div class="tags">{tags}</div>{link}' if full else f'<div class="tags">{tags}</div>{link}'
    feat = " feat" if full and p["id"] in ("plant", "autoglow") else ""
    return f"""<article class="proj glow{feat}" id="{p['id']}" style="--d:-{i*1.3:.1f}s">
  <div class="l"><p class="kind">{p['kind']}</p><h3>{p['name']}</h3><p class="desc">{p['text']}</p></div><div class="r">{body}</div>
</article>"""


PROJ_CSS = """<style>
.proj{padding:26px 26px 24px;display:flex;flex-direction:column;gap:12px}
.proj .l,.proj .r{display:flex;flex-direction:column;gap:12px}
.proj .r{flex:1}
.proj .kind{font-size:13px;font-weight:600;color:var(--pink)}
.proj .desc{color:var(--muted)}
.proj ul{margin:2px 0 0;padding-left:18px;display:grid;gap:5px;font-size:15px}
.proj ul li::marker{color:var(--pink-2)}
.proj .tags{margin-top:auto;padding-top:6px}
.proj .btn{align-self:flex-start;margin-top:6px}
.proj .note.live{color:#1f7a4d;font-weight:500}
.proj .note{font-size:13.5px;color:var(--muted);border-top:1px solid var(--line);padding-top:12px}
.met{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:12px;align-items:baseline;background:var(--soft);border-radius:10px;padding:12px 14px}
.met b{font:700 28px/1 var(--head);color:var(--pink)}
.met span{font-weight:600}
.met small{grid-column:1/-1;color:var(--muted);font-size:13px;margin-top:6px}
.pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:22px}
</style>"""


# ---------------------------------------------------------------- pages
def home():
    stats = [
        (str(STAT_COUNT), "systems built or in development", "Websites, apps, dashboards and internal tools — all listed on the Work page."),
        ("100%", "regulatory inspection adherence", "Plant-wide, on the inspection & maintenance platform."),
        ("~70%", "less manual reporting effort", "After automating Power BI data preparation with Python and VBA."),
        ("365 days", "of rolling operational data", "Downtime, production and backlog dashboards, refreshed automatically."),
    ]
    st = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span><small>{s}</small></div>' for v, l, s in stats)
    svc = "".join(f'<a class="svc" href="services.html#{k}">{icon(k)}<h3>{n}</h3><p>{d}</p></a>' for n, k, d, _ in SERVICES[:4])
    feat = "".join(card(p, i, full=False) for i, p in enumerate([PROJECTS[0], PROJECTS[1], PROJECTS[4]]))
    stg = "".join(f'<li><h3>{n}</h3><p>{d}</p></li>' for n, d in STAGES)
    return head("index.html", "Home", "Tee'sTechNet builds websites, Android apps, Power BI dashboards and custom business systems for South African businesses. Based in Piet Retief, Mpumalanga.") + header("index.html") + f"""
<style>
.hero{{background:radial-gradient(1000px 520px at 90% -10%,rgba(232,62,140,.2),transparent 65%),var(--ink);color:var(--on-dark);padding:clamp(48px,7vw,92px) 0 clamp(40px,6vw,76px)}}
.hero .wrap{{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:center}}
.hero h1 span{{color:var(--pink-3)}}
.hero .lede{{margin-top:20px}}
.hero .where{{margin-top:26px;font-size:14px;color:var(--on-dark-muted);display:flex;flex-wrap:wrap;gap:6px 18px}}
.hero .where span::before{{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--pink-2);margin-right:8px;vertical-align:middle}}
.arch{{background:var(--ink-2);border:1px solid rgba(255,255,255,.08);border-radius:18px;padding:14px;margin:0}}
.arch figcaption{{font-size:13px;color:var(--on-dark-muted);padding:8px 6px 2px}}
.arch .flow{{stroke-dasharray:5 7;animation:flow 1.6s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-24}}}}
@media (max-width:860px){{.hero .wrap{{grid-template-columns:1fr}}}}
.stats{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-bottom:1px solid var(--line)}}
.stat{{padding:30px 22px 28px;border-left:1px solid var(--line);display:flex;flex-direction:column;gap:4px}}
.stat:first-child{{border-left:0;padding-left:0}}
.stat b{{font:700 clamp(30px,3.4vw,40px)/1.05 var(--head);color:var(--text);white-space:nowrap}}
.stat span{{font-weight:600}}
.stat small{{color:var(--muted);font-size:13.5px;line-height:1.45}}
@media (max-width:900px){{.stats{{grid-template-columns:1fr 1fr}}.stat:nth-child(3){{border-left:0;padding-left:0}}.stat:nth-child(n+3){{border-top:1px solid var(--line)}}}}
@media (max-width:480px){{.stats{{grid-template-columns:1fr}}.stat{{border-left:0;padding-left:0}}.stat+.stat{{border-top:1px solid var(--line)}}}}
.svcs{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}}
@media (max-width:1000px){{.svcs{{grid-template-columns:1fr 1fr}}}}
@media (max-width:540px){{.svcs{{grid-template-columns:1fr}}}}
.svc{{display:block;text-decoration:none;padding:24px;border:1px solid var(--line);border-radius:var(--radius);background:#fff;transition:border-color .2s,transform .2s}}
.svc:hover{{border-color:var(--pink-2);transform:translateY(-2px)}}
.svc svg{{color:var(--pink);margin-bottom:14px}}
.svc p{{color:var(--muted);margin-top:8px;font-size:15px}}
.steps{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr))}}
.steps li{{padding:22px 18px 0 0;border-top:2px solid var(--line);position:relative}}
.steps li::before{{content:"";position:absolute;top:-7px;left:0;width:12px;height:12px;border-radius:50%;background:#fff;border:2px solid var(--pink)}}
.steps p{{color:var(--muted);font-size:15px;margin-top:8px}}
@media (max-width:900px){{.steps{{grid-template-columns:1fr}}.steps li{{border-top:0;border-left:2px solid var(--line);padding:0 0 22px 22px}}.steps li::before{{top:2px;left:-7px}}}}
</style>
<section class="hero"><div class="wrap">
  <div>
    <h1>Software that keeps your business running <span>long after launch.</span></h1>
    <p class="lede">I design and build websites, Android apps, Power BI dashboards and custom systems — the screens, the database, the back-end and the reporting — and I stay on to support them.</p>
    <div class="actions"><a class="btn btn-pink" href="contact.html">Request a consultation</a><a class="btn btn-ghost" href="{WA}{WA_MSG}" target="_blank" rel="noopener">{WA_ICON}WhatsApp me</a></div>
    <p class="where"><span>Piet Retief, Mpumalanga</span><span>Working with clients across South Africa</span></p>
  </div>
  <figure class="arch">
    <svg viewBox="0 0 520 400" role="img" aria-label="Diagram: Android app and web app connect through a Web API to a SQL Server database, which feeds Power BI dashboards">
      <defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f2836"/><stop offset="1" stop-color="#211b27"/></linearGradient></defs>
      <g fill="none" stroke="#f56aa6" stroke-width="2" opacity=".85">
        <path class="flow" d="M118 110 C 170 110, 190 190, 232 190"/>
        <path class="flow" d="M118 290 C 170 290, 190 210, 232 210"/>
        <path class="flow" d="M330 200 H 380"/>
        <path class="flow" d="M440 250 V 288"/>
      </g>
      <g font-family="Inter,system-ui,sans-serif" font-size="13" fill="#f4eff3" text-anchor="middle">
        <rect x="20" y="60" width="98" height="100" rx="12" fill="url(#g1)" stroke="#3a3140"/>
        <rect x="54" y="74" width="30" height="50" rx="6" fill="none" stroke="#ffb3d3" stroke-width="2"/><path d="M64 118h10" stroke="#ffb3d3" stroke-width="2"/>
        <text x="69" y="145">Android app</text>
        <rect x="20" y="240" width="98" height="100" rx="12" fill="url(#g1)" stroke="#3a3140"/>
        <rect x="42" y="256" width="54" height="38" rx="4" fill="none" stroke="#ffb3d3" stroke-width="2"/><path d="M42 264h54" stroke="#ffb3d3" stroke-width="2"/>
        <text x="69" y="325">Web app</text>
        <rect x="232" y="150" width="98" height="100" rx="12" fill="#e83e8c"/>
        <path d="M262 182l-10 18 10 18M300 182l10 18-10 18" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <text x="281" y="238" font-weight="600">Web API</text>
        <rect x="380" y="150" width="120" height="100" rx="12" fill="url(#g1)" stroke="#3a3140"/>
        <g stroke="#ffb3d3" stroke-width="2" fill="none"><ellipse cx="440" cy="174" rx="20" ry="7"/><path d="M420 174v26c0 4 9 7 20 7s20-3 20-7v-26M420 187c0 4 9 7 20 7s20-3 20-7"/></g>
        <text x="440" y="235">SQL Server</text>
        <rect x="380" y="288" width="120" height="92" rx="12" fill="url(#g1)" stroke="#3a3140"/>
        <g fill="#ffb3d3"><rect x="414" y="322" width="9" height="16" rx="2"/><rect x="428" y="310" width="9" height="28" rx="2"/><rect x="442" y="316" width="9" height="22" rx="2"/><rect x="456" y="302" width="9" height="36" rx="2"/></g>
        <text x="440" y="364">Power BI</text>
      </g>
      <text x="20" y="30" font-family="Inter,system-ui,sans-serif" font-size="13" fill="#b9adb6">One connected system, built end to end</text>
    </svg>
    <figcaption>The architecture behind the plant maintenance platform: field app and web app share one API, one database and one set of reports.</figcaption>
  </figure>
</div></section>

<section><div class="wrap"><div class="stats">{st}</div></div></section>

<section class="band"><div class="wrap">
  <div class="head2"><div><h2>What I build</h2></div><a class="btn btn-line" href="services.html">All services &rarr;</a></div>
  <div class="svcs">{svc}</div>
</div></section>

<section class="band soft">{PROJ_CSS}<div class="wrap">
  <div class="head2"><div><h2>Selected work</h2><p class="muted" style="margin-top:10px">Client websites and the enterprise systems I build and run on a production plant.</p></div><a class="btn btn-line" href="work.html">All projects &rarr;</a></div>
  <div class="pgrid">{feat}</div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head2"><div><h2>How a project runs</h2><p class="muted" style="margin-top:10px">Clear stages, written agreements and no surprises on the invoice.</p></div></div>
  <ol class="steps">{stg}</ol>
</div></section>
{CTA}""" + FOOT


def services():
    blocks = "".join(f"""<section class="srv" id="{k}">
  <div>{icon(k)}<h2>{n}</h2><p class="lede">{d}</p></div>
  <ul>{''.join(f'<li>{x}</li>' for x in items)}</ul>
</section>""" for n, k, d, items in SERVICES)
    jump = "".join(f'<a href="#{k}">{n}</a>' for n, k, _, _ in SERVICES)
    return head("services.html", "Services", "Websites, Android apps, Power BI dashboards, SQL databases and ASP.NET systems, testing and ongoing support from Tee'sTechNet.") + header("services.html") + f"""
<style>
.jump{{display:flex;flex-wrap:wrap;gap:8px;margin-top:28px}}
.jump a{{font-size:14px;color:var(--on-dark);text-decoration:none;border:1px solid rgba(255,255,255,.16);padding:9px 14px;border-radius:999px}}
.jump a:hover{{border-color:var(--pink-2)}}
.srv{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(20px,5vw,64px);padding:clamp(36px,5vw,56px) 0;border-top:1px solid var(--line)}}
.srv:first-child{{border-top:0;padding-top:0}}
.srv svg{{color:var(--pink);margin-bottom:14px}}
.srv .lede{{margin-top:12px;font-size:17px}}
.srv ul{{list-style:none;margin:0;padding:0;align-self:center}}
.srv li{{padding:13px 0 13px 30px;border-bottom:1px solid var(--line);position:relative}}
.srv li::before{{content:"";position:absolute;left:4px;top:20px;width:10px;height:6px;border-left:2px solid var(--pink);border-bottom:2px solid var(--pink);transform:rotate(-45deg)}}
@media (max-width:760px){{.srv{{grid-template-columns:1fr}}}}
</style>
<section class="pagehead"><div class="wrap">
  <p class="crumb">Services</p>
  <h1>Everything a business system needs, from one developer.</h1>
  <p class="lede">The interface your users see, the database underneath, the back-end that connects them and the reports management reads. One person accountable for all of it.</p>
  <nav class="jump" aria-label="Jump to a service">{jump}</nav>
</div></section>
<div class="band"><div class="wrap">{blocks}</div></div>
{CTA}""" + FOOT


def work():
    cards = "".join(card(p, i) for i, p in enumerate(PROJECTS))
    other = "".join(f'<li><h3>{n}</h3><p>{d}</p></li>' for n, d in OTHER)
    return head("work.html", "Work", "Projects by Tee'sTechNet: plant maintenance platform, repairables tracking system, Auto Glow car wash system, Beauty Plug by Tivetonkhe, Potential Hair Trader, stores labelling and Power BI reporting.") + header("work.html") + PROJ_CSS + f"""
<style>
.wk{{grid-template-columns:repeat(2,minmax(0,1fr))}}
.wk .feat{{grid-column:1/-1}}
@media (min-width:900px){{.wk .feat{{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:40px}}}}
@media (max-width:760px){{.wk{{grid-template-columns:1fr}}}}
.olist{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:0 32px}}
.olist li{{padding:18px 0;border-bottom:1px solid var(--line)}}
.olist p{{color:var(--muted);font-size:15px;margin-top:4px}}
</style>
<section class="pagehead"><div class="wrap">
  <p class="crumb">Work</p>
  <h1>Systems in daily use — on the shop floor and online.</h1>
  <p class="lede">Most of my work runs inside a production plant, where downtime costs money and audits are real. The same standards go into every client website.</p>
</div></section>
<section class="band soft"><div class="wrap"><div class="pgrid wk">{cards}</div></div></section>
<section class="band"><div class="wrap">
  <div class="head2"><div><h2>Also built</h2><p class="muted" style="margin-top:10px">Smaller internal tools, each replacing a paper form or a spreadsheet.</p></div></div>
  <ul class="olist">{other}</ul>
</div></section>
{CTA}""" + FOOT


PRICING_STYLE = """
<style>
table{width:100%;border-collapse:collapse;font-size:16px}
th{text-align:left;font:600 14px var(--body);color:var(--muted);padding:0 16px 12px 0;border-bottom:2px solid var(--text)}
td{padding:20px 16px 20px 0;border-bottom:1px solid var(--line);vertical-align:top}
td.price{font:700 19px/1.3 var(--head);color:var(--pink);white-space:nowrap}
td.what{color:var(--muted)}
th.price,td.price{text-align:right;padding-right:0}
.jump{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.jump a{color:#fff;text-decoration:none;font-weight:600;font-size:15px;padding:10px 16px;border:1px solid rgba(255,255,255,.22);border-radius:999px}
.jump a:hover{border-color:var(--pink-2)}
h3.sub{margin:48px 0 10px}
.bundle{margin-top:36px;padding:26px;border-radius:var(--radius);background:var(--soft);border:1px solid var(--line);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px;align-items:center}
.bundle p{color:var(--muted);margin-top:6px;max-width:60ch}
.bundle .amt{text-align:right}
.bundle .amt b{display:block;font:700 32px/1 var(--head);color:var(--pink);white-space:nowrap}
.bundle .amt s{color:var(--muted);font-size:14px}
.explain{padding:20px 22px;border-radius:var(--radius);background:#fff;border:1px solid var(--line);margin-bottom:26px;max-width:760px}
.explain p{color:var(--muted);margin-top:4px}
.apps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,255px),1fr));gap:18px}
.app{padding:24px;border:1px solid var(--line);border-radius:var(--radius);background:#fff;display:flex;flex-direction:column;gap:10px}
.app .p{font:700 27px/1.1 var(--head);color:var(--pink);white-space:nowrap}
.app .p small{font:500 14px var(--body);color:var(--muted)}
.app>p{color:var(--muted);font-size:15.5px}
.app ul{margin:0;padding-left:18px;font-size:15px;display:grid;gap:4px}
.app .eg{font-size:14px;color:var(--muted);margin-top:auto;padding-top:12px;border-top:1px solid var(--line)}
.app.glow{--d:-2s}
.app .flag{align-self:flex-start;font-size:12.5px;font-weight:600;padding:4px 10px;border-radius:999px;background:var(--pink);color:#fff}
@media(max-width:600px){td.price,th.price{text-align:left}.bundle{grid-template-columns:1fr}.bundle .amt{text-align:left}}
.fine{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:22px;margin-top:44px}
.fine div{padding:22px;background:var(--soft);border-radius:var(--radius)}
.fine p{color:var(--muted);font-size:15px;margin-top:6px}
@media(max-width:600px){table thead{display:none}table tr{display:grid;padding:14px 0;border-bottom:1px solid var(--line)}table td{border:0;padding:3px 0}}
</style>"""

# ---- Prices: change the numbers here, then rebuild ----
WEB_PACKAGES = [
    ("One-page site", "1 page with your services, contact details, WhatsApp button and map", "R2,950"),
    ("Starter site", "Up to 4 pages, photo gallery, price list and contact form", "R5,100"),
    ("Business site", "Up to 8 pages, custom design, enquiry forms and basic Google search setup", "R11,900"),
    ("Professional site", "Up to 15 pages, a page for each service, projects gallery and Google setup", "R21,200"),
    ("Online store", "Products, cart, Payfast or Yoco payments and order emails", "from R15,300"),
]
WEB_ADDONS = [
    ("Online booking system", "Clients pick a service and an open time; you confirm", "R3,400"),
    ("WhatsApp alerts + owner dashboard", "See and manage bookings or enquiries in one place", "R1,700"),
    ("CV or file upload", "Files sent straight to your inbox", "R1,700"),
    ("Online payments", "Payfast or Yoco", "R2,500"),
    ("Extra page", "Per page", "R700"),
    ("Hero video", "Your video edited, compressed and placed on the home page", "R850"),
    ("Photo or projects gallery", "Photos of your work, sized to load fast", "R850"),
    ("Google setup", "Google search and Google Business Profile", "R1,000"),
    ("Logo design", "A simple logo for your site and social media", "R1,300"),
    ("Writing your content", "Per page", "R400"),
    ("Business email setup", "e.g. info@yourbusiness.co.za", "R500"),
    ("Domain name", "Registered in your name, about R100–R150 a year", "At cost"),
]
BUNDLE = ("Salon bundle, for beauty and hair businesses",
          "Starter site, online booking, WhatsApp alerts with an owner dashboard, and Google setup.",
          "R9,800", "R11,200")
APPS = [  # (title, price, intro, bullets, example, featured)
    ("Simple business tool", "R15,000", "Replaces one paper form or spreadsheet.",
     ["Works in any browser", "1 to 3 screens", "Staff logins", "Export to Excel"],
     "inspection checklist, timesheet, visitor register", False),
    ("Web app + API", "R30,000", "A system you and your staff open in the browser, on a computer or phone.",
     ["Logins with staff roles", "Your own database", "Reports and dashboards", "Nothing to install"],
     "booking portal, stock system, client portal", False),
    ("Mobile app + API", "R34,000", "An Android app installed on your staff's phones.",
     ["Can work with weak signal and sync later", "Camera and barcode scanning", "Your own database", "Installed on your phones or the Play Store"],
     "field inspections, deliveries, job cards", False),
    ("Mobile app + web app + API", "R55,000", "Staff use the phone app. You run the business from the web app.",
     ["Everything in the two above", "One shared database", "Owner reports", "SMS alerts to your customers"],
     "the Auto Glow car wash system", True),
]
APP_OPTIONS = [
    ("Rent a ready-made system", "Use one of my existing systems, such as Auto Glow, set up for your business. No big build cost.", "R17,000 setup<br>+ R3,400 / month"),
    ("iPhone version", "Added to any mobile app", "On enquiry"),
    ("SMS alerts", "Billed on use", "R0.30 / SMS"),
]
CARE = [
    ("Basic care", "Small sites: price and photo updates, small fixes", "R400 / month"),
    ("Business care", "Business sites: updates, backups, form checks and a monthly report", "R800 / month"),
    ("System support", "Apps and systems: hosting, bug fixes and support", "R3,400 / month"),
    ("New features and fixes", "Work outside a plan, estimated before it starts", "R850 / hour"),
    ("After-hours emergency", "When a live system goes down outside business hours", "R1,800 / hour"),
]


def price_table(cols, rows):
    head_ = f'<thead><tr><th>{cols[0]}</th><th>{cols[1]}</th><th class="price">Price</th></tr></thead>'
    body = "".join(f'  <tr><td><b>{a}</b></td><td class="what">{b}</td><td class="price">{c}</td></tr>\n' for a, b, c in rows)
    return f'<table class="stack">{head_}<tbody>\n{body}  </tbody></table>'


def ask(wa_text, label, subject):
    return (f'<div class="actions"><a class="btn btn-wa" href="{WA}?text={wa_text}" target="_blank" rel="noopener">{label}</a>'
            f'<a class="btn btn-line" href="mailto:{EMAIL}?subject={subject}">Email {EMAIL}</a></div>')


def pricing():
    def app_card(t, p, intro, bullets, eg, feat):
        cls, flag = ("app glow", '<span class="flag">Full system</span>') if feat else ("app", "")
        lis = "".join(f"<li>{b}</li>" for b in bullets)
        return (f'    <article class="{cls}">{flag}<h3>{t}</h3><div class="p"><small>from</small> {p}</div>'
                f'<p>{intro}</p><ul>{lis}</ul><p class="eg">e.g. {eg}</p></article>\n')
    apps = "".join(app_card(*a) for a in APPS)
    bt, bd, bp, bs = BUNDLE
    desc = "Tee'sTechNet prices: websites from R2,950, apps and business systems from R15,000, monthly care from R400."
    return head("pricing.html", "Pricing", desc) + header("pricing.html") + PRICING_STYLE + f"""
<section class="pagehead"><div class="wrap">
  <p class="crumb">Pricing</p>
  <h1>Clear prices for websites and apps.</h1>
  <p class="lede">Websites and apps are priced separately below. Find what fits, then WhatsApp or email me. I'll ask a few questions and send you a written quote.</p>
  <nav class="jump" aria-label="Price sections"><a href="#websites">Websites</a><a href="#apps">Apps &amp; software</a><a href="#care">Monthly care</a></nav>
</div></section>
<section class="band" id="websites"><div class="wrap">
  <div class="head2"><div><h2>Websites</h2><p class="muted" style="margin-top:10px">Once-off build prices. Every site works on phones and has a WhatsApp button.</p></div></div>
  {price_table(("Package", "What's included"), WEB_PACKAGES)}

  <h3 class="sub">Add-ons</h3>
  {price_table(("Add-on", "Details"), WEB_ADDONS)}

  <div class="bundle">
    <div><h3>{bt}</h3><p>{bd}</p></div>
    <div class="amt"><b>{bp}</b><s>{bs} separately</s></div>
  </div>

  {ask("Hi%20Tee%27sTechNet%2C%20I%27d%20like%20a%20quote%20for%20a%20website.", "WhatsApp me about a website", "Website%20quote")}
</div></section>

<section class="band soft" id="apps"><div class="wrap">
  <div class="head2"><div><h2>Apps &amp; software</h2><p class="muted" style="margin-top:10px">For businesses that need more than a website: a system with logins that stores your data and does the work. These are starting prices; the final price depends on how many screens and reports you need.</p></div></div>
  <div class="explain"><b>Every app includes its API.</b><p>The API is the engine in the background. It keeps your data safe in one database and lets your phone app and web app share it.</p></div>
  <div class="apps">
{apps}  </div>

  <h3 class="sub">Other options</h3>
  {price_table(("Option", "Details"), APP_OPTIONS)}

  {ask("Hi%20Tee%27sTechNet%2C%20I%27d%20like%20to%20ask%20about%20an%20app%20or%20system.", "WhatsApp me about an app", "App%20or%20system%20enquiry")}
</div></section>

<section class="band" id="care"><div class="wrap">
  <div class="head2"><div><h2>Monthly care and hourly rates</h2><p class="muted" style="margin-top:10px">Keeps your website or system secure, backed up and up to date after launch.</p></div></div>
  {price_table(("Plan", "For"), CARE)}
  <div class="fine">
    <div><h3>How quotes work</h3><p>Pick what fits and WhatsApp or email me. I'll ask a few questions, then send a written quote with a fixed price and timeline. Work starts once you approve it.</p></div>
    <div><h3>Payment</h3><p>Websites: 50% to start and 50% at go-live. Apps are paid in milestones, so you pay as you see working software.</p></div>
    <div><h3>Your code, your data</h3><p>On final payment you own the code and the data. Nothing is locked to me.</p></div>
  </div>
</div></section>
{CTA}""" + FOOT


def about():
    skills = ["C# / ASP.NET MVC", "Web API", "Xamarin (Android)", "SQL Server", "Power BI & DAX", "Python", "JavaScript", "Azure DevOps & Git"]
    sk = "".join(f"<span>{s}</span>" for s in skills)
    return head("about.html", "About", "Nkosingiphile Olwethuthando Nhlengethwa, founder of Tee'sTechNet: software and BI developer, Piet Retief, Mpumalanga.") + header("about.html") + f"""
<style>
.about{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(28px,6vw,80px)}}
.about .body p{{font-size:17px}}
.about .body p+p{{margin-top:16px}}
.side-col{{display:grid;gap:20px;align-content:start}}
.portrait{{margin:0;border-radius:18px;overflow:hidden;background:var(--ink);position:relative;box-shadow:0 24px 50px -28px rgba(20,16,23,.55)}}
.portrait img{{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}}
.portrait figcaption{{position:absolute;left:0;right:0;bottom:0;padding:44px 20px 18px;background:linear-gradient(transparent,rgba(20,16,23,.9));color:#fff;display:grid;gap:2px}}
.portrait figcaption span{{font-size:14px;color:var(--pink-3)}}
.facts{{border:1px solid var(--line);border-radius:var(--radius);padding:8px 24px;margin:0}}
@media(max-width:820px){{.portrait{{max-width:420px}}}}
.facts div{{padding:16px 0;border-bottom:1px solid var(--line)}}
.facts div:last-child{{border:0}}
.facts dt{{font-size:13.5px;color:var(--muted)}}
.facts dd{{margin:3px 0 0;font-weight:600;overflow-wrap:anywhere}}
@media(max-width:820px){{.about{{grid-template-columns:1fr}}}}
</style>
<section class="pagehead"><div class="wrap">
  <p class="crumb">About</p>
  <h1>Nkosingiphile Olwethuthando Nhlengethwa</h1>
  <p class="lede">Founder of Tee'sTechNet. Software and business intelligence developer.</p>
</div></section>
<section class="band"><div class="wrap about">
  <div class="body">
    <p>I build software for environments where it has to work every day. My main work is a three-tier plant inspection and maintenance platform — an Android field app, a web admin app, Web APIs and a SQL Server database, with Power BI reporting on top — that I own and maintain on a production plant.</p>
    <p>That work shapes how I approach every client project: understand the real process first, design the data properly, test with the people who'll use it, and stay available after launch.</p>
    <p>Tee'sTechNet brings the same approach to small and growing businesses — from a car wash management system and booking websites for local salons to a competition platform with online payments.</p>
    <p>I'm currently completing a BSc Honours in Computing, specialising in Data Science.</p>
    <div class="tags" style="margin-top:26px">{sk}</div>
    <div class="actions"><a class="btn btn-pink" href="contact.html">Work with me</a><a class="btn btn-line" href="{LINKEDIN}" target="_blank" rel="noopener">View LinkedIn &#8599;</a></div>
  </div>
  <aside class="side-col">
  <figure class="portrait"><img src="assets/founder.jpg" alt="Nkosingiphile Olwethuthando Nhlengethwa, founder of Tee'sTechNet" width="700" height="875" loading="eager"><figcaption><b>Nkosingiphile Olwethuthando Nhlengethwa</b><span>Founder, Tee'sTechNet</span></figcaption></figure>
  <dl class="facts">
    <div><dt>Based in</dt><dd>Piet Retief, Mpumalanga</dd></div>
    <div><dt>Focus</dt><dd>Business systems, Android apps, Power BI, websites</dd></div>
    <div><dt>Studying</dt><dd>BSc Honours in Computing (Data Science)</dd></div>
    <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
    <div><dt>Phone</dt><dd><a href="tel:{PHONE_INTL}">{PHONE}</a></dd></div>
  </dl>
  </aside>
</div></section>
{CTA}""" + FOOT


def contact():
    needs = ["Website", "Mobile app", "Dashboard / BI", "Custom system", "Ongoing support", "Not sure yet"]
    nd = "".join(f'<label class="chip"><input type="radio" name="need" value="{n}"{" checked" if i == 0 else ""}><span>{n}</span></label>' for i, n in enumerate(needs))
    opt = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
    return head("contact.html", "Contact", f"Request a consultation with Tee'sTechNet. WhatsApp or call {PHONE}, or send your project details online.") + header("contact.html") + f"""
<style>
.cgrid{{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:clamp(28px,6vw,72px)}}
form{{display:grid;gap:20px}}
fieldset{{border:0;margin:0;padding:0}}
legend,label.l{{font-weight:600;font-size:15px;margin-bottom:8px;display:block;padding:0}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip{{position:relative}}
.chip input{{position:absolute;opacity:0;inset:0}}
.chip span{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:1px solid var(--line);border-radius:10px;cursor:pointer;font-size:15px}}
.chip input:checked+span{{border-color:var(--pink);background:#fdeef5;color:#a01f5d;font-weight:600}}
.chip input:focus-visible+span{{outline:3px solid var(--pink-2);outline-offset:2px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
input[type=text],input[type=email],select,textarea{{width:100%;font:16px var(--body);padding:12px 14px;border:1px solid #d9ced5;border-radius:10px;background:#fff;color:var(--text);min-height:48px}}
textarea{{min-height:140px;resize:vertical}}
input:focus,select:focus,textarea:focus{{outline:none;border-color:var(--pink);box-shadow:0 0 0 3px rgba(232,62,140,.18)}}
.req{{color:var(--pink)}}
#msg{{font-size:15px;padding:14px 16px;border-radius:10px;background:var(--soft);display:none}}
.side{{display:grid;gap:14px;align-content:start}}
.side .box{{display:block;padding:20px 22px;border:1px solid var(--line);border-radius:var(--radius);text-decoration:none}}
.side a.box:hover{{border-color:var(--pink-2)}}
.side small{{color:var(--muted);font-size:13.5px;display:block}}
.side b{{font-size:17px;overflow-wrap:anywhere}}
@media(max-width:820px){{.cgrid{{grid-template-columns:1fr}}}}
@media(max-width:520px){{.two{{grid-template-columns:1fr}}}}
</style>
<section class="pagehead"><div class="wrap">
  <p class="crumb">Contact</p>
  <h1>Request a consultation</h1>
  <p class="lede">Tell me what you need. I'll reply with questions or a proposed next step.</p>
</div></section>
<section class="band"><div class="wrap cgrid">
  <form id="f" novalidate>
    <fieldset><legend>What do you need?</legend><div class="chips">{nd}</div></fieldset>
    <div class="two">
      <div><label class="l" for="name">Your name <span class="req">*</span></label><input type="text" id="name" autocomplete="name" required></div>
      <div><label class="l" for="email">Email <span class="req">*</span></label><input type="email" id="email" autocomplete="email" required></div>
    </div>
    <div><label class="l" for="co">Company (optional)</label><input type="text" id="co" autocomplete="organization"></div>
    <div class="two">
      <div><label class="l" for="budget">Budget</label><select id="budget">{opt(["Not sure yet", "Under R10,000", "R10,000 – R25,000", "R25,000 – R75,000", "R75,000+"])}</select></div>
      <div><label class="l" for="time">Timeline</label><select id="time">{opt(["Flexible", "As soon as possible", "Within a month", "1–3 months"])}</select></div>
    </div>
    <div><label class="l" for="det">What should the system do? <span class="req">*</span></label><textarea id="det" required placeholder="e.g. Customers should book appointments online and get a WhatsApp confirmation."></textarea></div>
    <p id="msg" role="status"></p>
    <div><div class="actions" style="margin-top:0"><button class="btn btn-wa" type="submit" value="wa">{WA_ICON}Send on WhatsApp</button><button class="btn btn-pink" type="submit" value="email">Send by email</button></div><p class="muted small" style="margin-top:10px">Either button opens WhatsApp or your email app with your details already filled in — just press send.</p></div>
  </form>
  <aside class="side">
    <a class="box wa" href="{WA}{WA_MSG}" target="_blank" rel="noopener"><small>WhatsApp — quickest reply</small><b>{PHONE}</b><span class="btn btn-wa" style="margin-top:12px">{WA_ICON}Chat on WhatsApp</span></a>
    <a class="box" href="mailto:{EMAIL}"><small>Email</small><b>{EMAIL}</b></a>
    <a class="box" href="tel:{PHONE_INTL}"><small>Phone</small><b>{PHONE}</b></a>
    <a class="box" href="{LINKEDIN}" target="_blank" rel="noopener"><small>LinkedIn</small><b>Olwethuthando Phile &#8599;</b></a>
    <div class="box"><small>Location</small><b>Piet Retief, Mpumalanga</b><small style="margin-top:4px">Remote work for clients anywhere in South Africa.</small></div>
  </aside>
</div></section>
<script>
{{
  const TO='{EMAIL}';
  const f=document.getElementById('f'),m=document.getElementById('msg'),v=id=>document.getElementById(id).value.trim();
  const say=t=>{{m.style.display='block';m.textContent=t}};
  f.addEventListener('submit',e=>{{
    e.preventDefault();
    const via=(e.submitter&&e.submitter.value)||'wa';
    const miss=[['name','your name'],['email','your email'],['det','what the system should do']].filter(([i])=>!v(i));
    if(miss.length){{say('Please add '+miss.map(x=>x[1]).join(', ')+'.');document.getElementById(miss[0][0]).focus();return}}
    if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v('email'))){{say('Please check your email address.');document.getElementById('email').focus();return}}
    const need=f.querySelector('input[name=need]:checked').value;
    const body=['Need: '+need,'Name: '+v('name'),'Email: '+v('email'),'Company: '+(v('co')||'-'),'Budget: '+v('budget'),'Timeline: '+v('time'),'','Details:',v('det')].join('\\n');
    if(via==='wa'){{
      const w=window.open('{WA}?text='+encodeURIComponent('Hi, I would like a consultation.\\n\\n'+body),'_blank','noopener');
      if(!w)location.href='{WA}?text='+encodeURIComponent(body);
      say('WhatsApp should open with your message ready. If it does not, message {PHONE} on WhatsApp directly.');
    }}else{{
      location.href='mailto:'+TO+'?subject='+encodeURIComponent('Consultation request: '+need)+'&body='+encodeURIComponent(body);
      say('Your email app should open with the message ready to send. If it does not, email '+TO+' directly.');
    }}
  }});
}}
</script>""" + FOOT


def main():
    for fn, build in [("index.html", home), ("services.html", services), ("work.html", work),
                      ("pricing.html", pricing), ("about.html", about), ("contact.html", contact)]:
        (OUT / fn).write_text(build(), encoding="utf-8")
    (OUT / "site.webmanifest").write_text(json.dumps({
        "name": "Tee'sTechNet", "short_name": "Tee'sTechNet", "start_url": "./", "display": "standalone",
        "background_color": "#141017", "theme_color": "#141017",
        "icons": [{"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    urls = "".join(f"<url><loc>{BASE}{'' if f == 'index.html' else f}</loc></url>" for f, _ in PAGES)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    print("built; project count =", STAT_COUNT, "; email =", EMAIL)


if __name__ == "__main__":
    main()
