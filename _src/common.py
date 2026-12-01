"""Constantes, estilos y bloques compartidos del sitio. Solo datos confirmados."""

DOMAIN = "https://dracatalinabeltran.com"
WA = "573203118517"
PHONE = "+57 320 311 8517"
EMAIL = "dc.beltran18@gmail.com"
ADDRESS = "Cra. 25 #12 Sur 59, El Poblado, Medellín"
UPDATED = "2026-11-10"
HOME_ES = "/"
HOME_EN = "/en/veneers-medellin/"
INSTAGRAM = "https://www.instagram.com/dracatalinabeltran/"
FACEBOOK = "https://www.facebook.com/dracatalinabeltran"
GBP_MAP = "https://www.google.com/maps/search/?api=1&query=Dra.+Catalina+Beltr%C3%A1n+Dise%C3%B1o+de+Sonrisa+Medellin&query_place_id=ChIJ5UxszfqDRo4R-RxohnoXKdA"
ID_DENTIST = DOMAIN + "/#consultorio-medellin"
ID_PERSON = DOMAIN + "/dra-catalina-beltran/#dra"

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def fecha_es(d): y, m, dd = d.split("-"); return f"{int(dd)} de {MESES[int(m)-1]} de {y}"
def fecha_en(d): y, m, dd = d.split("-"); return f"{MONTHS[int(m)-1]} {int(dd)}, {y}"

DENTIST_SCHEMA = {
    "@type": "Dentist", "@id": ID_DENTIST,
    "name": "Dra. Catalina Beltrán - Diseño de Sonrisa en Medellín",
    "url": DOMAIN + "/", "image": DOMAIN + "/img/og.jpg", "logo": DOMAIN + "/icon-180.png",
    "telephone": PHONE, "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "Cra. 25 #12 Sur 59, El Poblado", "addressLocality": "Medellín",
                "addressRegion": "Antioquia", "addressCountry": "CO"},
    "geo": {"@type": "GeoCoordinates", "latitude": 6.1974442, "longitude": -75.5571896},
    "hasMap": GBP_MAP,
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "21:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "07:00", "closes": "17:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "07:00", "closes": "14:00"},
    ],
    "areaServed": {"@type": "City", "name": "Medellín"},
    "priceRange": "USD 145 – USD 5.900", "currenciesAccepted": "USD, COP",
    "knowsLanguage": ["es", "en"],
    "employee": {"@id": ID_PERSON}, "founder": {"@id": ID_PERSON},
    "sameAs": [INSTAGRAM, FACEBOOK, GBP_MAP],
    "makesOffer": [
        {"@type": "Offer", "name": "Carilla de porcelana E-max (por diente)", "price": "380", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Carilla de resina (por diente)", "price": "145", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "10 carillas de porcelana E-max", "price": "3800", "priceCurrency": "USD"},
        {"@type": "Offer", "name": "Sonrisa completa: 20 carillas de porcelana E-max", "price": "5900", "priceCurrency": "USD"},
    ],
}
PERSON_SCHEMA = {
    "@type": "Person", "@id": ID_PERSON, "name": "Catalina Beltrán", "honorificPrefix": "Dra.",
    "jobTitle": "Odontóloga estética", "url": DOMAIN + "/dra-catalina-beltran/",
    "image": DOMAIN + "/img/dra-catalina-beltran-odontologa-estetica-medellin.webp", "worksFor": {"@id": ID_DENTIST},
    "knowsLanguage": ["es", "en"],
    "alumniOf": [{"@type": "Organization", "name": "Colegio Odontológico Colombiano"},
                 {"@type": "Organization", "name": "Federación Odontológica Colombiana"},
                 {"@type": "CollegeOrUniversity", "name": "Universidad EAN"}],
    "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "Registro profesional",
                       "name": "Odontóloga registrada en el RETHUS (Colombia) desde 2011"},
                      {"@type": "EducationalOccupationalCredential", "credentialCategory": "Especialización",
                       "name": "Especialista en Estética Dental, Federación Odontológica Colombiana"}],
    "sameAs": [INSTAGRAM, FACEBOOK],
}

CSS = """
@font-face{font-family:"Tenor Sans";src:url(/fonts/tenor-sans-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Jost";src:url(/fonts/jost-300.woff2) format("woff2");font-weight:300;font-display:swap}
@font-face{font-family:"Jost";src:url(/fonts/jost-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Jost";src:url(/fonts/jost-500.woff2) format("woff2");font-weight:500;font-display:swap}
:root{--ink:#0b0a09;--ink2:#15130f;--line:#2b271f;--text:#efe9df;--muted:#b9b0a2;--gold:#c9a96e;--wa:#25d366;--wa-ink:#062b14;
--display:"Tenor Sans","Optima",sans-serif;--body:"Jost",system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--ink);color:var(--text);font:300 18px/1.65 var(--body)}
a{color:var(--gold)}img,video{max-width:100%;height:auto;display:block}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;background:#fff;color:#000;padding:8px;z-index:20}
.wrap{max-width:880px;margin:0 auto;padding:0 20px}
header{border-bottom:1px solid var(--line);position:sticky;top:0;background:rgba(11,10,9,.95);backdrop-filter:blur(8px);z-index:5}
header .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:62px;max-width:1080px}
.brand{font-family:var(--display);color:var(--text);text-decoration:none;font-size:19px;white-space:nowrap}
.brand small{display:block;font:400 11px/1.2 var(--body);color:var(--muted);letter-spacing:.1em;text-transform:uppercase}
header nav{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:4px 16px}
header nav a{color:var(--muted);text-decoration:none;font-size:14px;padding:12px 0;display:inline-block}header nav a:hover{color:var(--text)}
@media(max-width:760px){header nav .d{display:none}}
h1,h2,h3{font-family:var(--display);font-weight:400;line-height:1.2;color:#fff}
h1{font-size:clamp(30px,6vw,46px);margin:28px 0 14px}h2{font-size:clamp(23px,4.4vw,31px);margin:52px 0 12px}h3{font-size:21px;margin:28px 0 6px}
.lead{font-size:20px;color:var(--text)}.muted{color:var(--muted);font-size:15px}
.byline{display:flex;gap:10px;align-items:center;font-size:14px;color:var(--muted);margin:10px 0}
.byline img{width:40px;height:40px;border-radius:50%;object-fit:cover;object-position:top}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--wa);color:var(--wa-ink);font-weight:500;text-decoration:none;padding:14px 22px;border-radius:999px;font-size:17px}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 6px}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:16px}
th,td{text-align:left;padding:11px 10px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--gold);font-weight:500}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:12px;margin:18px 0}
.card{background:var(--ink2);border:1px solid var(--line);border-radius:14px;padding:18px;color:var(--text);text-decoration:none}
a.card:hover{border-color:var(--gold)}
.card b{display:block;font-family:var(--display);font-weight:400;font-size:26px;color:var(--gold);line-height:1.2;margin-bottom:4px}
.card span{display:block;font-size:15px;color:var(--muted)}
.ba{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:14px 0}figure{margin:0}figcaption{font-size:13px;color:var(--muted);text-align:center;padding-top:4px}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:14px 0}.gallery img{border-radius:12px}
.doc{display:grid;grid-template-columns:200px 1fr;gap:22px;align-items:start}.doc img{border-radius:14px}
@media(max-width:640px){.doc{grid-template-columns:1fr}.doc img{max-width:220px}}
details{border-bottom:1px solid var(--line);padding:12px 0}summary{cursor:pointer;font-weight:500;color:#fff}details p{margin:8px 0 0}
.crumbs{font-size:13px;color:var(--muted);margin-top:18px;line-height:2.2}.crumbs a{color:var(--muted)}
.related{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.related a{border:1px solid var(--line);border-radius:999px;padding:8px 14px;text-decoration:none;font-size:15px}
.note{border-left:3px solid var(--gold);padding:4px 0 4px 14px;color:var(--muted);font-size:16px}
.map{width:100%;height:320px;border:0;border-radius:14px;filter:grayscale(.3)}
.tv{margin:16px 0}.tv-box{position:relative;background:#000;border:1px solid rgba(201,169,110,.45);border-radius:14px;overflow:hidden}
.tv-box video{display:block;width:100%;height:100%;object-fit:cover}
.tv-box .pv{position:absolute;inset:0;pointer-events:none;background:transparent}
.tv-play{position:absolute;inset:0;margin:auto;z-index:2;width:72px;height:72px;border-radius:50%;border:0;background:var(--gold);color:var(--ink);display:grid;place-items:center;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.45)}
.tv-play svg{width:32px;height:32px;margin-left:4px}
.pv-tag{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);z-index:2;white-space:nowrap;font:500 .85rem var(--body);color:#fff;background:rgba(8,8,7,.72);border:1px solid rgba(201,169,110,.6);padding:7px 13px;border-radius:999px;pointer-events:none}
.tv.playing .tv-play,.tv.playing .pv,.tv.playing .pv-tag{display:none}
.video iframe{width:100%;height:auto;aspect-ratio:16/9;border:0;border-radius:14px;display:block;margin:16px 0}
.final{margin-top:56px;padding-top:8px;border-top:1px solid var(--line)}
footer{border-top:1px solid var(--line);margin-top:56px;padding:28px 0 96px;font-size:15px;color:var(--muted)}footer a{color:var(--muted)}
footer .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px}footer b{color:var(--text);font-weight:500}
footer ul{list-style:none;padding:0;margin:6px 0}footer li{margin:4px 0}
.float{position:fixed;right:16px;bottom:16px;z-index:9;display:flex;gap:8px;align-items:center;background:var(--wa);color:var(--wa-ink);border-radius:999px;padding:12px 18px;font-weight:500;text-decoration:none;box-shadow:0 8px 24px rgba(0,0,0,.4)}
.cmp{position:relative;width:100%;margin:14px 0 6px;overflow:hidden;user-select:none;touch-action:pan-y;border-radius:6px;background:#1b3034}
.cmp>div{position:absolute;inset:0}.cmp img{width:100%;height:100%;object-fit:cover;display:block}
.cmp-a{clip-path:inset(0 0 0 var(--pos,50%))}
.cmp-t{position:absolute;top:12px;font-size:12px;font-weight:600;padding:4px 10px;border-radius:999px;background:rgba(13,27,30,.75);color:#fff;pointer-events:none}
.cmp-t.l{left:12px}.cmp-t.r{right:12px}
.cmp-h{position:absolute;top:0;bottom:0;left:var(--pos,50%);width:2px;background:#fff;transform:translateX(-1px);pointer-events:none}
.cmp-h::after{content:"";position:absolute;top:50%;left:50%;width:42px;height:42px;border-radius:50%;background:#fff;transform:translate(-50%,-50%);box-shadow:0 2px 10px rgba(0,0,0,.25);background-image:linear-gradient(90deg,transparent 13px,#0d1b1e 13px 15px,transparent 15px 27px,#0d1b1e 27px 29px,transparent 29px)}
.cmp input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.cmp-hint{text-align:center;font-size:13px;margin-top:0}
/* ---- Landing (diseño de sonrisa en Medellín) ---- */
.lp .wrap{max-width:1120px}
.lp .band{padding:56px 0;border-top:1px solid var(--line)}.lp .band.light{background:var(--ink2)}
.lp .band h2{margin-top:0}.lp .band section+section h2{margin-top:44px}
.lp .case-top{max-width:560px;margin:44px auto 0;text-align:center}.lp .case-top h2{margin:0 0 16px}.lp .case-top .ctas{justify-content:center}
.lp .case-one{max-width:560px;margin:0 auto}.lp .ans{font-size:19px;max-width:760px}
.lp .strip{background:var(--gold);color:var(--ink);text-align:center;font:500 12px/1.4 var(--body);letter-spacing:.12em;text-transform:uppercase;padding:9px 16px}
.lp .hero{border-top:0;padding:28px 0 40px;background:radial-gradient(1200px 500px at 85% 0,rgba(201,169,110,.10),transparent 60%)}
.lp .hero-g{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.lp .hero h1{font-size:clamp(36px,6.2vw,60px);margin:18px 0 6px;letter-spacing:.01em}
.lp .eyebrow{color:var(--gold);font-size:15px;margin:18px 0 0}
.lp .sub{font-family:var(--display);font-size:clamp(21px,3vw,27px);color:var(--text);margin:0 0 14px;line-height:1.3}.lp .sub em{color:var(--gold);font-style:italic}
.lp .hero .lead{font-size:18px}
.lp .ticks{display:flex;flex-wrap:wrap;gap:6px 18px;list-style:none;padding:0;margin:14px 0;font-size:15px;color:var(--muted)}
.lp .ticks li::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--gold);margin-right:8px;vertical-align:middle}
.lp .rail-h{display:flex;justify-content:space-between;align-items:end;gap:12px;margin-bottom:10px}
.lp .rail-h p{margin:0;font-family:var(--display);letter-spacing:.06em;text-transform:uppercase;font-size:15px;color:var(--text)}
.lp .rail-h span{font-size:13px;color:var(--gold);border:1px solid var(--gold);border-radius:999px;padding:4px 12px;white-space:nowrap}
.lp .rail{display:grid;grid-auto-flow:column;grid-auto-columns:78%;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px;scrollbar-width:thin}
.lp .rail figure{scroll-snap-align:start}.lp .rail img{border-radius:14px;aspect-ratio:3/4;object-fit:cover;width:100%}
.lp .rail figcaption{text-align:left;font-size:14px;color:var(--text);padding-top:8px}.lp .rail figcaption i{font-style:normal;margin-right:6px}
@media(min-width:900px){.lp .rail{grid-auto-columns:47%}}
.lp .trust{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:14px;overflow:hidden;margin-top:34px}
.lp .trust>*{background:var(--ink);padding:16px 14px;text-align:center;text-decoration:none;color:var(--muted);font-size:14px;line-height:1.35}
.lp .trust b{display:block;font-family:var(--display);font-weight:400;color:var(--gold);font-size:24px;margin-bottom:2px}
.lp .prices{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:22px 0 8px}
.lp .price{background:var(--ink);border:1px solid var(--line);border-radius:16px;padding:20px 18px}
.lp .price.hi{border-color:var(--gold);background:linear-gradient(180deg,rgba(201,169,110,.12),var(--ink))}
.lp .price h3{font:500 15px/1.35 var(--body);color:var(--muted);margin:0 0 10px}
.lp .price b{display:block;font-family:var(--display);font-weight:400;font-size:34px;color:#fff;line-height:1.1}
.lp .price s{display:block;color:var(--muted);font-size:14px;margin-top:6px}.lp .price small{display:block;color:var(--gold);font-size:14px;margin-top:6px}
.lp .inc{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:18px 0}
.lp .inc>div{border:1px solid var(--line);border-radius:14px;padding:16px 18px}.lp .inc h3{margin:0 0 6px;font-size:18px}
.lp .inc ul{margin:0;padding-left:20px;font-size:16px}
.lp .steps{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px;counter-reset:st}
.lp .step{border:1px solid var(--line);border-radius:16px;padding:22px 20px;background:var(--ink)}
.lp .step::before{counter-increment:st;content:"0" counter(st);display:block;font-family:var(--display);font-size:30px;color:var(--gold);margin-bottom:6px}
.lp .step h3{margin:0 0 6px}.lp .step p{margin:0;font-size:16px;color:var(--muted)}
.lp .days{list-style:none;padding:0;margin:22px 0;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.lp .days li{border-top:2px solid var(--gold);padding:14px 4px 0}.lp .days b{display:block;font-family:var(--display);font-weight:400;font-size:20px;color:#fff;margin-bottom:4px}
.lp .days span{font-size:16px;color:var(--muted)}
.lp .two{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}
.lp .opts{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:20px}
.lp .opt{display:block;border:1px solid var(--line);border-radius:16px;padding:22px 20px;text-decoration:none;color:var(--text);background:var(--ink)}
.lp .opt:hover{border-color:var(--gold)}.lp .opt h3{margin:0 0 4px}.lp .opt b{color:var(--gold);font-weight:500}.lp .opt p{margin:8px 0 0;font-size:16px;color:var(--muted)}
.lp .dra{display:grid;grid-template-columns:.8fr 1.2fr;gap:40px;align-items:center}.lp .dra img{border-radius:18px;width:100%}
.lp .facts{display:grid;grid-template-columns:auto 1fr;gap:10px 18px;margin:18px 0;font-size:16px}.lp .facts dt{color:var(--gold)}.lp .facts dd{margin:0}
.lp .stars{color:var(--gold);letter-spacing:2px}
.lp .gbtn{display:inline-block;border:1px solid var(--gold);color:var(--gold);border-radius:999px;padding:11px 20px;text-decoration:none;margin-top:6px}
.lp .closing{text-align:center;background:radial-gradient(800px 300px at 50% 100%,rgba(201,169,110,.12),transparent 70%)}
.lp .closing h2{font-size:clamp(28px,5vw,42px)}.lp .closing .ctas{justify-content:center}
.lp .crumbs{margin-top:6px}.lp .byline{margin-top:16px}
@media(max-width:899px){.lp .hero-g,.lp .two,.lp .dra{grid-template-columns:1fr}.lp .hero-g{gap:26px}
.lp .prices{grid-template-columns:1fr 1fr}.lp .steps,.lp .opts{grid-template-columns:1fr}.lp .days{grid-template-columns:1fr 1fr}
.lp .trust{grid-template-columns:1fr 1fr}.lp .dra img{max-width:420px}
.lp .hero-g>div:last-child{order:-1}.lp .rail{grid-auto-columns:62%}.lp .hero{padding-top:18px}.lp .strip .x{display:none}}
@media(max-width:520px){.lp .inc{grid-template-columns:1fr}.lp .band{padding:42px 0}.lp .price b{font-size:28px}}
"""

WA_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3Z"/></svg>'

NAV_ES = ('<a href="/diseno-de-sonrisa/">Tratamientos</a><a href="/precio-diseno-de-sonrisa-colombia/">Precios</a>'
          '<a href="/antes-y-despues/" class="d">Resultados</a><a href="/dra-catalina-beltran/" class="d">La doctora</a>'
          '<a href="/pacientes-internacionales/" class="d">Pacientes internacionales</a><a href="{ALT}" hreflang="en">EN</a>')
NAV_EN = ('<a href="/en/veneers-medellin/">Veneers</a><a href="/en/cost-of-veneers-colombia/">Prices</a>'
          '<a href="/en/dr-catalina-beltran/" class="d">The doctor</a><a href="{ALT}" hreflang="es">ES</a>')

FOOTER_ES = f"""<div class="cols">
<div><b>Dra. Catalina Beltrán</b><br>Odontología estética<br>{ADDRESS}<br>
WhatsApp <a href="{{WA}}">{PHONE}</a><br><a href="{INSTAGRAM}">Instagram</a></div>
<div><b>Tratamientos</b><ul><li><a href="/diseno-de-sonrisa/">Diseño de sonrisa</a></li><li><a href="/diseno-de-sonrisa/carillas-de-porcelana-emax/">Carillas de porcelana E-max</a></li>
<li><a href="/diseno-de-sonrisa/carillas-de-resina/">Carillas de resina</a></li><li><a href="/diseno-de-sonrisa/microdiseno-de-sonrisa/">Microdiseño de sonrisa</a></li><li><a href="/blanqueamiento-dental-medellin/">Blanqueamiento dental</a></li></ul></div>
<div><b>Pacientes</b><ul><li><a href="/diseno-de-sonrisa-medellin/">Diseño de sonrisa en Medellín</a></li><li><a href="/precio-diseno-de-sonrisa-colombia/">Precios</a></li>
<li><a href="/antes-y-despues/">Antes y después</a></li><li><a href="/pacientes-internacionales/">Pacientes internacionales</a></li>
<li><a href="/contacto/">Contacto</a></li><li><a href="/privacidad/">Privacidad</a></li></ul></div>
</div><p class="muted">Los precios publicados son de referencia; el precio exacto lo confirma la doctora tras revisar tu caso. La información de este sitio es orientativa y no reemplaza una valoración odontológica.</p>"""

FOOTER_EN = f"""<div class="cols">
<div><b>Dr. Catalina Beltrán</b><br>Cosmetic dentistry<br>{ADDRESS}, Colombia<br>
WhatsApp <a href="{{WA}}">{PHONE}</a><br><a href="{INSTAGRAM}">Instagram</a></div>
<div><b>Pages</b><ul><li><a href="/en/veneers-medellin/">Veneers in Medellín</a></li><li><a href="/en/cost-of-veneers-colombia/">Cost of veneers in Colombia</a></li>
<li><a href="/en/dr-catalina-beltran/">About Dr. Catalina</a></li><li><a href="/">Español</a></li></ul></div>
</div><p class="muted">Published prices are reference prices; your exact price is confirmed by the doctor after reviewing your case. This site is for information only and does not replace a dental assessment.</p>"""

CTA_ES = '<div class="ctas"><a class="btn" href="{WA}">{WAICON} Pregúntale tu precio a la doctora</a></div><p class="muted">Valoración gratis por WhatsApp · respuesta el mismo día · sin compromiso</p>'
CTA_EN = '<div class="ctas"><a class="btn" href="{WA}">{WAICON} Ask the doctor for your price</a></div><p class="muted">Free assessment on WhatsApp · same-day reply · no commitment</p>'

PRICE_TABLE_ES = """<table><thead><tr><th>Tratamiento</th><th>Precio de referencia</th></tr></thead><tbody>
<tr><td><a href="/diseno-de-sonrisa/carillas-de-porcelana-emax/">Carilla de porcelana E-max</a> (por diente)</td><td>USD 380</td></tr>
<tr><td><a href="/diseno-de-sonrisa/carillas-de-resina/">Carilla de resina</a> (por diente)</td><td>USD 145</td></tr>
<tr><td>10 carillas de porcelana E-max (sonrisa superior)</td><td>USD 3.800</td></tr>
<tr><td>Sonrisa completa: 20 carillas de porcelana E-max</td><td>USD 5.900 (USD 295 por diente)</td></tr></tbody></table>"""

PRICE_TABLE_EN = """<table><thead><tr><th>Treatment</th><th>Reference price</th></tr></thead><tbody>
<tr><td>E-max porcelain veneer (per tooth)</td><td>USD 380</td></tr>
<tr><td>Composite veneer (per tooth)</td><td>USD 145</td></tr>
<tr><td>10 E-max porcelain veneers (upper smile)</td><td>USD 3,800</td></tr>
<tr><td>Full smile: 20 E-max porcelain veneers</td><td>USD 5,900 (USD 295 per tooth)</td></tr></tbody></table>"""

INCLUDES_ES = "<ul><li>Valoración y diseño digital</li><li>Carillas sin desgaste dental</li><li>Limpieza previa</li><li>Control por videollamada</li></ul><p>No incluye vuelos ni hotel.</p>"
INCLUDES_EN = "<ul><li>Assessment and digital design</li><li>No tooth reduction</li><li>Cleaning beforehand</li><li>Video follow-up at home</li></ul><p>Flights and hotel are not included.</p>"

CASES = {
    # archivo antes, archivo después, ancho, alto, alt antes ES, alt después ES, alt antes EN, alt después EN
    "caso1": ("diseno-de-sonrisa-medellin-antes-caso-1.webp", "diseno-de-sonrisa-medellin-despues-caso-1.webp", 600, 367,
              "Sonrisa antes del diseño de sonrisa, caso 1",
              "La misma sonrisa después del diseño de sonrisa con la Dra. Catalina Beltrán en Medellín",
              "Smile before smile design, case 1", "The same smile after smile design with Dr. Catalina Beltrán in Medellín"),
    "caso2": ("carillas-emax-antes-caso-2.webp", "carillas-emax-sin-desgaste-despues-caso-2.webp", 600, 367,
              "Dientes antes de las carillas de porcelana E-max, caso 2",
              "Los mismos dientes después de carillas de porcelana E-max sin desgaste, Dra. Catalina Beltrán, Medellín",
              "Teeth before E-max porcelain veneers, case 2", "The same teeth after no-prep E-max porcelain veneers, Dr. Catalina Beltrán, Medellín"),
    "caso2b": ("carillas-emax-antes-perfil-caso-2.webp", "carillas-emax-sin-desgaste-despues-perfil-caso-2.webp", 400, 600,
               "Perfil de la sonrisa antes de las carillas de porcelana E-max, caso 2",
               "Perfil de la misma sonrisa después de carillas de porcelana E-max sin desgaste, Dra. Catalina Beltrán, Medellín",
               "Side view of the smile before E-max porcelain veneers, case 2",
               "Side view of the same smile after no-prep E-max porcelain veneers, Dr. Catalina Beltrán, Medellín"),
    "caso3": ("diseno-de-sonrisa-en-resina-antes-caso-3.webp", "diseno-de-sonrisa-en-resina-despues-caso-3.webp", 600, 367,
              "Sonrisa de un paciente de Estados Unidos antes del diseño de sonrisa en resina, caso 3",
              "La misma sonrisa después del diseño de sonrisa en resina en 12 dientes con la Dra. Catalina Beltrán en Medellín",
              "Smile before composite smile design, case 3", "The same smile after composite smile design with Dr. Catalina Beltrán in Medellín"),
    "caso5": ("carillas-emax-20-dientes-antes-caso-5.webp", "carillas-emax-20-dientes-despues-caso-5.webp", 780, 960,
              "Rostro de un paciente sonriendo antes de sus 20 carillas de porcelana E-max, caso 5",
              "El mismo paciente después de 20 carillas de porcelana E-max Press con la Dra. Catalina Beltrán en Medellín",
              "Patient smiling before his 20 E-max porcelain veneers, case 5",
              "The same patient after 20 E-max Press porcelain veneers with Dr. Catalina Beltrán in Medellín"),
}
CAPTIONS = {"caso5": ("Caso real de la Dra. Catalina Beltrán: sonrisa completa con 20 carillas de disilicato E-max Press. Publicado con autorización del paciente.",
                       "Real case by Dr. Catalina Beltrán: full smile with 20 E-max Press porcelain veneers. Published with the patient's permission."),
            "caso2b": ("Mismo paciente, vista de perfil, antes y después de sus carillas E-max.",
                       "Same patient, side view, before and after his E-max veneers."),
            "caso3": ("Caso real de la Dra. Catalina Beltrán: diseño de sonrisa en resina en 12 dientes, 6 superiores y 6 inferiores. El paciente viajó desde Estados Unidos.",
                      "Real case by Dr. Catalina Beltrán: composite smile design on 12 teeth, 6 upper and 6 lower. The patient traveled from the United States."),
            "caso2": ("Caso real de la Dra. Catalina Beltrán: 6 carillas superiores de porcelana E-max, sin desgaste dental. El paciente viajó desde Francia.",
                      "Real case by Dr. Catalina Beltrán: 6 upper no-prep E-max porcelain veneers. The patient traveled from France.")}

COPIES = []  # (archivo base, archivo nuevo): build.py crea las copias con nombre propio por página

# Nombres en inglés para las fotos de casos que salen en páginas en inglés
CASES_EN_FILES = {"caso1": ("veneers-medellin-before-case-1.webp", "veneers-medellin-after-case-1.webp")}

def ba(n, es=True):
    fa, fd, w, h, aa, ad, ea, ed = CASES[n]
    if not es and n in CASES_EN_FILES:
        COPIES.extend([(fa, CASES_EN_FILES[n][0]), (fd, CASES_EN_FILES[n][1])])
        fa, fd = CASES_EN_FILES[n]
    a, d = ("Antes", "Después") if es else ("Before", "After")
    alt_a, alt_d = (aa, ad) if es else (ea, ed)
    cap = CAPTIONS.get(n)
    capt = f'<p class="muted">{cap[0] if es else cap[1]}</p>' if cap else ""
    return (f'<div class="ba"><figure><img src="/img/{fa}" width="{w}" height="{h}" alt="{alt_a}" loading="lazy" decoding="async"><figcaption>{a}</figcaption></figure>'
            f'<figure><img src="/img/{fd}" width="{w}" height="{h}" alt="{alt_d}" loading="lazy" decoding="async"><figcaption>{d}</figcaption></figure></div>{capt}')

def ba_slider(n, es=True):
    """Antes y después con máscara deslizable. Las dos fotos siguen en el HTML con su alt (SEO igual)."""
    fa, fd, w, h, aa, ad, ea, ed = CASES[n]
    a, d = ("Antes", "Después") if es else ("Before", "After")
    alt_a, alt_d = (aa, ad) if es else (ea, ed)
    hint = "Desliza la línea para comparar." if es else "Drag the line to compare."
    lab = "Comparar antes y después" if es else "Compare before and after"
    cap = CAPTIONS.get(n)
    capt = f'<p class="muted">{cap[0] if es else cap[1]}</p>' if cap else ""
    def im(f, alt):
        b = f[:-5]
        return (f'<img src="/img/{f}" srcset="/img/{f} 600w, /img/{b}-910.webp 910w" sizes="(min-width:880px) 840px, calc(100vw - 40px)" '
                f'width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async">')
    return (f'<figure class="cmp" style="--pos:50%;aspect-ratio:{w}/{h}"><div class="cmp-b">{im(fa, alt_a)}</div><div class="cmp-a">{im(fd, alt_d)}</div>'
            f'<span class="cmp-t l">{a}</span><span class="cmp-t r">{d}</span><span class="cmp-h" aria-hidden="true"></span>'
            f'<input type="range" min="0" max="100" value="50" aria-label="{lab}"></figure><p class="muted cmp-hint">{hint}</p>{capt}')


def ba_page(n, fa_new, fd_new, alt_a, alt_d, caption):
    """El mismo caso en otra página, con nombre de archivo, alt y leyenda propios de ese tema."""
    fa, fd, w, h = CASES[n][:4]
    COPIES.extend([(fa, fa_new), (fd, fd_new)])
    return (f'<div class="ba"><figure><img src="/img/{fa_new}" width="{w}" height="{h}" alt="{alt_a}" loading="lazy" decoding="async"><figcaption>Antes</figcaption></figure>'
            f'<figure><img src="/img/{fd_new}" width="{w}" height="{h}" alt="{alt_d}" loading="lazy" decoding="async"><figcaption>Después</figcaption></figure></div>'
            f'<p class="muted">{caption}</p>')

VIDEO_FILE = "/video/paciente-estados-unidos-se-ve-por-primera-vez-diseno-de-sonrisa-medellin"
VIDEO_SCHEMA = {
    "@type": "VideoObject", "@id": DOMAIN + "/#video-paciente-eeuu",
    "name": "Paciente de Estados Unidos se ve por primera vez después de su diseño de sonrisa en Medellín",
    "description": "Un paciente de Estados Unidos se mira por primera vez al terminar su diseño de sonrisa con la Dra. Catalina Beltrán, odontóloga estética en El Poblado, Medellín.",
    "thumbnailUrl": DOMAIN + VIDEO_FILE + ".webp", "contentUrl": DOMAIN + VIDEO_FILE + ".mp4",
    "uploadDate": "2026-11-07", "duration": "PT19S", "inLanguage": "en",
    "creator": {"@id": ID_PERSON}, "publisher": {"@id": ID_DENTIST},
}
def _testi_video(base, title, w, h, caption, style=""):
    """Video con vista previa en movimiento y sin sonido; al tocar se reproduce el original con sonido."""
    st = f' style="{style}"' if style else ""
    return (f'<figure class="tv"{st}><div class="tv-box" style="aspect-ratio:{w}/{h}">'
            f'<video controls title="{title}" playsinline preload="none" poster="{base}.webp" width="{w}" height="{h}"><source src="{base}.mp4" type="video/mp4"></video>'
            f'<video class="pv" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" poster="{base}.webp" data-src="{base}-pv.mp4"></video>'
            f'<span class="pv-tag" aria-hidden="true">🔊 Toca para ver con sonido</span>'
            f'<button type="button" class="tv-play" aria-label="Reproducir video"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg></button></div>'
            f'<figcaption>{caption}</figcaption></figure>')

VIDEO_ES = _testi_video("/video/paciente-estados-unidos-se-ve-por-primera-vez-diseno-de-sonrisa-medellin",
    "Paciente de Estados Unidos se ve por primera vez después de su diseño de sonrisa en Medellín", 720, 720,
    "Paciente de Estados Unidos al verse por primera vez, al terminar su tratamiento en Medellín.")
VIDEO2_ES = _testi_video("/video/testimonio-paciente-diseno-de-sonrisa-medellin",
    "Testimonio de un paciente después de su diseño de sonrisa con la Dra. Catalina Beltrán en Medellín", 720, 1280,
    "Un paciente cuenta su experiencia al terminar su diseño de sonrisa en el consultorio de El Poblado.",
    "max-width:400px;margin-left:auto;margin-right:auto")
VIDEO_EN = (VIDEO_ES.replace("Paciente de Estados Unidos al verse por primera vez, al terminar su tratamiento en Medellín.",
                            "A patient from the United States seeing his new smile for the first time, right after treatment in Medellín.")
            .replace("🔊 Toca para ver con sonido", "🔊 Tap to watch with sound").replace("Reproducir video", "Play video"))

PATIENTS_ES = """<div class="gallery">
<figure><img src="/img/paciente-estados-unidos-con-la-dra-catalina-beltran-medellin.webp" width="600" height="800" alt="Paciente de Estados Unidos junto a la Dra. Catalina en el consultorio" loading="lazy"><figcaption>Paciente de Estados Unidos</figcaption></figure>
<figure><img src="/img/paciente-italia-nueva-sonrisa-medellin.webp" width="600" height="800" alt="Paciente de Italia con su nueva sonrisa en Medellín" loading="lazy"><figcaption>Paciente de Italia</figcaption></figure>
<figure><img src="/img/paciente-manizales-diseno-de-sonrisa-consultorio.webp" width="600" height="800" alt="Paciente de Manizales en el consultorio después de su tratamiento" loading="lazy"><figcaption>Paciente de Manizales, Colombia</figcaption></figure>
<figure><img src="/img/paciente-estados-unidos-consultorio-dra-catalina-beltran.webp" width="600" height="800" alt="Paciente de Estados Unidos junto a la doctora en el consultorio" loading="lazy"><figcaption>Paciente de Estados Unidos</figcaption></figure></div>"""
PATIENTS_EN = (PATIENTS_ES.replace("Paciente de Estados Unidos junto a la Dra. Catalina en el consultorio", "Patient from the United States with Dr. Catalina at the office")
               .replace("Paciente de Italia con su nueva sonrisa en Medellín", "Patient from Italy with her new smile in Medellín")
               .replace("Paciente de Manizales en el consultorio después de su tratamiento", "Patient from Manizales after treatment")
               .replace("Paciente de Estados Unidos junto a la doctora en el consultorio", "Patient from the United States with the doctor")
               .replace(">Paciente de Estados Unidos<", ">Patient from the United States<").replace(">Paciente de Italia<", ">Patient from Italy<")
               .replace(">Paciente de Manizales, Colombia<", ">Patient from Manizales, Colombia<"))
# Las páginas en inglés usan copias de las fotos con nombre de archivo en inglés (build.py las crea)
EN_FILES = {'paciente-estados-unidos-con-la-dra-catalina-beltran-medellin.webp': 'patient-united-states-with-dr-catalina-beltran-medellin.webp', 'paciente-italia-nueva-sonrisa-medellin.webp': 'patient-italy-new-smile-medellin.webp', 'paciente-manizales-diseno-de-sonrisa-consultorio.webp': 'patient-manizales-colombia-smile-design.webp', 'paciente-estados-unidos-consultorio-dra-catalina-beltran.webp': 'patient-united-states-dr-catalina-beltran-office.webp'}
for _es, _en in EN_FILES.items():
    COPIES.append((_es, _en))
    PATIENTS_EN = PATIENTS_EN.replace("/img/" + _es, "/img/" + _en)


DOCTOR_ES = """<div class="doc"><img src="/img/dra-catalina-beltran-odontologa-estetica-medellin-480.webp" width="480" height="640" alt="Dra. Catalina Beltrán, odontóloga estética en Medellín" loading="lazy">
<div><h3>Dra. Catalina Beltrán</h3><p>Odontóloga con 15 años de experiencia, registrada en el RETHUS desde 2011 y especialista en Estética Dental. Revisa personalmente tus fotos, diseña tu sonrisa y te atiende en su consultorio de El Poblado, en español o en inglés.</p>
<p><a href="/dra-catalina-beltran/">Conoce su formación y experiencia</a></p></div></div>"""
DOCTOR_EN = """<div class="doc"><img src="/img/dr-catalina-beltran-cosmetic-dentist-medellin-480.webp" width="480" height="640" alt="Dr. Catalina Beltrán, cosmetic dentist in Medellín" loading="lazy">
<div><h3>Dr. Catalina Beltrán</h3><p>A dentist with 15 years of experience, licensed in Colombia's national health registry (RETHUS) since 2011 and a specialist in Cosmetic Dentistry. She reviews your photos herself, designs your smile and treats you personally at her office in El Poblado, in English or Spanish.</p>
<p><a href="/en/dr-catalina-beltran/">Her training and experience</a></p></div></div>"""

MAP = '<iframe class="map" title="Mapa del consultorio" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=Dra.%20Catalina%20Beltr%C3%A1n%20Cra.%2025%20%2312%20Sur%2059%20Medell%C3%ADn&output=embed"></iframe>'

COPIES.extend([("dra-catalina-beltran-odontologa-estetica-medellin-480.webp", "dr-catalina-beltran-cosmetic-dentist-medellin-480.webp"),
               ("dra-catalina-beltran-odontologa-estetica-medellin.webp", "dr-catalina-beltran-cosmetic-dentist-medellin.webp")])
