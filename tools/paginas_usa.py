#!/usr/bin/env python3
"""USA version (English): builds the kit pages, FAQ pages and sitemap in public-usa/.

Usage:  python3 tools/paginas_usa.py      (writes to public-usa/)

This is the English, USA-only copy of tools/paginas.py. Kit data is below
(KITS). If a price or a component changes, update public-usa/index.html too
(KITS array) and run this script again.
"""
import html, json, os, urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public-usa")
SITE = "https://www.bbkenergy.com"
WA = "12396104193"

def e(s): return html.escape(s, quote=True)
def usd(n): return "USD " + f"{n:,}"
def wa(t): return f"https://wa.me/{WA}?text=" + urllib.parse.quote(t)

KITS = [
    dict(n=1, price=2200, inv="3.6 kW", vdc=24, vac="120 V", bat="1 LiFePO4 24 V 100 Ah battery", kwh="2.4", pv=2,
         video=None,
         fit="Lights, refrigerator, fans, TV and phone charging during the outage.",
         desc="Keeps the essentials running when the power goes out. The refrigerator stays on, you have light throughout the house at night, fans to sleep and phones charged. When the sun is out, the panels power the house and recharge the battery for the night.",
         eq=["6 LED lights", "1 fan", "1 TV", "1 refrigerator", "Phone charging"]),
    dict(n=2, price=2800, inv="4 kW", vdc=24, vac="120 V", bat="1 LiFePO4 24 V 100 Ah battery", kwh="2.4", pv=4,
         video=None,
         fit="Twice the panels: more daytime power to cook with a rice cooker, multi-cooker or microwave.",
         desc="With four panels it produces twice as much during the day. You can cook with the rice cooker, multi-cooker or microwave at midday without touching the battery, and reach the night with it full.",
         eq=["6 LED lights", "1 fan", "1 TV", "1 refrigerator", "Multi-cooker during the day"]),
    dict(n=3, price=3300, inv="4 kW", vdc=24, vac="120 V", bat="2 LiFePO4 24 V 100 Ah batteries", kwh="4.8", pv=4,
         video=None,
         fit="Double battery to get through the night with fans, refrigerator, freezer and TV.",
         desc="Two batteries (4.8 kWh) so the night is no longer a problem. Refrigerator and freezer on, fans until dawn and the TV, even when the grid is down for many hours.",
         eq=["10 LED lights", "2 fans", "1 TV", "1 refrigerator", "1 freezer", "Rice cooker", "Microwave"]),
    dict(n=4, price=4300, inv="4 kW", vdc=24, vac="120 V", bat="3 LiFePO4 24 V 100 Ah batteries", kwh="7.2", pv=5,
         video=None,
         fit="Three batteries and five panels: electric stove during the day and fans all night.",
         desc="Three batteries and five panels: the house runs almost as if nothing happened. Electric stove at midday, refrigerator and freezer always on, and fans and TV all night.",
         eq=["More than 10 LED lights", "3 fans", "2 TVs", "1 refrigerator", "1 freezer", "Rice cooker and microwave", "Induction cooktop"]),
    dict(n=5, price=8140, inv="5 kW", vdc=48, vac="110/220 V", bat="1 LiFePO4 51.2 V 314 Ah battery", kwh="16", pv=6, ac=True,
         video=None,
         fit="48 V system with 110/220 V output: the whole house, air conditioning included.",
         desc="The step up to the whole house. 48 V system, 110/220 V output and 16 kWh of battery. Runs air conditioning, an electric stove and all your everyday appliances.",
         eq=["1 air conditioner, 12,000 BTU (8 h)", "More than 10 LED lights", "2 fans", "2 TVs", "1 refrigerator and 1 freezer", "Rice cooker and microwave", "Induction cooktop"]),
    dict(n=6, price=12430, inv="12 kW", vdc=48, vac="110/220 V", bat="2 LiFePO4 51.2 V 314 Ah batteries", kwh="32", pv=8, ac=True,
         video=None,
         extra="Intruder alarm with motion detector",
         fit="12 kW and 32 kWh: several A/C units and a water heater in a large home.",
         desc="For large homes. 12 kW inverter, 32 kWh of battery and eight panels: several air conditioners, a water heater and an electric stove at the same time.",
         eq=["2 air conditioners, 12,000 BTU (6 h)", "Electric water heater", "More than 10 LED lights", "2 fans", "2 TVs", "1 refrigerator", "Rice cooker and microwave"]),
]
for k in KITS:
    k["pvw"] = f"{k['pv'] * 550:,}"
    k["slug"] = f"kit-{k['n']}"

# The Facebook reels are in Spanish, so video=None for now. Put the reel URL back here
# (and in public-usa/index.html, KITS[].video) once there are English videos.

# FAQ by topic. Each topic is its own page.
FAQ = [
    dict(slug="solar-air-conditioning",
         title="Which solar kit do I need for an air conditioner?",
         lead="To run an air conditioner you need a 48 V system with 110/220 V output and a large battery: our Kits 5 and 6.",
         qa=[
            ("Which kits can run air conditioning?",
             "Only Kits 5 and 6. They have a 48 V inverter with 110/220 V output and 16 kWh (Kit 5) or 32 kWh (Kit 6) of battery. Kits 1 to 4 are 24 V and designed for lights, refrigeration, fans, TV and cooking, not for A/C."),
            ("How much power does a 12,000 BTU air conditioner use?",
             "A 12,000 BTU (1-ton) inverter A/C uses about 1,000 to 1,200 W while cooling. Over 4 hours that's about 4 to 5 kWh, and over 8 hours about 8 to 9 kWh. A 2-ton (24,000 BTU) unit uses around 2,100 W and needs 220 V."),
            ("Is Kit 5 enough for an A/C, a refrigerator and a freezer?",
             "Yes. With a 12,000 BTU A/C a few hours a day, a refrigerator, a freezer, fans, lights and TV, daily usage is about 9 to 12 kWh. Kit 5 has 16 kWh of battery and six 550 W panels, and you can add more panels. An advisor confirms the numbers with your actual appliances."),
            ("What if I want two A/C units or a water heater?",
             "For two A/C units at once, an electric water heater or a large home, the right choice is Kit 6: 12 kW inverter, 32 kWh of battery and 8 panels."),
         ]),
    dict(slug="charging-batteries-from-the-grid",
         title="Can I charge the batteries from the power grid?",
         lead="Yes. The hybrid inverter charges the batteries from the panels and also from the grid when power is available. When a hurricane or tornado knocks out the grid, the kit keeps running on sunlight alone.",
         qa=[
            ("Can the inverter charge the battery from utility power?",
             "Yes. Hybrid inverters charge from the panels and from the grid, with solar priority and adjustable charging current."),
            ("What happens if a hurricane or tornado takes down the grid?",
             "The inverter switches to the batteries in milliseconds and the house keeps running. During the day, the panels power the house and recharge the batteries for the night, even if the grid takes days to come back."),
            ("So do I need the grid to charge the batteries?",
             "No. Every kit is sized to run on panels and batteries alone, without counting on the grid. If there's power, great, but you don't need it."),
            ("How does the warranty work?",
             "The warranty is included with the service. Your advisor explains the exact terms when you sign the warranty certificate."),
         ]),
    dict(slug="pay-after-installation",
         title="When do I pay for the solar kit? You pay after installation",
         lead="You pay nothing until your kit is installed, tested and working: no reservation fee and no deposit.",
         qa=[
            ("Do I have to pay a deposit or a reservation fee?",
             "No. BBK Energy doesn't charge anything until the system is installed and working in your home."),
            ("How can I pay?",
             "In a single payment when the installation is finished. We accept credit cards and other methods you agree on with your advisor. We don't sell on installments."),
            ("Is financing available?",
             "Only for people who live and work in the United States, subject to approval by the lender. Message us on WhatsApp and an advisor will explain the requirements."),
            ("Who issues the invoice?",
             "BBK Energy Solutions LLC, a company incorporated in Florida, United States."),
         ]),
    dict(slug="installation-and-warranty",
         title="Installation, timelines, brands and warranty for our solar kits",
         lead="We always sell the kit installed. Delivery and installation usually take 7 to 10 days from when you confirm.",
         qa=[
            ("Do you sell the kit without installation?",
             "No. All kits are sold installed, with mounting structure, wiring, protection devices, grounding and accessories included in the price."),
            ("How long does installation take?",
             "Delivery and installation usually take 7 to 10 days from when you confirm. Delivery is quoted separately based on your address."),
            ("Where do you install and how much is delivery?",
             "We install in homes in the United States. Delivery requires a quote based on your address: message us on WhatsApp and an advisor will confirm the amount before closing the price."),
            ("Which brands do you use?",
             "Our inventory turns over quickly, so we don't guarantee a specific brand in the quote. We usually work with Anenji inverters, TB Solano batteries and Longi panels. When we confirm your installation appointment, we tell you the exact models and send you the spec sheet."),
            ("What does the warranty cover?",
             "The warranty is included with the service. If a unit fails, such as the inverter, it is replaced in full; if it's something minor, it is repaired at your home. Labor is included. When you sign the warranty certificate, we give you the contact details of our Support and Warranty team."),
         ]),
    dict(slug="which-solar-kit-do-i-need",
         title="Which solar kit do I need for my home?",
         lead="It depends on what you want to keep running when the power goes out. This guide points you in the right direction in a minute; an advisor confirms the final numbers.",
         qa=[
            ("Just the essentials: lights, refrigerator, fan and TV",
             "Kit 1 (USD 2,200): 2 panels and 2.4 kWh of battery. If you also want to cook during the day with a rice cooker or microwave, Kit 2 (USD 2,800) doubles the panels."),
            ("Get through the night with refrigerator, freezer and fans",
             "Kit 3 (USD 3,300): 2 batteries (4.8 kWh) and 4 panels. With an induction cooktop and more fans, Kit 4 (USD 4,300): 3 batteries (7.2 kWh) and 5 panels."),
            ("Whole house with air conditioning",
             "Kit 5 (USD 8,140): 48 V, 110/220 V output, 16 kWh and 6 panels. For several A/C units or a water heater, Kit 6 (USD 12,430): 12 kW, 32 kWh and 8 panels."),
            ("How long does the battery last in an outage?",
             "It depends on what you have running. Even if the grid stays down for days, the kits are sized so the panels charge the battery during the day and the battery covers you at night. Try the \"Find your kit\" tool on the home page."),
         ]),
    dict(slug="hurricane-and-tornado-power-outages",
         title="Hurricane and tornado power outages: how a solar kit keeps your lights on",
         lead="When a hurricane or tornado leaves your home without power for days, a kit with a hybrid inverter, LiFePO4 batteries and solar panels keeps your home running.",
         qa=[
            ("What happens when the power goes out?",
             "The hybrid inverter switches to the batteries in milliseconds, without your appliances shutting off. During the day, the panels power the house and recharge the batteries for the night."),
            ("Does it work even if the grid takes days to come back?",
             "Yes. We size every kit without counting on the grid, which can take days to be restored after a hurricane or tornado. If power comes back, great, but you don't need it."),
            ("Who are the kits for?",
             "For homes in the United States. We don't install in businesses, boats or vehicles. You pay once the kit is installed and working."),
            ("How do I get a quote?",
             "Message us on WhatsApp at +1 (239) 610-4193 with the appliances you want to power and your home address. An advisor confirms the kit and the delivery cost."),
         ]),
]

# ---------------------------------------------------------------- template
CSS = """
:root{--night:#070B10;--deck:#0D141C;--deck2:#121C27;--line:rgba(150,185,215,.16);--text:#EEF3F8;--muted:#9FB0C2;--sun:#FFB547;--ember:#FF7A3D;--ok:#5BE3A3;--wa:#25D366;--f-display:"Unbounded",system-ui,sans-serif;--f-body:"Instrument Sans",system-ui,sans-serif;--f-data:"JetBrains Mono",ui-monospace,monospace}
*{box-sizing:border-box}html{color-scheme:dark}
body{margin:0;background:var(--night);color:var(--text);font:16px/1.65 var(--f-body)}
a{color:var(--sun)}:focus-visible{outline:2px solid #7FE3FF;outline-offset:3px;border-radius:6px}
header{position:sticky;top:0;z-index:5;background:rgba(7,11,16,.85);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
.bar{max-width:960px;margin:0 auto;padding:12px 16px;display:flex;align-items:center;gap:14px}
.bar img{height:34px;width:auto;display:block}
.back{margin-left:auto;display:inline-flex;align-items:center;gap:8px;font:600 14px/1 var(--f-body);color:#1A0F02;background:var(--sun);border-radius:999px;padding:12px 16px;text-decoration:none;white-space:nowrap}
main{max-width:960px;margin:0 auto;padding:28px 16px 64px}
.crumbs{font:400 12.5px var(--f-data);color:var(--muted);margin:0 0 18px}.crumbs a{color:var(--muted)}
.eyebrow{font:500 12px var(--f-data);letter-spacing:.14em;text-transform:uppercase;color:var(--sun)}
h1{font:500 clamp(28px,5vw,44px)/1.1 var(--f-display);letter-spacing:-.02em;margin:10px 0 12px;text-wrap:balance}
h2{font:500 clamp(19px,2.6vw,23px)/1.25 var(--f-display);margin:36px 0 12px;letter-spacing:-.01em;text-wrap:balance}
h3{font:600 17px/1.35 var(--f-body);margin:22px 0 6px}
p,li{color:#D3DCE5}ul{padding-left:20px}li{margin:4px 0}
.lead{font-size:18px;color:var(--text);max-width:62ch}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:28px;align-items:center}
.hero img{width:100%;height:auto;max-height:260px;object-fit:contain}
.price{font:500 30px var(--f-data);margin:6px 0 2px}.price small{display:block;font:400 13px var(--f-body);color:var(--muted)}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin:18px 0 4px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;font:600 15px/1 var(--f-body);text-decoration:none;border-radius:999px;padding:13px 20px;border:1px solid transparent}
.btn-wa{background:var(--wa);color:#04210F}.btn-sun{background:linear-gradient(135deg,var(--sun),var(--ember));color:#1A0F02}.btn-ghost{border-color:var(--line);color:var(--text)}
.specs{width:100%;border-collapse:collapse;margin:8px 0;font-size:15px}
.specs th,.specs td{text-align:left;padding:11px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.specs th{font:500 13px var(--f-data);color:var(--muted);width:38%}
.box{border:1px solid var(--line);background:var(--deck);border-radius:18px;padding:16px 20px;margin:16px 0}
.box.ok{border-color:rgba(91,227,163,.45)}.box.warn{border-color:rgba(255,181,71,.45)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:12px 0}
.card{display:block;border:1px solid var(--line);background:var(--deck);border-radius:16px;padding:14px 16px;text-decoration:none;color:var(--text)}
.card:hover{border-color:var(--sun)}.card b{display:block;font:500 16px var(--f-display)}.card span{font-size:13.5px;color:var(--muted)}
.card[aria-current]{border-color:var(--sun)}
.qa{border-top:1px solid var(--line);padding:4px 0 6px}.qa:last-of-type{border-bottom:1px solid var(--line)}
.video{display:flex;align-items:center;gap:12px;border:1px solid rgba(24,119,242,.55);background:rgba(24,119,242,.10);border-radius:16px;padding:12px 16px;text-decoration:none;color:var(--text);margin:14px 0}
.video i{flex:none;width:40px;height:40px;border-radius:50%;background:#1877F2;color:#fff;display:grid;place-items:center;font-style:normal}
.others{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.others a{color:var(--text);border:1px solid var(--line);border-radius:999px;padding:8px 14px;text-decoration:none;font-size:14px}.others a:hover{border-color:var(--sun)}
footer{max-width:960px;margin:0 auto;padding:24px 16px 40px;font-size:13.5px;color:var(--muted);border-top:1px solid var(--line)}
footer .cols{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}footer h4{font:500 12px var(--f-data);letter-spacing:.12em;text-transform:uppercase;color:var(--sun);margin:0 0 8px}
footer ul{list-style:none;padding:0;margin:0}footer li{margin:5px 0;color:var(--muted)}footer a{color:var(--text);text-decoration:none}footer a:hover{color:var(--sun)}
@media (max-width:760px){.hero{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}footer .cols{grid-template-columns:1fr}}
@media (max-width:460px){.grid{grid-template-columns:1fr}.back .long{display:none}}
"""

GTAG = """<script async src="https://www.googletagmanager.com/gtag/js?id=G-0ZETBXLRR2"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  var bbkC = null; try { bbkC = localStorage.getItem("bbk-cookies"); } catch (e) {}
  gtag("consent", "default", {analytics_storage: bbkC === "granted" ? "granted" : "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", wait_for_update: 500});
  gtag("js", new Date());

  gtag("config", "G-0ZETBXLRR2");
</script>
<script src="analytics.js" defer></script>"""


def kit_links(cur=None):
    return '<div class="grid">' + "".join(
        f'<a class="card" href="{k["slug"]}"{" aria-current=\"page\"" if k["n"] == cur else ""}><b>Kit {k["n"]}</b><span>{usd(k["price"])} · {k["kwh"]} kWh · {k["pv"]} panels</span></a>'
        for k in KITS) + "</div>"

def faq_links(cur=None):
    return '<div class="others">' + "".join(
        f'<a href="{f["slug"]}"{" aria-current=\"page\"" if f["slug"] == cur else ""}>{e(f["title"])}</a>'
        for f in FAQ if f["slug"] != cur) + "</div>"

FOOT = """<footer><div class="cols">
<div><h4>Kits</h4><ul>{kits}</ul></div>
<div><h4>FAQ</h4><ul><li><a href="faq">All questions</a></li>{faqs}</ul></div>
<div><h4>Contact</h4><ul><li><a href="https://wa.me/12396104193" target="_blank" rel="noopener">WhatsApp +1 (239) 610-4193</a></li><li><a href="mailto:info@bbkenergy.com">info@bbkenergy.com</a></li><li>9990 Coconut Road, Unit 3502, Estero, FL 34135</li><li><a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a></li></ul></div>
</div><p>© 2026 BBK Energy Solutions LLC · All rights reserved.</p></footer>"""

def footer():
    return FOOT.format(
        kits="".join(f'<li><a href="{k["slug"]}">Kit {k["n"]} · {usd(k["price"])}</a></li>' for k in KITS),
        faqs="".join(f'<li><a href="{f["slug"]}">{e(f["title"])}</a></li>' for f in FAQ))

def page(slug, title, desc, body, ld, eyebrow):
    url = f"{SITE}/{slug}"
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#070B10">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="BBK Energy Solutions"><meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://www.bbkenergy.com/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Unbounded:wght@500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
{lds}
{GTAG}
<script src="navidad.js" defer></script>
</head>
<body>
<header><div class="bar"><a class="logo" href="./" aria-label="BBK Energy, home"><img class="logo-img" src="logo.webp" width="219" height="96" alt="BBK Energy Solutions"></a><a class="back" href="./#kits"><span aria-hidden="true">←</span><span>See<span class="long"> all</span> kits</span></a></div></header>
<main>
<span class="eyebrow">{e(eyebrow)}</span>
{body}
</main>
{footer()}
</body></html>
"""

ORG = {"@type": "Organization", "name": "BBK Energy Solutions LLC", "url": SITE + "/",
       "telephone": "+1-239-610-4193", "email": "info@bbkenergy.com",
       "address": {"@type": "PostalAddress", "streetAddress": "9990 Coconut Road, Unit 3502", "addressLocality": "Estero", "addressRegion": "FL", "postalCode": "34135", "addressCountry": "US"}}

def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + s} for i, (n, s) in enumerate(items)]}

def build_kit(k):
    n = k["n"]
    title = f"Home Solar Kit {n} · {k['inv']}, {k['kwh']} kWh, {k['pv']} panels · {usd(k['price'])} installed | BBK Energy"
    desc = f"Kit {n}: {k['inv']} {k['vdc']} V hybrid inverter ({k['vac']}), {k['bat']} ({k['kwh']} kWh) and {k['pv']} 550 W panels. {usd(k['price'])} with installation included in the United States. Pay after installation."
    ac = ('<div class="box ok"><b>Runs air conditioning.</b> 48 V system with 110/220 V output. <a href="solar-air-conditioning">Which A/C can I connect?</a></div>'
          if k.get("ac") else
          '<div class="box warn"><b>Not designed for air conditioning.</b> For an A/C you need <a href="kit-5">Kit 5</a> or <a href="kit-6">Kit 6</a>.</div>')
    video = (f'<a class="video" href="{k["video"]}" target="_blank" rel="noopener"><i aria-hidden="true">▶</i><span><b>Watch Kit {n} in action</b><br><span style="color:var(--muted);font-size:13.5px">Video on Facebook · opens in a new tab</span></span></a>'
             if k.get("video") else "")
    rows = [("Hybrid inverter", f"{k['inv']} · {k['vdc']} V · {k['vac']} output · pure sine wave"),
            ("Batteries", f"{k['bat']} · {k['kwh']} kWh total"),
            ("Solar panels", f"{k['pv']} × 550 W panels · {k['pvw']} W total"),
            ("Included", "Installation, mounting structure, wiring, protection devices, grounding and accessories"),
            ("Delivery", "Quoted separately based on your address"),
            ("Payment", "After installation, no reservation fee or deposit · credit cards accepted"),
            ("Warranty", "Included with the service")]
    if k.get("extra"): rows.insert(3, ("Extra", k["extra"]))
    table = '<table class="specs">' + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in rows) + "</table>"
    msg = f"Hi, I saw Kit {n} ({usd(k['price'])}) on the website. Can you confirm the price with delivery to my address?"
    body = f"""<p class="crumbs"><a href="./">Home</a> › <a href="./#kits">Kits</a> › Kit {n}</p>
<div class="hero"><div>
<h1>Solar Kit {n} for your home</h1>
<p class="lead">{e(k['fit'])}</p>
<div class="price">{usd(k['price'])}<small>Installation included · + delivery · $0 until it's installed and working</small></div>
<div class="cta"><a class="btn btn-wa" href="{e(wa(msg))}" target="_blank" rel="noopener">Get a quote on WhatsApp</a><a class="btn btn-ghost" href="./#kit{n}">See how it works</a></div>
</div><img src="img/kit{n}.webp" alt="BBK Energy Kit {n}: hybrid inverter, LiFePO4 batteries and solar panels" width="640" height="360" loading="eager"></div>
{video}
<h2>What Kit {n} does in your home</h2>
<p>{e(k['desc'])}</p>
{ac}
<h2>Appliances you can power</h2>
<p>Example of a home that Kit {n} keeps running during a hurricane or tornado outage, even if the grid stays down all day:</p>
<ul>{''.join(f'<li>{e(x)}</li>' for x in k['eq'])}</ul>
<p>Every home is different: an advisor confirms the numbers with your actual appliances before closing the price.</p>
<h2>Kit {n} specifications</h2>
{table}
<p style="font-size:14px;color:var(--muted)">Brands may vary with inventory (usually Anenji inverters, TB Solano batteries and Longi panels). We confirm the exact models when we schedule the installation. <a href="installation-and-warranty">Installation, brands and warranty</a>.</p>
<h2>Compare with the other kits</h2>
{kit_links(n)}
<h2>Frequently asked questions</h2>
{faq_links()}
"""
    product = {"@context": "https://schema.org", "@type": "Product", "name": f"BBK Energy Solar Kit {n}",
               "description": desc, "image": f"{SITE}/img/kit{n}.webp", "url": f"{SITE}/{k['slug']}",
               "brand": {"@type": "Brand", "name": "BBK Energy Solutions"},
               "offers": {"@type": "Offer", "price": str(k["price"]), "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                          "url": f"{SITE}/{k['slug']}", "seller": ORG}}
    if k.get("video"):
        product["subjectOf"] = {"@type": "VideoObject", "name": f"BBK Energy Kit {n} in action", "url": k["video"]}
    return page(k["slug"], title, desc, body, [product, crumbs([("Home", ""), (f"Kit {n}", k["slug"])])], "Solar kits")

def faq_ld(qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}

def build_faq(f):
    body = f"""<p class="crumbs"><a href="./">Home</a> › <a href="faq">FAQ</a></p>
<h1>{e(f['title'])}</h1>
<p class="lead">{e(f['lead'])}</p>
{''.join(f'<div class="qa"><h2>{e(q)}</h2><p>{e(a)}</p></div>' for q, a in f['qa'])}
<div class="cta"><a class="btn btn-wa" href="{e(wa('Hi, I have a question about the solar kits.'))}" target="_blank" rel="noopener">Ask on WhatsApp</a><a class="btn btn-ghost" href="./#finder">Find your kit in 60 s</a></div>
<h2>Our kits</h2>
{kit_links()}
<h2>More questions</h2>
{faq_links(f['slug'])}
"""
    return page(f["slug"], f"{f['title']} | BBK Energy", f["lead"], body,
                [faq_ld(f["qa"]), crumbs([("Home", ""), ("FAQ", "faq"), (f["title"], f["slug"])])],
                "FAQ")

def build_hub():
    allqa = [qa for f in FAQ for qa in f["qa"]]
    body = """<p class="crumbs"><a href="./">Home</a> › FAQ</p>
<h1>Frequently asked questions about our solar kits</h1>
<p class="lead">Everything people ask us before installing a home solar kit: which kit to choose, air conditioning, outages, payment, installation and warranty.</p>
""" + "".join(f'<h2><a href="{f["slug"]}" style="color:var(--text);text-decoration:none">{e(f["title"])}</a></h2><p>{e(f["lead"])} <a href="{f["slug"]}">Read more</a></p>' for f in FAQ) + f"""
<h2>Our kits</h2>
{kit_links()}
"""
    return page("faq", "Frequently asked questions about home solar kits | BBK Energy",
                "Answers about home solar kits: which kit I need, air conditioning, hurricane and tornado outages, paying after installation, installation and warranty.",
                body, [faq_ld(allqa), crumbs([("Home", ""), ("FAQ", "faq")])], "Help")

def main():
    out = {}
    for k in KITS: out[k["slug"] + ".html"] = build_kit(k)
    for f in FAQ: out[f["slug"] + ".html"] = build_faq(f)
    out["faq.html"] = build_hub()
    for name, s in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as fh: fh.write(s)
    # sitemap
    urls = ["", "terms.html", "privacy.html", "data-use.html", "faq"] + [k["slug"] for k in KITS] + [f["slug"] for f in FAQ]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh: fh.write(sm)
    print("\n".join(sorted(out)))

if __name__ == "__main__":
    main()
