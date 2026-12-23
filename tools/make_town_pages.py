"""Builds the 7 town pages, the blog and sitemap.xml.
Run from the repo root:  python3 tools/make_town_pages.py
Town pages are written to <slug>/index.html (e.g. york/index.html).
Blog posts live in tools/posts/ (see make_blog.py)."""
import json
from pathlib import Path
import make_blog
from shared import SITE, WA, CLIENT, ORG, icon, tick, plain, head, header, footer

# True keeps every page (home, towns, blog) out of Google. False = open to Google.
HIDE_FROM_GOOGLE = False
NOINDEX_TAG = '<meta name="robots" content="noindex"><!-- PRE-LAUNCH: set by HIDE_FROM_GOOGLE in tools/make_town_pages.py -->\n'

# Date the town pages last really changed. Google reads it in sitemap.xml.
TOWNS_UPDATED = "2026-12-23"

# TOWN FACTS. p = pay per parcel in pence, pc = postcode area.
#   lead     line under the headline
#   road     the usual way there from Leeds
#   area_h   heading of the local section
#   areas    places in that postcode area (general geography, not a promise of a route there)
#   tips     local driving points: (icon, bold line, small line)
#   faqs     questions only this town gets: (question, answer)
# Optional: postcodes="YO1, YO10, YO24" once known, and
#   photo="leeds-van.jpg", photo_alt="..." for a real photo saved in assets/img/photos/ (1280 x 720).
TOWNS = [
  dict(slug="leeds", name="Leeds", region="West Yorkshire", p=80, pc="LS",
       lead="Load at our Leeds depot and deliver in Leeds. No long drive to your first drop.",
       road="Your first drop is in the same city",
       area_h="LS postcodes, from Headingley to Morley.",
       areas=["City centre", "Headingley", "Chapel Allerton", "Roundhay", "Seacroft", "Cross Gates", "Beeston", "Armley", "Horsforth", "Pudsey", "Morley", "Garforth"],
       tips=[("route", "The shortest run from the depot", "The depot is in Leeds, so less of your day goes on getting to the first drop"),
             ("check", "No Clean Air Zone charge", "Leeds doesn't have one, so older vans pay nothing extra")],
       faqs=[("Which parts of Leeds would I deliver in?", "LS postcodes cover the whole city, from the centre out to places like Horsforth, Pudsey, Morley and Garforth. Your route is one small part of that. We confirm the exact postcodes when we offer you the route."),
             ("Is there a Clean Air Zone charge in Leeds?", "No. Leeds doesn't charge cars or vans to drive in the city. Bradford does have a zone, which affects some older vans.")]),
  dict(slug="bradford", name="Bradford", region="West Yorkshire", p=80, pc="BD",
       lead="Load at our Leeds depot, then deliver in one tight Bradford postcode.",
       road="Leeds to Bradford is the A647, or the M621 and M606",
       area_h="BD postcodes, from Bradford to Bingley.",
       areas=["City centre", "Manningham", "Eccleshill", "Idle", "Wibsey", "Great Horton", "Thornton", "Queensbury", "Shipley", "Baildon", "Bingley", "Cleckheaton"],
       tips=[("van", "Got an older van? Check it first", "Bradford's Clean Air Zone charges vans £9 a day unless they're Euro 6 diesel or Euro 4 petrol. Private cars aren't charged"),
             ("route", "Close to Leeds", "The A647, or the M621 and M606")],
       faqs=[("Do I pay the Bradford Clean Air Zone charge?", 'Cars don\'t pay. Vans pay £9 a day unless they meet Euro 6 for diesel or Euro 4 for petrol. The zone covers the area inside the outer ring road, plus Shipley and Saltaire. Check your van on <a href="https://www.gov.uk/clean-air-zones" target="_blank" rel="noopener">GOV.UK</a> before you apply.'),
             ("Which parts of Bradford would I deliver in?", "BD postcodes cover the city and places around it like Shipley, Baildon, Bingley, Queensbury and Cleckheaton. Your route is one small part of that. We confirm the exact postcodes when we offer you the route.")]),
  dict(slug="wakefield", name="Wakefield", region="West Yorkshire", p=80, pc="WF",
       lead="Load at our Leeds depot, then head down the M1 to one tight Wakefield postcode.",
       road="Leeds to Wakefield is the M1 or the A61",
       area_h="WF postcodes, from Wakefield to Pontefract.",
       areas=["City centre", "Outwood", "Sandal", "Horbury", "Ossett", "Normanton", "Castleford", "Pontefract", "Featherstone", "Dewsbury", "Batley", "Mirfield"],
       tips=[("route", "Straight down the M1 or A61", "Wakefield is the next city south of Leeds"),
             ("pin", "WF is more than Wakefield", "It takes in Castleford, Pontefract, Dewsbury and Batley too. Tell us which side suits you")],
       faqs=[("Does the Wakefield route cover Castleford, Pontefract or Dewsbury?", "They're all WF postcodes, so a WF route could be in any of them. Tell us where you live when you message. We confirm the exact postcodes when we offer you the route."),
             ("How do I get to Wakefield from the depot?", "By the M1 or the A61. You load at our Leeds depot first, then drive to your first drop.")]),
  dict(slug="huddersfield", name="Huddersfield", region="West Yorkshire", p=80, pc="HD",
       lead="Load at our Leeds depot, then take the M62 to one tight Huddersfield postcode.",
       road="Leeds to Huddersfield is the M62",
       area_h="HD postcodes, from Huddersfield to Holmfirth.",
       areas=["Town centre", "Lindley", "Marsh", "Birkby", "Almondbury", "Newsome", "Golcar", "Slaithwaite", "Brighouse", "Kirkburton", "Honley", "Holmfirth"],
       tips=[("route", "Quickest by the M62", "Leave Leeds on the M621, then join the M62 west"),
             ("van", "Hilly, with valley villages", "Good brakes and tyres matter here, most of all in winter")],
       faqs=[("Does the Huddersfield route cover Brighouse or Holmfirth?", "Both have HD postcodes (Brighouse is HD6 and Holmfirth is HD9), so an HD route could be in either. We confirm the exact postcodes when we offer you the route."),
             ("Is a car big enough for Huddersfield?", "Yes, you can use a car or a short-wheelbase van. The area is hilly, so your vehicle needs good brakes and tyres.")]),
  dict(slug="halifax", name="Halifax", region="West Yorkshire", p=80, pc="HX",
       lead="Load at our Leeds depot, then deliver in one tight Halifax postcode.",
       road="Leeds to Halifax is the A58, or the M62",
       area_h="HX postcodes, from Halifax to Hebden Bridge.",
       areas=["Town centre", "Savile Park", "Ovenden", "Illingworth", "Northowram", "Hipperholme", "Shelf", "Elland", "Greetland", "Sowerby Bridge", "Mytholmroyd", "Hebden Bridge"],
       tips=[("van", "Steep hills and narrow streets", "A car or SWB van is a good fit. Keep your brakes and tyres in good order"),
             ("route", "The A58, or the M62", "Two ways in from Leeds")],
       faqs=[("Does the Halifax route cover Hebden Bridge or Elland?", "Both have HX postcodes (Elland is HX5 and Hebden Bridge is HX7), so an HX route could be in either. We confirm the exact postcodes when we offer you the route."),
             ("Is Brighouse part of the Halifax route?", 'No. Brighouse is an HD postcode, so it comes under our <a href="../huddersfield/">Huddersfield route</a>.')]),
  dict(slug="harrogate", name="Harrogate", region="North Yorkshire", p=100, pc="HG",
       lead="£1.00 a parcel. That's 20p more than our West Yorkshire routes.",
       road="Leeds to Harrogate is the A61",
       area_h="HG postcodes, from Harrogate to Ripon.",
       areas=["Town centre", "Bilton", "Jennyfields", "Starbeck", "Oatlands", "Pannal", "Killinghall", "Knaresborough", "Spofforth", "Ripley", "Pateley Bridge", "Ripon"],
       tips=[("route", "Straight up the A61", "Harrogate is directly north of Leeds"),
             ("pin", "Town streets and villages", "HG takes in Harrogate, Knaresborough, Ripon and the villages between them")],
       faqs=[("How much more does Harrogate pay than Leeds?", "20p more per parcel. Harrogate pays £1.00 and Leeds pays 80p. On 200 parcels a day that's £200 instead of £160, before costs."),
             ("Does the Harrogate route cover Knaresborough or Ripon?", "Both have HG postcodes (Knaresborough is HG5 and Ripon is HG4), so an HG route could be in either. We confirm the exact postcodes when we offer you the route.")]),
  dict(slug="york", name="York", region="North Yorkshire", p=100, pc="YO",
       lead="£1.00 a parcel. Load at our Leeds depot, then take the A64 to York.",
       road="Leeds to York is the A64",
       area_h="YO postcodes, in and around York.",
       areas=["City centre", "Acomb", "Dringhouses", "Clifton", "Heworth", "Huntington", "Haxby", "Strensall", "Fulford", "Heslington", "Osbaldwick", "Stamford Bridge"],
       tips=[("calendar", "City centre streets close to vehicles", "Most are closed from 10.30am to 5pm every day, so centre drops need doing early"),
             ("route", "Straight along the A64", "The main road from Leeds to York")],
       faqs=[("Can I drive into York city centre to deliver?", "Before 10.30am or after 5pm, on most streets. In between, the main shopping streets are closed to most vehicles, seven days a week. Outside the centre this doesn't affect you."),
             ("How much more does York pay than Leeds?", "20p more per parcel. York pays £1.00 and Leeds pays 80p. On 200 parcels a day that's £200 instead of £160, before costs.")]),
]

FACT_DEFAULTS = dict(postcodes="", routes_open="2+ jobs open", start="Start time 7am onwards", photo="", photo_alt="")

def money(p): return "£1.00" if p == 100 else f"{p}p"
def gbp(x): return f"£{x:,.0f}"

def faqs_for(t):
    """Questions every town gets, with this town's figures, around the ones only it gets."""
    n, r = t["name"], money(t["p"])
    lo, hi = gbp(100 * t["p"] / 100), gbp(200 * t["p"] / 100)
    return [
        (f"How much do delivery drivers earn in {n}?", f"We pay {r} per parcel in {n}. 100 parcels a day makes {lo} and 200 makes {hi}. That's before your costs, like fuel, insurance and tax."),
        *t["faqs"],
        ("Who would I be delivering for?", f"You'd work with Harlem Group and deliver parcels for {CLIENT}."),
        ("Do I need my own van?", "You need your own vehicle, but a car is fine. So is a short-wheelbase van. If you have a long-wheelbase van, message us about other routes."),
        ("What insurance do I need?", 'Hire and reward insurance, also called courier insurance. Normal car or van insurance doesn\'t cover you to deliver parcels for payment. <a href="../blog/insurance-for-parcel-delivery/">Read our insurance guide</a>.'),
        (f"Can I do delivery driving in {n} with no experience?", "Yes. Parcel experience helps, but you don't need it. New drivers start on 100 to 120 parcels a day and build up to 200 or more."),
        ("How do I apply?", f"WhatsApp 07933 997943. Tell us your name, your vehicle and where you live. You can often start the same week, once your packs are checked and your insurance is in place."),
    ]

def page(t):
    r = money(t["p"]); n = t["name"]; url = f"{SITE}{t['slug']}/"
    day200 = gbp(200 * t["p"] / 100)  # pay for 200 parcels: £160 at 80p, £200 at £1.00
    rows = "".join(
        f'<tr><th scope="row">{q}</th><td class="num">{gbp(q*t["p"]/100)}</td><td class="num">{gbp(q*t["p"]/100*5)}</td></tr>'
        for q in (100, 150, 200))
    others = "".join(
        f'<li><a href="../{o["slug"]}/"><b>{o["name"]}</b><span class="{"up" if o["p"]==100 else ""}">{money(o["p"])}</span></a></li>'
        for o in TOWNS if o is not t)
    wa_msg = f"Hi Harlem Group, I'd like to apply for the {n} route ({r} per parcel).\nVehicle: \nI live in: "
    wa_btn = f'<a class="btn sky hero-wa" href="https://wa.me/{WA}" data-wa="{wa_msg}" target="_blank" rel="noopener"><svg class="ic wa" aria-hidden="true"><use href="#i-wa"/></svg>WhatsApp about {n}</a>'
    routes_li = tick("check", t["routes_open"], "Message us to claim one") if t["routes_open"] else ""
    photo = f'''    <figure class="photo photo-after real">
      <img src="../assets/img/photos/{t["photo"]}" width="1280" height="720" alt="{t["photo_alt"]}" loading="lazy" decoding="async">
    </figure>
''' if t["photo"] else ""
    faqs = faqs_for(t)
    faq_html = "".join(f'''
      <details>
        <summary>{q}{icon("plus")}</summary>
        <p>{a}</p>
      </details>''' for q, a in faqs)
    ld = {
      "@context": "https://schema.org",
      "@graph": [
        ORG,
        {"@type": "JobPosting",
         "title": "Self-employed multi-drop delivery driver",
         "description": f"<p>Permanent Monday to Saturday parcel delivery route in {n} ({t['pc']} postcodes), starting from our Leeds depot. You deliver parcels for {CLIENT}.</p><p>Paid {r} per parcel, paid weekly. 200 parcels a day makes {day200}. Self-employed.</p><p>New drivers start on 100 to 120 parcels a day, rising to 200+ once you're settled in. Experienced parcel drivers can start on a high-volume route straight away.</p><p>You need a car or SWB van, hire &amp; reward insurance, a full UK driving licence with no more than 6 points and the right to work in the UK. Parcel experience preferred, not essential.</p><p>WhatsApp 07933 997943 to apply.</p>",
         "identifier": {"@type": "PropertyValue", "name": "Harlem Group", "value": f"HG-{t['slug'].upper()}"},
         "datePosted": "2026-11-23", "employmentType": "CONTRACTOR", "directApply": False,
         "hiringOrganization": ORG,
         "jobLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "addressLocality": n, "addressRegion": t["region"], "addressCountry": "GB"}},
         "baseSalary": {"@type": "MonetaryAmount", "currency": "GBP", "value": {"@type": "QuantitativeValue", "minValue": t["p"], "maxValue": 2 * t["p"], "unitText": "DAY"}}},
        {"@type": "FAQPage", "@id": f"{url}#faq", "mainEntity": [
          {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in faqs]},
        {"@type": "BreadcrumbList", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Routes", "item": f"{SITE}#routes"},
          {"@type": "ListItem", "position": 2, "name": n, "item": url}]}
      ]}
    return head("../", url,
        f"Delivery Driver Jobs in {n} · {r} a parcel · Harlem Group",
        f"Self-employed courier and multi-drop delivery driver jobs in {n} ({t['pc']} postcodes). Car or van. {r} per parcel, paid weekly, Mon–Sat. WhatsApp 07933 997943 to apply.",
        f"Drivers wanted in {n} · {r} a parcel · Harlem Group", ld,
        NOINDEX_TAG if HIDE_FROM_GOOGLE else "") + f'''<body class="town-page">
{header("../", "../#routes", "All routes")}
<main id="main">
<section class="hero town-hero">
  <div class="wrap">
    <div class="eyebrow-row">
      <span class="where">{icon("pin")}{n} route · from our Leeds depot</span>
    </div>
    <h1 class="town-title">Delivery driver jobs in {n}</h1>
    <div class="banner"><b>{r} a parcel</b><span>200 parcels a day makes {day200}</span></div>
    <p class="lead">{t['lead']}</p>
    {wa_btn}
  </div>
</section>

<section class="section" aria-labelledby="glance-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">The {n} route</span><h2 id="glance-h">Mon–Sat. Paid weekly. {t['pc']} postcodes.</h2></div>
    <ul class="ticks">
      {tick("wallet", f"{r} per parcel", "Paid weekly, self-employed")}
      {tick("calendar", "Monday to Saturday", "Permanent route, tell us your days")}
      {tick("pin", t["postcodes"] or f"{t['pc']} postcodes in {n}", "Exact postcodes confirmed when you're offered the route")}
      {tick("box", "Parcels for Yodel", "Now called InPost")}
      {routes_li}
    </ul>
{photo}  </div>
</section>

<section class="section" aria-labelledby="pay-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">Pay in {n}</span><h2 id="pay-h">200 parcels × {r} = {day200} a day.</h2></div>
    <ul class="ticks ramp">
      {tick("box", "Start on 100–120 parcels a day", "Then up to 200+ once you've settled in")}
      {tick("bolt", "Experienced? Start on high volume", "Tell us your experience when you message")}
    </ul>
    <div class="route-table-wrap">
      <table class="rtable town-pay">
        <caption class="sr">What you could earn on the {n} route</caption>
        <thead><tr><th scope="col">Parcels a day</th><th scope="col" class="num">Per day</th><th scope="col" class="num">5 days</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
    </div>
    <p class="small-print">Before costs. You pay your own fuel, vehicle, insurance, tax and National Insurance. <a href="../#calculator">Open the full pay calculator</a></p>
  </div>
</section>

<section class="section" aria-labelledby="day-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">A day on the route</span><h2 id="day-h">Load in Leeds. Deliver in {n}.</h2></div>
    <ol class="track">
      <li><span class="d" aria-hidden="true">{icon("pin")}</span><div><b>Get to our Leeds depot</b><small>{t['start'] or 'Start time sent once your packs are done'}</small></div></li>
      <li><span class="d" aria-hidden="true">{icon("box")}</span><div><b>Load your car or van</b><small>All your parcels are for one area</small></div></li>
      <li><span class="d" aria-hidden="true">{icon("route")}</span><div><b>Deliver your {n} route</b><small>{t['road']}</small></div></li>
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="area-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">Around {n}</span><h2 id="area-h">{t['area_h']}</h2></div>
    <ul class="areas" aria-label="Places in the {t['pc']} postcode area">{"".join(f"<li>{a}</li>" for a in t["areas"])}</ul>
    <p class="small-print">Your route is one small part of this area, not all of it.</p>
    <ul class="ticks area-tips">
      {"".join(tick(*x) for x in t["tips"])}
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="job-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">The job</span><h2 id="job-h">Self-employed courier. Multi-drop driver. Same job.</h2></div>
    <div class="job-grid">
      <div><h3>Self-employed courier in {n}</h3><p>You work for yourself. We pay you {r} for each parcel, every week. You sort your own vehicle, fuel, insurance and tax.</p></div>
      <div><h3>Multi-drop driver in {n}</h3><p>Lots of drops close together, not long drives. You get a permanent route, so you learn the streets.</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="apply-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">How to apply</span><h2 id="apply-h">Car or SWB van + hire &amp; reward insurance.</h2><p>You also need a full UK licence with no more than 6 points, and the right to work in the UK.</p></div>
    <ol class="track">
      <li class="go"><span class="d" aria-hidden="true">1</span><div><b>Get hire &amp; reward insurance</b><small><a href="../#get-cover">No cover yet? Where to get it</a></small></div></li>
      <li><span class="d" aria-hidden="true">2</span><div><b>WhatsApp us</b></div></li>
      <li><span class="d" aria-hidden="true">3</span><div><b>Fill in packs</b></div></li>
      <li><span class="d" aria-hidden="true">4</span><div><b>Collect your route</b></div></li>
    </ol>
  </div>
</section>

<section class="section" id="faq" aria-labelledby="faq-h">
  <div class="wrap faq-in">
    <div class="sec-head"><span class="label">FAQ</span><h2 id="faq-h">{n} driver questions.</h2></div>
    <div class="faq">{faq_html}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="other-h">
  <div class="wrap">
    <div class="sec-head"><span class="label">Other routes</span><h2 id="other-h">Not {n}? We have 6 more.</h2></div>
    <ul class="town-links">{others}</ul>
  </div>
</section>
</main>
''' + footer("../", TOWNS, wa_msg, f"WhatsApp about {n}")

for t in TOWNS:
    for k, v in FACT_DEFAULTS.items(): t.setdefault(k, v)

noindex = NOINDEX_TAG if HIDE_FROM_GOOGLE else ""
for t in TOWNS:
    d = Path(t["slug"]); d.mkdir(exist_ok=True)
    (d / "index.html").write_text(page(t))

# Apply the same switch to the home page
home = Path("index.html").read_text()
home = home.replace(NOINDEX_TAG, "")
if HIDE_FROM_GOOGLE:
    home = home.replace('<meta name="theme-color"', NOINDEX_TAG + '<meta name="theme-color"', 1)
Path("index.html").write_text(home)

urls = [(SITE, TOWNS_UPDATED)] + [(f"{SITE}{t['slug']}/", TOWNS_UPDATED) for t in TOWNS] + make_blog.build(TOWNS, noindex)
Path("sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!-- SITE URL: built by tools/make_town_pages.py. If you move to your own domain, change SITE in tools/shared.py and re-run. -->\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n' for u, d in urls) + '</urlset>\n')
print("built", len(TOWNS), "town pages and", len(urls) - len(TOWNS) - 2, "blog posts")
