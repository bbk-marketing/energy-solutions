#!/usr/bin/env python3
"""Genera las páginas estáticas de cada kit y de preguntas frecuentes de bbkenergy.com.

Uso:  python3 tools/paginas.py      (escribe en public/)

Los datos de los kits están aquí abajo (KITS). Si cambia un precio o un
componente, cámbialo también en public/index.html (array KITS) y vuelve a
ejecutar este script.
"""
import html, json, os, urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SITE = "https://www.bbkenergy.com"
WA = "12396104193"

def e(s): return html.escape(s, quote=True)
def usd(n): return "USD " + f"{n:,}"
def wa(t): return f"https://wa.me/{WA}?text=" + urllib.parse.quote(t)

KITS = [
    dict(n=1, price=2200, inv="3,6 kW", vdc=24, vac="120 V", bat="1 batería LiFePO4 de 24 V y 100 Ah", kwh="2,4", pv=2,
         video="https://www.facebook.com/reel/2122647185058871",
         fit="Luces, refrigerador, ventiladores, TV y carga de móviles durante el apagón.",
         desc="Mantiene lo imprescindible cuando se va la luz. El refrigerador no se apaga, tienes luz en toda la casa por la noche, ventiladores para dormir y los móviles cargados. Con sol, los paneles mueven la casa y recargan la batería para la noche.",
         eq=["6 luces LED", "1 ventilador", "1 TV", "1 refrigerador", "Carga de móviles"]),
    dict(n=2, price=2800, inv="4 kW", vdc=24, vac="120 V", bat="1 batería LiFePO4 de 24 V y 100 Ah", kwh="2,4", pv=4,
         video="https://www.facebook.com/reel/1596606579178628",
         fit="El doble de paneles: más energía de día para cocinar con olla arrocera, multipropósito o microondas.",
         desc="Con cuatro paneles produce el doble durante el día. Puedes cocinar con la olla arrocera, la multipropósito o el microondas a mediodía sin tocar la batería, y llegar a la noche con ella llena.",
         eq=["6 luces LED", "1 ventilador", "1 TV", "1 refrigerador", "Olla multipropósito de día"]),
    dict(n=3, price=3300, inv="4 kW", vdc=24, vac="120 V", bat="2 baterías LiFePO4 de 24 V y 100 Ah", kwh="4,8", pv=4,
         video="https://www.facebook.com/reel/3434257776771963",
         fit="Doble batería para pasar la noche con ventiladores, refrigerador, nevera y TV.",
         desc="Dos baterías (4,8 kWh) para que la noche deje de ser un problema. Refrigerador y nevera encendidos, ventiladores hasta el amanecer y la TV, aunque la red esté caída muchas horas.",
         eq=["10 luces LED", "2 ventiladores", "1 TV", "1 refrigerador", "1 nevera (congelador)", "Olla arrocera", "Microondas"]),
    dict(n=4, price=4300, inv="4 kW", vdc=24, vac="120 V", bat="3 baterías LiFePO4 de 24 V y 100 Ah", kwh="7,2", pv=5,
         video="https://www.facebook.com/reel/1490193873037428",
         fit="Tres baterías y cinco paneles: cocina eléctrica de día y ventiladores toda la noche.",
         desc="Tres baterías y cinco paneles: la casa funciona casi como si nada pasara. Cocina eléctrica a mediodía, refrigerador y nevera siempre encendidos, y ventiladores y TV toda la noche.",
         eq=["Más de 10 luces LED", "3 ventiladores", "2 TV", "1 refrigerador", "1 nevera (congelador)", "Olla arrocera y microondas", "Cocina de inducción"]),
    dict(n=5, price=8140, inv="5 kW", vdc=48, vac="110/220 V", bat="1 batería LiFePO4 de 51,2 V y 314 Ah", kwh="16", pv=6, ac=True,
         video="https://www.facebook.com/share/r/1EQkzaVRwn/",
         fit="Sistema de 48 V con salida 110/220 V: casa completa con aire acondicionado.",
         desc="El salto a casa completa. Sistema de 48 V, salida 110/220 V y 16 kWh de batería. Admite aire acondicionado, cocina eléctrica y todos los equipos del día a día.",
         eq=["1 aire acondicionado de 12 000 BTU (8 h)", "Más de 10 luces LED", "2 ventiladores", "2 TV", "1 refrigerador y 1 nevera", "Olla arrocera y microondas", "Cocina de inducción"]),
    dict(n=6, price=12430, inv="12 kW", vdc=48, vac="110/220 V", bat="2 baterías LiFePO4 de 51,2 V y 314 Ah", kwh="32", pv=8, ac=True,
         video="https://www.facebook.com/share/r/1JimaC1vqc/",
         extra="Alarma contra intrusos con detector de movimiento",
         fit="12 kW y 32 kWh: varios aires y calentador de agua en una casa grande.",
         desc="Para casas grandes. Inversor de 12 kW, 32 kWh de batería y ocho paneles: varios aires acondicionados, calentador de agua y cocina eléctrica a la vez.",
         eq=["2 aires acondicionados de 12 000 BTU (6 h)", "Calentador de agua eléctrico", "Más de 10 luces LED", "2 ventiladores", "2 TV", "1 refrigerador", "Olla arrocera y microondas"]),
]
for k in KITS:
    k["pvw"] = f"{k['pv'] * 550:,}".replace(",", ".")
    k["slug"] = f"kit-{k['n']}"

# Preguntas frecuentes por tema. Cada tema es una página propia.
FAQ = [
    dict(slug="aire-acondicionado-con-energia-solar",
         title="¿Qué kit solar necesito para un aire acondicionado?",
         lead="Para un aire acondicionado necesitas un sistema de 48 V con salida 110/220 V y batería grande: nuestros kits 5 y 6.",
         qa=[
            ("¿Qué kits admiten aire acondicionado?",
             "Solo los kits 5 y 6. Tienen inversor de 48 V con salida 110/220 V y baterías de 16 kWh (Kit 5) o 32 kWh (Kit 6). Los kits 1 a 4 son de 24 V y están pensados para luces, refrigeración, ventiladores, TV y cocina, no para aires."),
            ("¿Cuánto consume un aire de 12 000 BTU?",
             "Un aire inverter de 12 000 BTU (1 tonelada) consume alrededor de 1 000 a 1 200 W mientras enfría. En 4 horas son unos 4 a 5 kWh, y en 8 horas unos 8 a 9 kWh. Un aire de 2 toneladas (24 000 BTU) ronda los 2 100 W y necesita 220 V."),
            ("¿Me alcanza el Kit 5 para un aire, refrigerador y congelador?",
             "Sí. Con un aire de 12 000 BTU unas horas al día, refrigerador, congelador, ventiladores, luces y TV, el consumo diario ronda los 9 a 12 kWh. El Kit 5 tiene 16 kWh de batería y 6 paneles de 550 W, y se puede ampliar con más paneles. Un asesor confirma el cálculo con tus equipos reales."),
            ("¿Y si quiero dos aires o calentador de agua?",
             "Para dos aires a la vez, calentador de agua eléctrico o una casa grande, el adecuado es el Kit 6: 12 kW de inversor, 32 kWh de batería y 8 paneles."),
         ]),
    dict(slug="cargar-baterias-desde-la-red-electrica",
         title="¿Conviene cargar las baterías desde la red eléctrica en Cuba?",
         lead="Los inversores pueden cargar desde la red, pero en Cuba no lo recomendamos: la corriente llega con tensión y frecuencia muy por debajo de lo normal y daña los equipos.",
         qa=[
            ("¿El inversor puede cargar la batería con la corriente de la calle?",
             "Sí, los inversores híbridos cargan desde los paneles y desde la red, con prioridad solar y corriente de carga ajustable."),
            ("¿Por qué no lo recomiendan?",
             "Porque la red eléctrica (Antonio Guiteras, Felton y Renté) suele llegar con menos de 100 V por línea y con frecuencias por debajo de 48 Hz, cuando los equipos esperan 110/120 V y 60 Hz. Esa corriente de mala calidad acorta la vida del inversor y de las baterías."),
            ("Entonces, ¿cómo se cargan las baterías?",
             "Con los paneles. Cada kit está calculado para funcionar solo con paneles y batería, sin contar con las pocas horas de corriente de la calle. Si llega la corriente, no la necesitas."),
            ("¿Afecta a la garantía?",
             "Sí. La garantía está pensada para el kit trabajando desconectado de la red eléctrica. Tu asesor te explica las condiciones exactas al firmar el certificado de garantía."),
         ]),
    dict(slug="pagar-despues-de-instalar",
         title="¿Cuándo se paga el kit solar? Pagas después de instalar",
         lead="No pagas nada hasta que tu kit está instalado, probado y funcionando: ni reserva ni anticipo.",
         qa=[
            ("¿Tengo que dar un anticipo o una reserva?",
             "No. BBK Energy no cobra nada antes de que el sistema quede instalado y funcionando en tu casa."),
            ("¿Cómo puedo pagar?",
             "En un solo pago al terminar la instalación. Aceptamos tarjeta de crédito y otras formas que acuerdes con tu asesor. No vendemos a plazos."),
            ("¿Hay financiamiento?",
             "Solo para personas que viven y trabajan en Estados Unidos, sujeto a la aprobación de la entidad financiera. Escríbenos por WhatsApp y un asesor te explica los requisitos."),
            ("¿Quién emite la factura?",
             "BBK Energy Solutions LLC, empresa constituida en Florida, Estados Unidos."),
         ]),
    dict(slug="instalacion-y-garantia",
         title="Instalación, plazos, marcas y garantía de los kits solares",
         lead="Vendemos siempre el kit instalado. Por lo general, el traslado y la instalación se hacen en 7 a 10 días desde que confirmas.",
         qa=[
            ("¿Venden el kit sin instalación?",
             "No. Todos los kits se venden instalados, con estructura, cables, protecciones, puesta a tierra y accesorios incluidos en el precio."),
            ("¿Cuánto tarda la instalación?",
             "Por lo general, el traslado y la instalación se hacen en 7 a 10 días desde que confirmas. El traslado se cotiza aparte según tu dirección."),
            ("¿A qué provincias llegan y cuánto cuesta el traslado?",
             "Instalamos desde Pinar del Río hasta Granma, con sucursales en Cabaiguán (la principal), Jagüey Grande y Pinar del Río. Por ahora no llegamos a Holguín, Santiago de Cuba, Guantánamo ni la Isla de la Juventud. El traslado requiere cotización según tu dirección; en la página de zonas de servicio tienes un estimado aproximado para cada provincia (por ejemplo, unos 240 USD a La Habana)."),
            ("¿Qué marcas usan?",
             "El inventario rota rápido, así que no garantizamos una marca concreta en la cotización. Normalmente trabajamos con inversores Anenji, baterías TB Solano y paneles Longi. Al confirmar la cita de instalación te decimos los modelos exactos y te enviamos la ficha técnica."),
            ("¿Qué cubre la garantía?",
             "La garantía está incluida en el servicio. Si se daña un equipo, como el inversor, se sustituye completo; si es algo menor, se repara en tu casa. La mano de obra está incluida. Al firmar el certificado de garantía te dejamos los datos del equipo de Soporte y Garantía."),
         ]),
    dict(slug="que-kit-solar-necesito",
         title="¿Qué kit solar necesito para mi casa?",
         lead="Depende de qué quieras mantener encendido cuando se va la luz. Esta guía te orienta en un minuto; el cálculo final lo confirma un asesor.",
         qa=[
            ("Solo lo imprescindible: luces, refrigerador, ventilador y TV",
             "Kit 1 (USD 2,200): 2 paneles y 2,4 kWh de batería. Si además quieres cocinar de día con olla arrocera o microondas, el Kit 2 (USD 2,800) duplica los paneles."),
            ("Pasar la noche con refrigerador, congelador y ventiladores",
             "Kit 3 (USD 3,300): 2 baterías (4,8 kWh) y 4 paneles. Con cocina de inducción y más ventiladores, el Kit 4 (USD 4,300): 3 baterías (7,2 kWh) y 5 paneles."),
            ("Casa completa con aire acondicionado",
             "Kit 5 (USD 8,140): 48 V, salida 110/220 V, 16 kWh y 6 paneles. Para varios aires o calentador de agua, Kit 6 (USD 12,430): 12 kW, 32 kWh y 8 paneles."),
            ("¿Cuánto dura la batería en un apagón?",
             "Depende de lo que tengas encendido. Con la red dando unas 4 horas de corriente al día, los kits están calculados para que los paneles carguen la batería de día y la batería te cubra la noche. Prueba el simulador «Encuentra tu kit» en la página de inicio."),
         ]),
    dict(slug="apagones-en-cuba-energia-solar",
         title="Apagones en Cuba: cómo un kit solar mantiene tu casa con luz",
         lead="Con 20 horas de apagón al día, un kit con inversor híbrido, baterías LiFePO4 y paneles solares hace que tu casa siga funcionando.",
         qa=[
            ("¿Qué pasa cuando se va la luz?",
             "El inversor híbrido pasa a las baterías en milisegundos, sin que se apaguen los equipos. De día, los paneles mueven la casa y recargan las baterías para la noche."),
            ("¿Funciona aunque la red eléctrica esté rota casi todo el día?",
             "Sí. Calculamos cada kit sin contar con la red eléctrica (Antonio Guiteras, Felton y Renté), que en muchas zonas solo da unas 4 horas de corriente al día. Si llega la corriente, mejor, pero no la necesitas."),
            ("¿Para quién son los kits?",
             "Para viviendas en Cuba. No hacemos instalaciones en negocios, botes ni vehículos. Muchos clientes los compran desde Estados Unidos para su familia en Cuba y pagan cuando el kit ya está instalado."),
            ("¿Cómo pido una cotización?",
             "Escríbenos por WhatsApp al +1 (239) 610-4193 con los equipos que quieres conectar y la dirección de la casa. Un asesor te confirma el kit y el traslado."),
         ]),
]

# ---------------------------------------------------------------- plantilla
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
        f'<a class="card" href="{k["slug"]}"{" aria-current=\"page\"" if k["n"] == cur else ""}><b>Kit {k["n"]}</b><span>{usd(k["price"])} · {k["kwh"]} kWh · {k["pv"]} paneles</span></a>'
        for k in KITS) + "</div>"

def faq_links(cur=None):
    return '<div class="others">' + "".join(
        f'<a href="{f["slug"]}"{" aria-current=\"page\"" if f["slug"] == cur else ""}>{e(f["title"])}</a>'
        for f in FAQ if f["slug"] != cur) + "</div>"

FOOT = """<footer><div class="cols">
<div><h4>Kits</h4><ul>{kits}</ul></div>
<div><h4>Preguntas frecuentes</h4><ul><li><a href="preguntas-frecuentes">Todas las preguntas</a></li>{faqs}</ul></div>
<div><h4>Contacto</h4><ul><li><a href="https://wa.me/12396104193" target="_blank" rel="noopener">WhatsApp +1 (239) 610-4193</a></li><li><a href="mailto:info@bbkenergy.com">info@bbkenergy.com</a></li><li>9990 Coconut Road, Unit 3502, Estero, FL 34135</li><li><a href="zonas-de-servicio">Zonas de servicio</a></li><li><a href="terminos.html">Términos</a> · <a href="privacidad.html">Privacidad</a></li></ul></div>
</div><p>© 2026 BBK Energy Solutions LLC · Todos los derechos reservados.</p></footer>"""

def footer():
    return FOOT.format(
        kits="".join(f'<li><a href="{k["slug"]}">Kit {k["n"]} · {usd(k["price"])}</a></li>' for k in KITS),
        faqs="".join(f'<li><a href="{f["slug"]}">{e(f["title"])}</a></li>' for f in FAQ))

def page(slug, title, desc, body, ld, eyebrow):
    url = f"{SITE}/{slug}"
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#070B10">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="BBK Energy Solutions"><meta property="og:locale" content="es_LA">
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
<header><div class="bar"><a class="logo" href="./" aria-label="BBK Energy, inicio"><img class="logo-img" src="logo.webp" width="219" height="96" alt="BBK Energy Solutions"></a><a class="back" href="./#kits"><span aria-hidden="true">←</span><span>Ver<span class="long"> todos</span> los kits</span></a></div></header>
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
    title = f"Kit solar {n} para casa · {k['inv']}, {k['kwh']} kWh, {k['pv']} paneles · {usd(k['price'])} instalado | BBK Energy"
    desc = f"Kit {n}: inversor híbrido {k['inv']} {k['vdc']} V ({k['vac']}), {k['bat']} ({k['kwh']} kWh) y {k['pv']} paneles de 550 W. {usd(k['price'])} con instalación incluida en Cuba. Pagas después de instalar."
    ac = ('<div class="box ok"><b>Admite aire acondicionado.</b> Sistema de 48 V con salida 110/220 V. <a href="aire-acondicionado-con-energia-solar">¿Qué aire puedo conectar?</a></div>'
          if k.get("ac") else
          '<div class="box warn"><b>No está pensado para aire acondicionado.</b> Para un aire necesitas el <a href="kit-5">Kit 5</a> o el <a href="kit-6">Kit 6</a>.</div>')
    video = (f'<a class="video" href="{k["video"]}" target="_blank" rel="noopener"><i aria-hidden="true">▶</i><span><b>Mira el Kit {n} funcionando</b><br><span style="color:var(--muted);font-size:13.5px">Vídeo en Facebook · se abre en una pestaña nueva</span></span></a>'
             if k.get("video") else "")
    rows = [("Inversor híbrido", f"{k['inv']} · {k['vdc']} V · salida {k['vac']} · onda sinusoidal pura"),
            ("Baterías", f"{k['bat']} · {k['kwh']} kWh en total"),
            ("Paneles solares", f"{k['pv']} paneles de 550 W · {k['pvw']} W en total"),
            ("Incluye", "Instalación, estructura, cables, protecciones, puesta a tierra y accesorios"),
            ("Traslado", "Se cotiza aparte según tu dirección"),
            ("Pago", "Después de instalar, sin reserva ni anticipo · tarjeta de crédito"),
            ("Garantía", "Incluida en el servicio")]
    if k.get("extra"): rows.insert(3, ("Extra", k["extra"]))
    table = '<table class="specs">' + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in rows) + "</table>"
    msg = f"Hola, vi el Kit {n} ({usd(k['price'])}) en la web. ¿Me confirmas el precio con traslado a mi dirección?"
    body = f"""<p class="crumbs"><a href="./">Inicio</a> › <a href="./#kits">Kits</a> › Kit {n}</p>
<div class="hero"><div>
<h1>Kit solar {n} para tu casa</h1>
<p class="lead">{e(k['fit'])}</p>
<div class="price">{usd(k['price'])}<small>Instalación incluida · + traslado · $0 hasta que esté instalado y funcionando</small></div>
<div class="cta"><a class="btn btn-wa" href="{e(wa(msg))}" target="_blank" rel="noopener">Pedir cotización por WhatsApp</a><a class="btn btn-ghost" href="./#kit{n}">Ver cómo funciona</a></div>
</div><img src="img/kit{n}.webp" alt="Kit {n} de BBK Energy: inversor híbrido, baterías LiFePO4 y paneles solares" width="640" height="360" loading="eager"></div>
{video}
<h2>Qué hace el Kit {n} en tu casa</h2>
<p>{e(k['desc'])}</p>
{ac}
<h2>Equipos que puedes conectar</h2>
<p>Ejemplo de casa que el Kit {n} mantiene funcionando durante el apagón, con la red dando solo unas 4 horas de corriente al día:</p>
<ul>{''.join(f'<li>{e(x)}</li>' for x in k['eq'])}</ul>
<p>Cada casa es distinta: un asesor confirma el cálculo con tus equipos reales antes de cerrar el precio.</p>
<h2>Especificaciones del Kit {n}</h2>
{table}
<p style="font-size:14px;color:var(--muted)">Las marcas pueden variar según el inventario (normalmente inversores Anenji, baterías TB Solano y paneles Longi). Te confirmamos los modelos exactos al agendar la instalación. <a href="instalacion-y-garantia">Instalación, marcas y garantía</a>.</p>
<h2>Compara con los otros kits</h2>
{kit_links(n)}
<h2>Preguntas frecuentes</h2>
{faq_links()}
"""
    product = {"@context": "https://schema.org", "@type": "Product", "name": f"Kit solar {n} BBK Energy",
               "description": desc, "image": f"{SITE}/img/kit{n}.webp", "url": f"{SITE}/{k['slug']}",
               "brand": {"@type": "Brand", "name": "BBK Energy Solutions"},
               "offers": {"@type": "Offer", "price": str(k["price"]), "priceCurrency": "USD", "availability": "https://schema.org/InStock",
                          "url": f"{SITE}/{k['slug']}", "seller": ORG}}
    if k.get("video"):
        product["subjectOf"] = {"@type": "VideoObject", "name": f"Kit {n} de BBK Energy funcionando", "url": k["video"]}
    return page(k["slug"], title, desc, body, [product, crumbs([("Inicio", ""), (f"Kit {n}", k["slug"])])], "Kits solares")

def faq_ld(qa):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]}

def build_faq(f):
    body = f"""<p class="crumbs"><a href="./">Inicio</a> › <a href="preguntas-frecuentes">Preguntas frecuentes</a></p>
<h1>{e(f['title'])}</h1>
<p class="lead">{e(f['lead'])}</p>
{''.join(f'<div class="qa"><h2>{e(q)}</h2><p>{e(a)}</p></div>' for q, a in f['qa'])}
<div class="cta"><a class="btn btn-wa" href="{e(wa('Hola, tengo una pregunta sobre los kits solares.'))}" target="_blank" rel="noopener">Preguntar por WhatsApp</a><a class="btn btn-ghost" href="./#finder">Encuentra tu kit en 60 s</a></div>
<h2>Nuestros kits</h2>
{kit_links()}
<h2>Más preguntas</h2>
{faq_links(f['slug'])}
"""
    desc = f["lead"]
    return page(f["slug"], f"{f['title']} | BBK Energy", desc, body,
                [faq_ld(f["qa"]), crumbs([("Inicio", ""), ("Preguntas frecuentes", "preguntas-frecuentes"), (f["title"], f["slug"])])],
                "Preguntas frecuentes")

def build_hub():
    allqa = [qa for f in FAQ for qa in f["qa"]]
    body = """<p class="crumbs"><a href="./">Inicio</a> › Preguntas frecuentes</p>
<h1>Preguntas frecuentes sobre los kits solares</h1>
<p class="lead">Todo lo que nos preguntan antes de instalar un kit solar en casa: qué kit elegir, aire acondicionado, apagones, pago, instalación y garantía.</p>
""" + "".join(f'<h2><a href="{f["slug"]}" style="color:var(--text);text-decoration:none">{e(f["title"])}</a></h2><p>{e(f["lead"])} <a href="{f["slug"]}">Leer más</a></p>' for f in FAQ) + f"""
<h2>Nuestros kits</h2>
{kit_links()}
"""
    return page("preguntas-frecuentes", "Preguntas frecuentes sobre kits solares para casa | BBK Energy",
                "Respuestas sobre kits solares para casa: qué kit necesito, aire acondicionado, apagones en Cuba, pago después de instalar, instalación y garantía.",
                body, [faq_ld(allqa), crumbs([("Inicio", ""), ("Preguntas frecuentes", "preguntas-frecuentes")])], "Ayuda")

# ---------- Zonas de servicio (datos de Jorge, 8 dic 2026) ----------
# Traslado: tarifa por km de ida desde la sucursal. Distancias por carretera hasta la capital provincial
# (calcularruta.com, aproximadas). La Habana y Santa Clara usan la tarifa habitual que da Jorge.
SUC = {
    "jaguey": dict(name="Jagüey Grande", prov="Matanzas", rate=1.4),
    "cabaiguan": dict(name="Cabaiguán", prov="Sancti Spíritus", rate=1.2, main=True),
    "pinar": dict(name="Pinar del Río", prov="Pinar del Río", rate=None),
}
ZONAS = [
    dict(slug="kit-solar-pinar-del-rio", prov="Pinar del Río", cap="Pinar del Río", suc="pinar"),
    dict(slug="kit-solar-artemisa", prov="Artemisa", cap="Artemisa", suc="jaguey", km=228,
         note="Desde la sucursal de Jagüey Grande atendemos la provincia de Artemisa, excepto los municipios de Bahía Honda, Candelaria y San Cristóbal, a los que por ahora no llegamos."),
    dict(slug="kit-solar-la-habana", prov="La Habana", cap="La Habana", suc="jaguey", km=148, fixed=240),
    dict(slug="kit-solar-mayabeque", prov="Mayabeque", cap="San José de las Lajas", suc="jaguey", km=117, fixed=200),
    dict(slug="kit-solar-matanzas", prov="Matanzas", cap="Matanzas", suc="jaguey", km=86,
         note="Nuestra sucursal de Jagüey Grande está en la propia provincia de Matanzas, así que el traslado a municipios cercanos es más corto."),
    dict(slug="kit-solar-cienfuegos", prov="Cienfuegos", cap="Cienfuegos", suc="jaguey", km=91),
    dict(slug="kit-solar-villa-clara", prov="Villa Clara", cap="Santa Clara", suc="cabaiguan", km=93, fixed=112),
    dict(slug="kit-solar-sancti-spiritus", prov="Sancti Spíritus", cap="Sancti Spíritus", suc="cabaiguan", km=20,
         note="Cabaiguán es nuestra sucursal principal, en la propia provincia de Sancti Spíritus. También se encarga de las reparaciones de garantía."),
    dict(slug="kit-solar-ciego-de-avila", prov="Ciego de Ávila", cap="Ciego de Ávila", suc="cabaiguan", km=132),
    dict(slug="kit-solar-camaguey", prov="Camagüey", cap="Camagüey", suc="cabaiguan", km=208),
    dict(slug="kit-solar-las-tunas", prov="Las Tunas", cap="Las Tunas", suc="cabaiguan", km=329),
    dict(slug="kit-solar-granma", prov="Granma", cap="Bayamo", suc="cabaiguan", km=410),
]
NO_ZONA = "Holguín, Santiago de Cuba, Guantánamo ni la Isla de la Juventud"

def traslado(z):
    if z.get("fixed"): return z["fixed"]
    r = SUC[z["suc"]]["rate"]
    return int(round(z["km"] * r / 5.0) * 5) if r else None

def zona_links(cur=None):
    return '<div class="others">' + "".join(
        f'<a href="{z["slug"]}"{" aria-current=\"page\"" if z["slug"] == cur else ""}>{e(z["prov"])}</a>'
        for z in ZONAS if z["slug"] != cur) + "</div>"

def build_zona(z):
    su = SUC[z["suc"]]; t = traslado(z); p = z["prov"]
    if t:
        tr = f"Requiere cotización · estimado aprox. {usd(t)}"
        tr_txt = (f"El traslado requiere cotización: depende de tu municipio y dirección. Como referencia, desde nuestra sucursal de {su['name']} "
                  f"hasta {z['cap']} se estima en aproximadamente {usd(t)}. Un asesor te confirma la cifra exacta antes de cerrar el precio.")
        ex = (f'<table class="specs"><tr><th scope="row">Kit 3 + traslado</th><td>{usd(3300)} + {usd(t)} ≈ <b>{usd(3300 + t)}</b></td></tr>'
              f'<tr><th scope="row">Kit 5 + traslado</th><td>{usd(8140)} + {usd(t)} ≈ <b>{usd(8140 + t)}</b></td></tr></table>'
              f'<p style="font-size:14px;color:var(--muted)">Estimado aproximado hasta {e(z["cap"])}; el traslado final requiere cotización. La instalación y los accesorios ya van incluidos en el precio del kit.</p>')
    else:
        tr = "Requiere cotización"
        tr_txt = f"El traslado desde nuestra sucursal de {su['name']} lo calcula un asesor según tu municipio y dirección."
        ex = ""
    title = f"Kits solares en {p}, Cuba · instalación y traslado | BBK Energy"
    desc = f"Kits solares para casa en {p} con instalación incluida. Sucursal {su['name']}, traslado con cotización{(' (estimado aprox. ' + usd(t) + ')') if t else ''}, instalación en 7 a 10 días y pago después de instalar."
    msg = f"Hola, vivo en {p} y quiero cotizar un kit solar con traslado a mi dirección."
    body = f"""<p class="crumbs"><a href="./">Inicio</a> › <a href="zonas-de-servicio">Zonas de servicio</a> › {e(p)}</p>
<h1>Kits solares en {e(p)}</h1>
<p class="lead">Instalamos kits solares para casa en {e(p)} desde nuestra sucursal de {e(su['name'])}. Llevamos el kit, lo instalamos y pagas solo cuando todo está funcionando.</p>
<div class="cta"><a class="btn btn-wa" href="{e(wa(msg))}" target="_blank" rel="noopener">Cotizar en {e(p)} por WhatsApp</a><a class="btn btn-ghost" href="./#finder">Encuentra tu kit</a></div>
<table class="specs">
<tr><th scope="row">Sucursal</th><td>{e(su['name'])}{' (sucursal principal)' if su.get('main') else ''}, {e(su['prov'])}</td></tr>
<tr><th scope="row">Traslado a {e(z['cap'])}</th><td>{e(tr)}</td></tr>
<tr><th scope="row">Plazo</th><td>Traslado e instalación en 7 a 10 días, por lo general</td></tr>
<tr><th scope="row">Pago</th><td>Después de instalar, sin reserva ni anticipo · tarjeta de crédito</td></tr>
<tr><th scope="row">Garantía</th><td>Incluida en el servicio</td></tr>
</table>
<h2>¿Cuánto cuesta el traslado a {e(p)}?</h2>
<p>{e(tr_txt)}</p>
{ex}
{f'<div class="box">{e(z["note"])}</div>' if z.get('note') else ''}
<h2>Qué kit elegir</h2>
<p>Con la red dando solo unas horas de corriente al día, los kits están pensados para que la casa funcione sin depender de ella. Del Kit 1 al 4 cubren luces, refrigerador, ventiladores, TV y cocina ligera; para aire acondicionado necesitas el <a href="kit-5">Kit 5</a> o el <a href="kit-6">Kit 6</a>.</p>
{kit_links()}
<h2>Otras provincias</h2>
<p>Por ahora no llegamos a {NO_ZONA}.</p>
{zona_links(z['slug'])}
"""
    ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": "Instalación de kits solares para casa",
          "name": f"Kits solares instalados en {p}", "description": desc, "url": f"{SITE}/{z['slug']}", "provider": ORG,
          "areaServed": {"@type": "AdministrativeArea", "name": f"{p}, Cuba"}}
    return page(z["slug"], title, desc, body, [ld, crumbs([("Inicio", ""), ("Zonas de servicio", "zonas-de-servicio"), (p, z["slug"])])], "Zonas de servicio")

def build_zonas_hub():
    rows = "".join(
        f'<tr><th scope="row"><a href="{z["slug"]}">{e(z["prov"])}</a></th><td>{e(SUC[z["suc"]]["name"])}</td><td>{("aprox. " + usd(traslado(z)) + " hasta " + e(z["cap"])) if traslado(z) else "Requiere cotización"}</td></tr>'
        for z in ZONAS)
    body = f"""<p class="crumbs"><a href="./">Inicio</a> › Zonas de servicio</p>
<h1>Zonas de servicio en Cuba</h1>
<p class="lead">Instalamos kits solares para casa desde tres sucursales: Cabaiguán (la principal), Jagüey Grande y Pinar del Río. El traslado requiere cotización según tu dirección; abajo tienes un estimado aproximado por provincia.</p>
<table class="specs"><tr><th scope="col">Provincia</th><th scope="col">Sucursal</th><th scope="col">Traslado estimado</th></tr>{rows}</table>
<p style="font-size:14px;color:var(--muted)">Estimados aproximados hasta la capital provincial, solo como referencia. El traslado requiere cotización: un asesor te confirma la cifra exacta para tu dirección.</p>
<div class="box">Por ahora no llegamos a {NO_ZONA}, ni a los municipios de Bahía Honda, Candelaria y San Cristóbal (Artemisa).</div>
<div class="cta"><a class="btn btn-wa" href="{e(wa('Hola, quiero saber el traslado de un kit solar a mi dirección.'))}" target="_blank" rel="noopener">Preguntar el traslado por WhatsApp</a></div>
<h2>Nuestros kits</h2>
{kit_links()}
"""
    ld = {"@context": "https://schema.org", "@type": "Service", "serviceType": "Instalación de kits solares para casa",
          "provider": ORG, "url": f"{SITE}/zonas-de-servicio",
          "areaServed": [{"@type": "AdministrativeArea", "name": f"{z['prov']}, Cuba"} for z in ZONAS]}
    return page("zonas-de-servicio", "Zonas de servicio en Cuba: sucursales y traslado de kits solares | BBK Energy",
                "Provincias de Cuba donde instalamos kits solares para casa, sucursales de Cabaiguán, Jagüey Grande y Pinar del Río, y traslado aproximado a cada provincia.",
                body, [ld, crumbs([("Inicio", ""), ("Zonas de servicio", "zonas-de-servicio")])], "Zonas de servicio")

def main():
    out = {}
    for k in KITS: out[k["slug"] + ".html"] = build_kit(k)
    for f in FAQ: out[f["slug"] + ".html"] = build_faq(f)
    out["preguntas-frecuentes.html"] = build_hub()
    for z in ZONAS: out[z["slug"] + ".html"] = build_zona(z)
    out["zonas-de-servicio.html"] = build_zonas_hub()
    for name, s in out.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as fh: fh.write(s)
    # sitemap
    urls = ["", "terminos.html", "privacidad.html", "uso-de-datos.html", "preguntas-frecuentes"] + [k["slug"] for k in KITS] + [f["slug"] for f in FAQ] + ["zonas-de-servicio"] + [z["slug"] for z in ZONAS]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh: fh.write(sm)
    print("\n".join(sorted(out)))

if __name__ == "__main__":
    main()
