"""Páginas en español.
Reglas: cada dato y cada pregunta vive en UNA sola página (sin canibalización);
la tabla completa de precios solo está en Precios; las demás enlazan.
Marcas [REVISAR] = afirmaciones clínicas que la doctora debe confirmar."""
from common import *

T = "/diseno-de-sonrisa/"
P_EMAX = T + "carillas-de-porcelana-emax/"
P_RES = T + "carillas-de-resina/"
P_MED = "/diseno-de-sonrisa-medellin/"
P_PRICE = "/precio-diseno-de-sonrisa-colombia/"
P_DRA = "/dra-catalina-beltran/"
P_BA = "/antes-y-despues/"
P_INT = "/pacientes-internacionales/"
P_CONT = "/contacto/"
P_MEJOR = "/mejor-diseno-de-sonrisa-medellin/"
P_MICRO = T + "microdiseno-de-sonrisa/"
P_BLANQ = "/blanqueamiento-dental-medellin/"
P_SD = "/carillas-sin-desgaste/"
P_NAT = T + "diseno-de-sonrisa-natural/"

TRAT = ("Tratamientos", T)
def wa(t): return f"Hola Dra. Catalina 👋 Vi su página web ({t}) y tengo una pregunta. Mi nombre es: "
PRICE_LINE = f'Porcelana E-max USD 380 por diente · resina USD 145 por diente · sonrisa completa de 20 carillas de porcelana USD 5.900. <a href="{P_PRICE}">Ver precios y qué incluyen</a>.'

PAGES = []

# ---------------- INICIO ----------------
PAGES.append(dict(path="/", lang="es", byline=False,
    title="Dra. Catalina Beltrán | Odontóloga estética en Medellín",
    desc="Odontóloga estética en El Poblado, Medellín. Carillas sin desgaste en porcelana E-max y resina, con precio cerrado. 15 años de experiencia, 5,0 en Google.",
    h1="Dra. Catalina Beltrán, odontóloga estética en Medellín",
    pre_h1=f"""<section class="banner"><h2 class="pre-h">La Dra. Catalina con sus pacientes</h2><p>Pacientes de Estados Unidos, Italia y Colombia en su consultorio de El Poblado, Medellín. <span class="swipe" aria-hidden="true">Desliza →</span></p>{PATIENTS_ES.replace('loading="lazy"', 'fetchpriority="high"', 2)}</section>
""",
    lead=("La Dra. Catalina Beltrán es odontóloga estética en El Poblado, Medellín, con 15 años de experiencia y calificación de 5,0 en Google. "
          "Hace diseños de sonrisa con carillas de porcelana E-max y de resina sin desgaste dental, con precio cerrado antes de empezar: desde USD 145 por diente en resina y USD 5.900 por una sonrisa completa de 20 carillas de porcelana."),
    wa=wa("inicio"),
    body=f"""<div class="cards stats"><div class="card"><b>5,0</b><span>Calificación en Google</span></div><div class="card"><b>15 años</b><span>de experiencia</span></div>
<div class="card"><b>0 desgaste</b><span>Carillas sin desgastar tus dientes</span></div><div class="card"><b>USD 295</b><span>por diente en sonrisa completa de porcelana</span></div></div>
<section><h2>Tratamientos</h2>
<p>La Dra. Catalina Beltrán hace diseños de sonrisa con carillas de porcelana E-max y carillas de resina, sin desgaste dental.</p>
<div class="cards">
<a class="card" href="{P_EMAX}"><b>Porcelana E-max</b><span>Carillas de porcelana a la medida. USD 380 por diente.</span></a>
<a class="card" href="{P_RES}"><b>Resina</b><span>La opción de menor inversión para un diseño completo. USD 145 por diente.</span></a>
<a class="card" href="{T}"><b>Guía de diseño de sonrisa</b><span>Tipos, microdiseño, blanqueamiento y cómo elegir.</span></a></div></section>
<section><h2>Precios</h2><p>{PRICE_LINE}</p></section>
<section><h2>Resultados</h2><p>Estos son resultados reales de diseño de sonrisa de la Dra. Catalina Beltrán en Medellín, publicados con autorización de los pacientes.</p>{ba("caso1")}<p><a href="{P_BA}">Ver más casos de antes y después</a></p></section>
<section><h2>Cómo funciona</h2><p>Todo empieza por WhatsApp: la doctora revisa tus fotos, te da un precio cerrado y luego haces el tratamiento en su consultorio de El Poblado.</p><ol>
<li><b>Escríbele por WhatsApp.</b> Cuéntale qué te gustaría cambiar y envía 3 fotos con tu celular. Solo en casos muy puntuales la doctora pide una radiografía.</li>
<li><b>Recibe tu valoración.</b> La doctora te dice qué opción te conviene, cuántos dientes tratar y el precio cerrado.</li>
<li><b>Haz tu tratamiento</b> en el <a href="{P_MED}">consultorio de El Poblado, Medellín</a>. Si vives fuera de Colombia: <a href="{P_INT}">un solo viaje de mínimo 4 días</a>.</li></ol></section>
<section><h2>Tu odontóloga</h2>{DOCTOR_ES}<p>¿Estás comparando opciones? Mira <a href="{P_MEJOR}">cómo elegir dónde hacerte el diseño de sonrisa en Medellín</a>.</p></section>
<section><h2>Consultorio</h2><p>{ADDRESS}. <a href="{P_CONT}">Ver mapa y contacto</a>.</p></section>""",
    related=[("Diseño de sonrisa en Medellín", P_MED), ("Precios", P_PRICE), ("Pacientes internacionales", P_INT)]))

# ---------------- MEDELLÍN ----------------
MED_FAQS = [
    ("¿Atienden en inglés?", "Sí. La doctora atiende en español e inglés, por WhatsApp y en el consultorio."),
]
PAGES.append(dict(path=P_MED, lang="es", alt="/en/veneers-medellin/", crumb="Diseño de sonrisa en Medellín", schema_type="MedicalWebPage",
    title="Diseño de sonrisa en Medellín: precios en USD y casos reales",
    desc="Diseño de sonrisa en Medellín sin desgaste dental: porcelana E-max USD 380 y resina USD 145 por diente, en El Poblado. Casos reales y valoración gratis.",
    h1="Diseño de sonrisa en Medellín",
    pre_h1=f"""<section class="banner"><h2 class="pre-h">Pacientes de la Dra. Catalina en Medellín</h2><p>Pacientes de Estados Unidos, Italia y Colombia en el consultorio de El Poblado, después de su diseño de sonrisa. <span class="swipe" aria-hidden="true">Desliza →</span></p>{PATIENTS_ES.replace('loading="lazy"', 'fetchpriority="high"', 2)}</section>
""",
    lead=("En Medellín, la Dra. Catalina Beltrán hace diseños de sonrisa con carillas de porcelana E-max (USD 380 por diente) y de resina (USD 145 por diente), sin desgaste dental, en su consultorio de El Poblado. "
          "Recibes el plan y el precio cerrado antes de empezar, y la valoración es gratis por WhatsApp."),
    wa=wa("diseño de sonrisa Medellín"), faqs=MED_FAQS, image="/video/paciente-estados-unidos-se-ve-por-primera-vez-diseno-de-sonrisa-medellin.webp", video=True,
    body=f"""<section><p>Este paciente viajó desde Estados Unidos a Medellín para su diseño de sonrisa con la Dra. Catalina. El video lo muestra en el consultorio de El Poblado, al terminar el tratamiento, cuando se mira por primera vez.</p>
{VIDEO_ES}</section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa en Medellín?</h2>
<p>Con la Dra. Catalina Beltrán en Medellín, el precio depende del tratamiento: el microdiseño cuesta en promedio USD 40 por diente, las carillas de resina USD 145 por diente y las de porcelana E-max USD 380 por diente. Una sonrisa completa de 20 carillas E-max cuesta USD 5.900, unos USD 295 por diente.</p>
<table><thead><tr><th>Tratamiento</th><th>Precio de referencia</th><th>Para qué sirve</th></tr></thead><tbody>
<tr><td><a href="{P_MICRO}">Microdiseño</a></td><td>En promedio USD 40 por diente, mínimo 12 dientes</td><td>Mejorar solo los bordes de los dientes</td></tr>
<tr><td><a href="{P_RES}">Carillas de resina</a></td><td>USD 145 por diente</td><td>Cambio completo de forma, tamaño y color con menor inversión</td></tr>
<tr><td><a href="{P_EMAX}">Carillas de porcelana E-max</a></td><td>USD 380 por diente · 10 carillas USD 3.800 · 20 carillas USD 5.900</td><td>Cambio completo, el resultado más duradero</td></tr>
</tbody></table>
<p>El precio incluye valoración y diseño digital, limpieza previa y control por videollamada; no incluye vuelos ni hotel. Si vives en Colombia, pide tu precio en pesos por WhatsApp. El número exacto de dientes lo define la doctora al ver 3 fotos de tu sonrisa. <a href="{P_PRICE}">Ver todos los precios</a>.</p>
<p class="muted">Precios vigentes en diciembre de 2026.</p></section>
<section><h2>¿De qué depende el precio de un diseño de sonrisa en Medellín?</h2>
<p>El precio de tu diseño de sonrisa en Medellín depende de tres cosas: el material (resina USD 145 o porcelana E-max USD 380 por diente), cuántos dientes se tratan y si antes hay que tratar caries o encías. La Dra. Catalina te da el total cerrado en la valoración gratis por WhatsApp.</p>
<ul><li><b>Material:</b> la resina es la opción de menor inversión y dura de 5 a 7 años en promedio, hasta 10 con mantenimiento; la porcelana E-max dura de 10 a 20 años o más con mantenimiento. <a href="{P_PRICE}">Compara cuánto rinde cada material por año</a>.</li>
<li><b>Número de dientes:</b> no todas las sonrisas necesitan el mismo número de carillas. Como referencia, 10 carillas E-max cuestan USD 3.800 y 20 carillas E-max, USD 5.900; la doctora define cuántas necesitas al ver tus fotos.</li>
<li><b>Salud previa:</b> si hay caries o encías inflamadas, se tratan primero. La doctora te lo dice en la valoración, antes de darte el precio.</li>
<li><b>Cómo pagas</b> (no cambia el total): efectivo, transferencia o tarjeta. Si vives en Colombia, la doctora te confirma el valor en pesos por WhatsApp.</li></ul></section>
<section><h2>¿Qué opciones de diseño de sonrisa hay en Medellín?</h2>
<p>Las dos formas de hacer un diseño completo son las <a href="{P_EMAX}">carillas de porcelana E-max</a>, más duraderas, y las <a href="{P_RES}">carillas de resina</a>, de menor inversión. Si solo quieres mejorar los bordes de tus dientes, el <a href="{P_MICRO}">microdiseño</a> es más rápido y de menor inversión; para aclarar el color, <a href="{T}">compara las opciones en la guía de diseño de sonrisa</a>.</p></section>
<section><h2>¿Cómo es el proceso en el consultorio?</h2>
<p>Le escribes a la doctora por WhatsApp y le envías 3 fotos con tu celular. Ella te dice qué opción te conviene, cuántos dientes tratar y el precio cerrado; si prefieres, por videollamada. Antes de tocar un diente, planifica tu diseño digital. En el consultorio hace la limpieza previa y el tratamiento, y el control posterior es por videollamada.</p></section>
<section><h2>Resultados en Medellín</h2>
<h3>Antes y después en el consultorio de El Poblado</h3>
<p>Un caso real de la Dra. Catalina en Medellín: 6 carillas superiores de porcelana E-max colocadas sin desgaste dental, en su consultorio de El Poblado. El paciente viajó desde Francia.</p>
{ba_page("caso2", "diseno-de-sonrisa-medellin-el-poblado-antes.webp", "diseno-de-sonrisa-medellin-el-poblado-despues-carillas-emax.webp",
 "Sonrisa antes del diseño de sonrisa en Medellín", "La misma sonrisa después del diseño de sonrisa con carillas E-max sin desgaste en El Poblado, Medellín",
 "Caso real en el consultorio de El Poblado, Medellín: 6 carillas superiores de porcelana E-max sin desgaste, paciente que viajó desde Francia.")}
<h3>Sonrisa completa con 20 carillas de disilicato E-max</h3>
<p>Para quien busca una sonrisa completa: en este caso de la Dra. Catalina se colocaron 20 carillas de disilicato E-max Press. Como referencia, 20 carillas E-max cuestan USD 5.900; el detalle está en la <a href="{P_PRICE}">página de precios</a>.</p>
{ba("caso5")}
<h3>Lo que cuenta un paciente al terminar</h3>
{VIDEO2_ES}
<p>Mira el <a href="{P_EMAX}">caso de las 6 carillas E-max de frente y de perfil</a>, o <a href="{P_BA}">todos los casos de antes y después</a>.</p></section>
<section><h2>¿Por qué elegir a la Dra. Catalina?</h2>
<p>La Dra. Catalina Beltrán coloca las <a href="{P_SD}">carillas sin desgaste dental</a>, da un precio cerrado antes de empezar y atiende personalmente a cada paciente.</p>
<ul><li>Carillas sin desgaste dental: tus dientes naturales se conservan.</li><li>Precio cerrado antes de empezar, publicado en dólares.</li><li>Atención personal de la doctora, en español e inglés.</li>
<li>15 años de experiencia y registro en el RETHUS desde 2011.</li><li>Consultorio en El Poblado, una de las zonas de Medellín con más hoteles y restaurantes.</li></ul>
<p>Si estás comparando opciones, revisa <a href="{P_MEJOR}">cómo elegir el mejor diseño de sonrisa en Medellín</a>.</p>
{DOCTOR_ES}</section>
<section><h2>¿Dónde queda el consultorio?</h2><p><b>Dra. Catalina Beltrán - Diseño de Sonrisa en Medellín</b><br>Cra. 25 #12 Sur 59, El Poblado, Medellín · WhatsApp <a href="{{WA}}">{PHONE}</a></p><p>Si vienes de otro país, el hotel Ibis Medellín está a 300 m.</p>{MAP}</section>""",
    related=[("Precios", P_PRICE), ("Guía de diseño de sonrisa", T), ("Pacientes internacionales", P_INT)]))

# ---------------- CÓMO ELEGIR (MEJOR) ----------------
MEJOR_FAQS = [
    ("¿Cómo verifico si una odontóloga está registrada?",
     "En la consulta pública del RETHUS (Registro Único Nacional del Talento Humano en Salud) del Ministerio de Salud de Colombia, buscando su nombre o su número de documento. La Dra. Catalina Beltrán está registrada desde 2011."),
    ("¿Puedo saber si soy candidato antes de ir al consultorio?",
     "Sí. La valoración es gratis por WhatsApp: envías 3 fotos con tu celular y la Dra. Catalina te dice qué opción te conviene y el precio cerrado de tu caso."),
]
PAGES.append(dict(path=P_MEJOR, lang="es", updated="2026-11-19", crumb="Cómo elegir diseño de sonrisa en Medellín", schema_type="MedicalWebPage",
    title="¿Cuál es el mejor diseño de sonrisa en Medellín? Cómo elegir",
    desc="Cómo elegir el mejor diseño de sonrisa y la odontóloga correcta en Medellín: 6 criterios verificables, preguntas para la consulta y señales de alerta.",
    h1="¿Cuál es el mejor diseño de sonrisa en Medellín?",
    lead=("No hay un diseño de sonrisa que sea el mejor para todos: el mejor es el que conserva tus dientes, se ve natural con tu cara y dura muchos años. "
          "Para elegir dónde hacértelo en Medellín, revisa seis criterios que puedes comprobar tú mismo: registro profesional, desgaste dental, casos reales, opiniones verificables, precio cerrado y material. "
          "Aquí te explicamos cómo comprobar cada uno y cómo los cumple la Dra. Catalina Beltrán."),
    wa=wa("cómo elegir diseño de sonrisa"), faqs=MEJOR_FAQS,
    body=f"""<section><h2>¿Qué hace que un diseño de sonrisa sea el mejor?</h2>
<p>Un buen diseño de sonrisa se planifica según tu cara, tu tono de piel y tu mordida, para que el resultado se vea <a href="{P_NAT}">natural y no exagerado</a>. Conserva la mayor cantidad posible de diente natural, empieza por revisar la salud de dientes y encías, y usa un material que dure lo que esperas. Si un tratamiento solo promete dientes muy blancos y parejos, sin hablar de nada de esto, no es la mejor opción aunque sea la más rápida o la más barata.</p>
<p>Además, no todas las personas necesitan carillas. Si tus dientes tienen buena forma y solo quieres aclarar el color o mejorar los bordes, un <a href="{P_BLANQ}">blanqueamiento</a> o un <a href="{P_MICRO}">microdiseño</a> puede ser suficiente; <a href="{T}">compara las opciones en la guía de diseño de sonrisa</a>. Y si hay caries o encías inflamadas, se tratan primero: una buena odontóloga te lo dice en la valoración, aunque eso signifique no hacer carillas.</p></section>
<section><h2>6 criterios para elegir dónde hacerte el diseño de sonrisa en Medellín</h2>
<p>Estos son los puntos que conviene revisar con cualquier odontóloga antes de pagar, y lo que encontrarás con la Dra. Catalina Beltrán.</p>
<table><thead><tr><th>Criterio</th><th>Qué revisar</th><th>Con la Dra. Catalina Beltrán</th></tr></thead><tbody>
<tr><td><b>1. Registro profesional</b></td><td>Que esté registrada en el RETHUS y que tenga formación en estética dental.</td><td>Registrada en el RETHUS desde 2011, 15 años de experiencia y especialista en Estética Dental. <a href="{P_DRA}">Ver su formación</a>.</td></tr>
<tr><td><b>2. Que conserve tus dientes</b></td><td>Pregunta si las carillas requieren desgastar tus dientes y cuánto.</td><td>Carillas sin desgaste dental: tus dientes naturales se conservan.</td></tr>
<tr><td><b>3. Casos reales</b></td><td>Fotos de antes y después de pacientes reales, no imágenes de catálogo.</td><td>Casos publicados con autorización, entre ellos pacientes que viajaron desde Francia y Estados Unidos. <a href="{P_BA}">Ver antes y después</a>.</td></tr>
<tr><td><b>4. Opiniones verificables</b></td><td>Reseñas en Google con nombre, no testimonios anónimos.</td><td>Calificación de 5,0 en Google (diciembre de 2026). <a href="https://www.google.com/maps/search/?api=1&amp;query=Dra.%20Catalina%20Beltr%C3%A1n%20-%20Dise%C3%B1o%20de%20Sonrisa%20en%20Medellin&amp;query_place_id=ChIJ5UxszfqDRo4R-RxohnoXKdA" rel="noopener" target="_blank">Ver las opiniones en Google</a>.</td></tr>
<tr><td><b>5. Precio claro y cerrado</b></td><td>Que el precio esté publicado, que diga qué incluye y que no cambie después de empezar.</td><td>Porcelana E-max USD 380 por diente, resina USD 145 por diente y sonrisa completa de 20 carillas de porcelana USD 5.900, con precio cerrado antes de empezar. <a href="{P_PRICE}">Ver precios</a>. Si vives en Colombia, pide tu precio en pesos por WhatsApp.</td></tr>
<tr><td><b>6. Material y duración</b></td><td>Que te explique la diferencia entre porcelana y resina, y cuánto dura cada una.</td><td>Porcelana E-max: de 10 a 20 años o más con mantenimiento. Resina: de 5 a 7 años en promedio, hasta 10 con mantenimiento.</td></tr>
</tbody></table></section>
<section><h2>¿Cuál es la mejor doctora para diseño de sonrisa en Medellín?</h2>
<p>La mejor odontóloga para ti es la que cumple los seis criterios anteriores y te explica tu caso antes de cobrarte. Estas son las preguntas que conviene hacerle en la valoración:</p>
<ul><li>¿Mis dientes y encías están sanos para hacerme carillas, o hay que tratar algo antes?</li>
<li>¿Hay que desgastar mis dientes? ¿Cuánto y por qué?</li>
<li>¿Porcelana o resina en mi caso, y cuánto dura cada una?</li>
<li>¿Cuál es el precio cerrado y qué incluye: diseño digital, limpieza, controles?</li>
<li>¿Puedo ver casos reales parecidos al mío?</li>
<li>¿Quién me atiende en cada cita?</li></ul>
<p>La Dra. Catalina Beltrán responde estas preguntas en la valoración gratis por WhatsApp, antes de que tomes cualquier decisión, y atiende personalmente a cada paciente en su consultorio de El Poblado.</p>
{DOCTOR_ES}</section>
<section><h2>Señales de alerta antes de hacerte un diseño de sonrisa</h2>
<ul><li>Un precio que no dice qué incluye o que cambia una vez empezado el tratamiento.</li>
<li>Desgastar dientes sanos sin explicarte por qué es necesario en tu caso.</li>
<li>Empezar sin revisar la salud de tus dientes y encías.</li>
<li>Fotos de resultados que no son de pacientes de esa misma odontóloga.</li>
<li>Presión para pagar antes de recibir una valoración y un plan.</li></ul></section>
<section><h2>Pacientes de la Dra. Catalina</h2><p>Pacientes de Colombia y de otros países que se hicieron su diseño de sonrisa en el consultorio de El Poblado.</p>{PATIENTS_ES}</section>
<section><h2>¿Dónde atiende la Dra. Catalina en Medellín?</h2><p><b>Dra. Catalina Beltrán - Diseño de Sonrisa en Medellín</b><br>{ADDRESS} · WhatsApp <a href="{{WA}}">{PHONE}</a>. Si vives fuera de Colombia, el tratamiento se hace en <a href="{P_INT}">un solo viaje de mínimo 4 días</a>.</p></section>""",
    related=[("Diseño de sonrisa en Medellín", P_MED), ("Precios", P_PRICE), ("Antes y después", P_BA)]))

# ---------------- PILAR ----------------
PILAR_FAQS = [
    ("¿El diseño de sonrisa es bueno o malo?",
     "Es un tratamiento seguro cuando lo hace una odontóloga calificada después de revisar la salud de dientes y encías. Los problemas suelen venir de tratamientos sin valoración previa o de desgastar dientes sanos sin necesidad."),
]
PAGES.append(dict(path=T, lang="es", crumb="Diseño de sonrisa", schema_type="MedicalWebPage",
    title="¿Qué es el diseño de sonrisa? Tipos, duración y cómo elegir",
    desc="Qué es el diseño de sonrisa, sus tipos (porcelana, resina, microdiseño, blanqueamiento), cuánto dura y quién puede hacérselo. Guía de una odontóloga.",
    h1="Diseño de sonrisa: qué es, tipos y cómo elegir",
    lead=("El diseño de sonrisa es un plan odontológico que define la forma, el tamaño, el color y la proporción de tus dientes según tu cara, y luego lo lleva a cabo con carillas de porcelana, carillas de resina, microdiseño o blanqueamiento. "
          "La opción correcta depende de cuánto quieres cambiar, de tu presupuesto y de la salud de tus dientes."),
    wa=wa("diseño de sonrisa"), faqs=PILAR_FAQS,
    body=f"""<section><h2>¿Qué tipos de diseño de sonrisa hay?</h2>
<p>Hay cuatro tipos de diseño de sonrisa: carillas de porcelana E-max, carillas de resina, microdiseño y blanqueamiento. Se diferencian en qué cambian y en cuándo conviene cada uno.</p>
<table><thead><tr><th>Opción</th><th>Precio</th><th>Duración</th></tr></thead><tbody>
<tr><td><a href="{P_EMAX}">Carillas de porcelana E-max</a></td><td>USD 380 por diente</td><td>10 a 20 años o más con mantenimiento</td></tr>
<tr><td><a href="{P_RES}">Carillas de resina</a></td><td>USD 145 por diente</td><td>5 a 7 años; hasta 10 con mantenimiento</td></tr>
<tr><td><a href="{P_MICRO}">Microdiseño</a></td><td>En promedio USD 40 por diente</td><td>Hasta 3 años aprox.</td></tr>
<tr><td><a href="{P_BLANQ}">Blanqueamiento</a></td><td>COP 650.000</td><td>1 a 3 años en promedio</td></tr></tbody></table>
<p>Las carillas E-max y de resina cambian forma, tamaño y color; el microdiseño solo trabaja los bordes, en resina, y el blanqueamiento solo aclara el color de los dientes naturales.</p>
<p>Precios: {PRICE_LINE}</p></section>
<section><h2>¿Cuál es el diseño de sonrisa más recomendable?</h2>
<p>Depende de cuánto quieras cambiar: la porcelana E-max es la más recomendable si buscas un cambio completo de forma y color que dure muchos años; la resina, si quieres ese mismo cambio con menor inversión, y el microdiseño, si solo quieres mejorar los bordes. La doctora lo define al ver tus fotos.</p>
<h3>Carillas de porcelana E-max: USD 380 por diente</h3>
<p>Son la opción más duradera y no se manchan. Convienen cuando quieres cambiar forma, tamaño y color de forma estable. Con bruxismo fuerte, la doctora suele elegir zirconio.</p>
<h3>Carillas de resina: USD 145 por diente</h3>
<p>Logran el mismo tipo de cambio que la porcelana, con menor inversión inicial. Con los años pueden necesitar pulido o retoques.</p>
<h3>Microdiseño: en promedio USD 40 por diente</h3>
<p>Trabaja solo los bordes, en resina y sin desgaste. No sirve si los dientes están muy desalineados.</p>
<p>Si lo que quieres es saber cómo elegir a la odontóloga, revisa <a href="{P_MEJOR}">los 6 criterios para elegir dónde hacerte el diseño de sonrisa</a>.</p></section>
<section><h2>¿Cómo se hacen las carillas de un diseño de sonrisa?</h2>
<p>Las carillas son láminas ultradelgadas que cubren el diente completo. Primero se toma un escáner 3D de tu boca y, con esa imagen, un laboratorio las fabrica con equipos CNC, en porcelana E-max (disilicato de litio) o en resina. Con la Dra. Catalina Beltrán se colocan sin desgastar tus dientes naturales. Si un diente ya fue desgastado en un diseño anterior o tu caso necesita ortodoncia primero, la doctora te lo explica en la valoración.</p>
<p>El <a href="{P_MICRO}">microdiseño</a> se hace de otra forma: la doctora lo hace a mano, solo en los bordes de cada diente y siempre en resina. Por eso es más rápido y de menor inversión que las carillas.</p></section>
<section><h2>¿Las carillas se manchan?</h2>
<p>Depende del material. Las carillas de resina pueden pigmentarse con los años, igual que el diente natural, sobre todo con bebidas oscuras como el café o el vino. Las <a href="{P_EMAX}">carillas de porcelana E-max</a>, hechas en disilicato de litio, no se manchan, son más resistentes y cuestan más: USD 380 por diente frente a USD 145 de las <a href="{P_RES}">carillas de resina</a>.</p></section>
<section><h2>¿Cómo se ve un diseño de sonrisa antes y después?</h2>
<p>Un diseño de sonrisa cambia la forma, el tamaño y el color de los dientes visibles, siempre en proporción con la cara. Estos son dos casos reales de la Dra. Catalina en Medellín.</p>
<h3>Diseño de sonrisa completo</h3>
{ba_page("caso1", "que-es-diseno-de-sonrisa-antes.webp", "que-es-diseno-de-sonrisa-despues.webp",
 "Dientes antes de un diseño de sonrisa, caso real en Medellín", "Los mismos dientes después del diseño de sonrisa: forma, tamaño y color en proporción con la cara",
 "Ejemplo de diseño de sonrisa: cambio de forma, tamaño y color de los dientes visibles.")}
<h3>Diseño de sonrisa con carillas de porcelana E-max</h3>
{ba_page("caso2", "tipos-de-diseno-de-sonrisa-carillas-emax-antes.webp", "tipos-de-diseno-de-sonrisa-carillas-emax-despues.webp",
 "Sonrisa antes de un diseño de sonrisa con carillas de porcelana", "La misma sonrisa después de un diseño de sonrisa con carillas de porcelana E-max sin desgaste",
 "Uno de los tipos de diseño de sonrisa: 6 carillas superiores de porcelana E-max, colocadas sin desgaste dental.")}
<p><a href="{P_BA}">Ver todos los casos de antes y después</a></p></section>
<section><h2>¿Cuál es la diferencia entre carillas y diseño de sonrisa?</h2>
<p>El diseño de sonrisa es el plan completo para cambiar tu sonrisa: la forma, el tamaño y el color de los dientes, planeados en digital según tu cara, tu tono de piel y tu mordida. Las carillas son una de las formas de llevar ese plan a tus dientes, pero no la única.</p>
<table><thead><tr><th></th><th>Diseño de sonrisa</th><th>Carillas</th></tr></thead><tbody>
<tr><td>Qué es</td><td>El plan y el resultado: cómo quedará tu sonrisa</td><td>Láminas ultradelgadas que cubren el diente completo</td></tr>
<tr><td>Cómo se hace</td><td>Fotos, escáner 3D y diseño digital antes de empezar</td><td>Un laboratorio las fabrica con equipos CNC a partir del escáner</td></tr>
<tr><td>Con qué se logra</td><td>Carillas, <a href="{P_MICRO}">microdiseño</a> o <a href="{P_BLANQ}">blanqueamiento</a>, según tu caso</td><td><a href="{P_EMAX}">Porcelana E-max</a> o <a href="{P_RES}">resina</a></td></tr>
<tr><td>Precio con la Dra. Catalina</td><td>Depende de la técnica y de cuántos dientes</td><td>USD 380 por diente en E-max; USD 145 en resina</td></tr></tbody></table>
<p>En la práctica, muchas personas llaman "diseño de sonrisa" a ponerse carillas en varios dientes, pero también puede hacerse con microdiseño o blanqueamiento. La doctora te dice qué técnica conviene en tu caso al ver 3 fotos de tu sonrisa por WhatsApp.</p></section>
<section><h2>¿Qué es mejor, carillas o microdiseño?</h2>
<p>Depende de cuánto quieres cambiar: el microdiseño solo trabaja los bordes de cada diente, mientras que las carillas cubren el diente completo. Ordenadas de mayor a menor inversión: carillas de porcelana E-max (disilicato de litio), carillas de resina y microdiseño. En los tres casos se suelen tratar los 6 dientes de arriba y los 6 de abajo que se ven al sonreír. <a href="{P_MICRO}">Ver qué es el microdiseño</a>.</p></section>
<section><h2>¿Cuándo basta un blanqueamiento en vez de carillas?</h2>
<p>El blanqueamiento aclara el color de los dientes naturales, pero no cambia su forma ni se puede aplicar sobre una carilla. Si solo te molesta el color y tus dientes están sanos, empieza por un <a href="{P_BLANQ}">blanqueamiento dental</a>. Si vas a hacerte carillas, conviene blanquear antes para elegir el tono final. Mira el <a href="{P_BLANQ}">precio y cuánto dura el blanqueamiento</a>.</p></section>
<section><h2>¿Cómo se hace un diseño de sonrisa?</h2>
<p>La doctora revisa tus fotos y la salud de tus dientes y encías. Luego diseña digitalmente tu sonrisa según tu cara, tu tono de piel y tu mordida, para un <a href="{P_NAT}">diseño de sonrisa natural</a>, y te muestra el plan con el precio cerrado. Solo cuando lo apruebas se hace la limpieza previa y el tratamiento en el <a href="{P_MED}">consultorio de El Poblado, Medellín</a>. El control posterior es por videollamada.</p></section>
<section><h2>¿Cuánto dura un diseño de sonrisa?</h2>
<p>Depende del material y de tus cuidados. La porcelana E-max es la opción más duradera: entre 10 y 20 años, e incluso más con un mantenimiento adecuado, y conserva su color. La resina dura en promedio de 5 a 7 años y, con mantenimiento, puede llegar hasta 10 años; con los años puede necesitar pulido o retoques. En ambos casos influyen la higiene diaria, los controles y hábitos como morder objetos duros o apretar los dientes.</p></section>
<section><h2>¿El diseño de sonrisa es para todos?</h2>
<p>No. El diseño de sonrisa es para adultos con dientes y encías sanos, o que los tratan antes de empezar. La salud va primero: si hay caries o enfermedad de las encías, se tratan antes. Además, cada técnica tiene sus propios límites, y por eso la doctora revisa tu caso antes de proponer un plan.</p>
<ul>
<li><strong>Caries o encías inflamadas:</strong> se tratan primero; el diseño se hace después.</li>
<li><strong>Bruxismo fuerte (apretar o rechinar los dientes):</strong> la doctora suele elegir carillas de zirconio en lugar de <a href="{P_EMAX}">E-max</a>.</li>
<li><strong>Dientes ya desgastados por un diseño anterior:</strong> la doctora no desgasta, pero ese esmalte ya se perdió, así que el plan se adapta a cómo llegan tus dientes. Si el caso no es viable para carillas, primero va a ortodoncia.</li>
<li><strong>Dientes muy desalineados:</strong> no son candidatos para <a href="{P_MICRO}">microdiseño</a>, que solo trabaja los bordes.</li>
<li><strong>Solo manchas en dientes sanos:</strong> puede bastar un <a href="{P_BLANQ}">blanqueamiento</a>, sin carillas.</li>
</ul>
<p>Si no sabes en cuál estás, envía fotos de tu sonrisa por WhatsApp y la doctora te dice qué opción conviene en tu caso.</p></section>""",
    related=[("Carillas de porcelana E-max", P_EMAX), ("Carillas de resina", P_RES), ("Diseño de sonrisa en Medellín", P_MED)]))

# ---------------- E-MAX ----------------
EMAX_FAQS = [
    ("¿Las carillas E-max requieren desgastar los dientes?", "No. La Dra. Catalina coloca las carillas sin desgastar tus dientes. Si un diente ya fue desgastado en un diseño anterior o tu caso necesita ortodoncia primero, te lo explica en la valoración."),
    ("¿Las carillas E-max se manchan?", "No. La porcelana E-max no absorbe pigmentos como el café o el vino, por eso conserva su color."),
    ("¿Las carillas pudren los dientes?", "No. Lo que daña un diente es la caries por mala higiene debajo o alrededor de la carilla. Con higiene diaria y controles, el diente se mantiene sano."),
    ("¿Cuándo no se pueden poner carillas?", "Cuando hay caries o enfermedad de encías sin tratar, o un bruxismo fuerte sin control (cuando hay bruxismo fuerte, la doctora suele usar zirconio). La doctora lo revisa en la valoración y, si hace falta, lo trata antes."),
]
PAGES.append(dict(path=P_EMAX, lang="es", alt="/en/emax-veneers-colombia/", crumb="Carillas de porcelana E-max", parents=[TRAT], schema_type="MedicalWebPage",
    title="Carillas de porcelana E-max en Medellín: precio y duración",
    desc="Carillas E-max sin desgaste en Medellín: USD 380 por diente, 20 carillas por USD 5.900 y duran de 10 a 20 años. Ventajas, desventajas y casos reales.",
    h1="Carillas de porcelana E-max",
    lead=("Las carillas E-max son láminas ultradelgadas de porcelana de disilicato de litio que cubren el diente completo para cambiar su forma, tamaño y color; es lo que muchos llaman diseño de sonrisa en cerámica o lentes cerámicos. Las fabrica un laboratorio con equipos CNC a partir de un escáner 3D de tu boca. "
          "Con la Dra. Catalina Beltrán en Medellín se colocan sin desgaste dental y cuestan USD 380 por diente; la sonrisa completa de 20 carillas cuesta USD 5.900."),
    wa=wa("carillas E-max"), faqs=EMAX_FAQS, image="/img/carillas-emax-sin-desgaste-despues-caso-2.webp",
    body=f"""<section><h2>¿Qué son las carillas E-max?</h2>
<p>E-max es una marca de porcelana de disilicato de litio. Es resistente y deja pasar la luz de forma parecida al esmalte natural, por eso se ve real de cerca (<a href="{P_NAT}">así se logra un diseño de sonrisa natural</a>). Cada carilla se fabrica a la medida según el diseño digital de tu sonrisa.</p></section>
<section><h2>¿Diseño de sonrisa en cerámica, lentes cerámicos y carillas E-max son lo mismo?</h2>
<p>Casi siempre sí. Un diseño de sonrisa en cerámica se hace con carillas de porcelana, y la Dra. Catalina usa porcelana E-max de disilicato de litio, fabricada con CAD-CAM. “Lentes cerámicos” o “lentes de contacto dental” es como se les dice a esas carillas cuando son muy delgadas.</p>
<table><thead><tr><th>Cómo lo buscas</th><th>Qué es</th></tr></thead><tbody>
<tr><td>Diseño de sonrisa en cerámica</td><td>Diseño de sonrisa hecho con carillas de porcelana</td></tr>
<tr><td>Lentes cerámicos o lentes de contacto dental</td><td>Carillas de porcelana muy delgadas, que suelen ir sin desgaste</td></tr>
<tr><td>Carillas de disilicato de litio</td><td>El material de las carillas E-max</td></tr></tbody></table>
<p>La diferencia real está en el material y en si se desgasta o no el diente. La Dra. Catalina las coloca <a href="{P_SD}">sin desgaste</a>. Si lo que comparas es cerámica contra resina, revisa las <a href="{P_RES}">carillas de resina</a>.</p></section>
<section><h2>Resultados con carillas E-max</h2>
<p>Este es un caso real de la Dra. Catalina: 6 carillas superiores de porcelana E-max colocadas sin desgaste dental, en su consultorio de El Poblado, Medellín, a un paciente que viajó desde Francia. Arriba, la sonrisa de frente; abajo, el mismo paciente de perfil.</p>
{ba("caso2")}{ba("caso2b")}<p><a href="{P_BA}">Ver más casos de antes y después</a></p></section>
<section><h2>¿Cuánto cuestan las carillas E-max en Medellín?</h2>
<p>Las carillas E-max cuestan USD 380 por diente con la Dra. Catalina Beltrán en Medellín. Diez carillas para la sonrisa superior cuestan USD 3.800 y la sonrisa completa de 20 carillas, USD 5.900, es decir, USD 295 por diente. Si vives en Colombia, pide tu precio en pesos por WhatsApp. <a href="{P_PRICE}">Ver qué incluye y la comparación con Estados Unidos</a>.</p></section>
<section><h2>¿Para quién son las carillas E-max?</h2>
<p>Las carillas E-max son para quien quiere un cambio completo y duradero: dientes manchados que no mejoran con blanqueamiento, desgastados, con espacios, de formas irregulares o pequeños. También para quien tiene carillas viejas de resina y quiere pasar a porcelana.</p></section>
<section><h2>¿Carillas E-max o de zirconio?</h2>
<p>Con la Dra. Catalina Beltrán, las carillas E-max son la opción para la mayoría: sirven en cerca del 90 % de los pacientes que tienen una mordida normal, incluidos quienes ya tuvieron un diseño de sonrisa previo en resina. El zirconio lo usa sobre todo cuando el paciente tiene bruxismo fuerte, es decir, aprieta o rechina mucho los dientes.</p>
<table><thead><tr><th>Material</th><th>Cuándo lo usa la Dra. Catalina</th></tr></thead><tbody>
<tr><td>Porcelana E-max</td><td>La mayoría de los casos: mordida normal, también si ya tuviste carillas de resina</td></tr>
<tr><td>Zirconio</td><td>Sobre todo con bruxismo fuerte</td></tr></tbody></table>
<p>La doctora define el material en la valoración, según tu mordida y tus hábitos.</p></section>
<section><h2>¿Cuánto duran las carillas E-max?</h2>
<p>Las carillas de porcelana E-max duran entre 10 y 20 años, e incluso más con un mantenimiento adecuado: higiene diaria, controles, no morder objetos duros y usar placa nocturna si aprietas los dientes. Son la opción más duradera del diseño de sonrisa.</p></section>
<section><h2>¿Se pueden quitar las carillas E-max?</h2>
<p>Sí. Las carillas de cerámica, como las E-max, se retiran con láser, y las de resina, con láser o de forma convencional con la pieza de mano. Además, la Dra. Catalina las coloca <a href="{P_SD}">sin desgaste</a>, es decir, sin tallar el diente.</p></section>
<section><h2>Ventajas y desventajas de las carillas E-max</h2>
<p>La principal ventaja de las carillas E-max es que conservan su color y duran más que la resina; la principal desventaja es que cuestan más.</p>
<table><thead><tr><th>Ventajas</th><th>Desventajas</th></tr></thead><tbody>
<tr><td>Conservan su color</td><td>Cuestan más que la resina</td></tr><tr><td>Aspecto natural de cerca</td><td>Se fabrican en laboratorio: no se hacen en una sola cita</td></tr>
<tr><td>Más duraderas que la resina</td><td>Si una se fractura, se reemplaza la pieza</td></tr><tr><td>Sin desgaste dental</td><td>Necesitan higiene y controles como cualquier diente</td></tr></tbody></table></section>
<section><h2>¿Cuánto tiempo toma el tratamiento con carillas E-max?</h2>
<p>Si vives fuera de Colombia, las carillas E-max se hacen en un solo viaje de mínimo 4 días a Medellín, en el <a href="{P_MED}">consultorio de El Poblado</a>. Antes de viajar ya tienes la valoración, el diseño y el precio cerrado. <a href="{P_INT}">Ver cómo funciona el viaje</a>.</p></section>
<section><h2>¿Cómo se cuidan las carillas E-max?</h2><p>Las carillas E-max se cuidan con higiene diaria y controles, como los dientes naturales:</p><ul><li>Cepillado y seda dental todos los días.</li><li>Controles con la doctora (el primero, por videollamada).</li><li>No morder objetos duros ni abrir paquetes con los dientes.</li><li>Placa nocturna si aprietas o rechinas los dientes.</li></ul></section>
<section><h2>¿Qué alternativas hay?</h2><p>Si buscas menor inversión, las <a href="{P_RES}">carillas de resina</a> cuestan USD 145 por diente. Si solo quieres mejorar los bordes de tus dientes, el <a href="{P_MICRO}">microdiseño</a> es la opción de menor inversión; para aclarar el color, revisa el <a href="{P_BLANQ}">blanqueamiento dental</a>.</p></section>""",
    related=[("Carillas de resina", P_RES), ("Antes y después", P_BA), ("Precios", P_PRICE)]))

# ---------------- RESINA ----------------
RES_FAQS = [
    ("¿Las carillas de resina se manchan?", "Pueden pigmentarse con los años, sobre todo con bebidas oscuras como el café o el vino. Un pulido en el control ayuda a mantener el brillo."),
    ("¿Se pueden cambiar después a porcelana?", "Sí. Muchas personas empiezan con resina y luego pasan a porcelana E-max. La doctora te dice cuándo conviene."),
    ("¿Las carillas de resina dañan los dientes?", "No. Se colocan sin desgaste, así que tu diente se conserva debajo. Lo que puede dañarlo es la caries por mala higiene alrededor de la carilla; con higiene diaria y controles, el diente se mantiene sano."),
]
PAGES.append(dict(path=P_RES, lang="es", alt="/en/composite-veneers-colombia/", crumb="Carillas de resina", updated="2026-12-26", og="/img/og-diseno-de-sonrisa-en-resina-caso-3.jpg", og_alt="Sonrisa después del diseño de sonrisa en resina en 12 dientes con la Dra. Catalina Beltrán en Medellín", image_obj=("/img/diseno-de-sonrisa-en-resina-despues-caso-3-910.webp", 910, 556, "Diseño de sonrisa en resina en 12 dientes de un paciente de Estados Unidos, hecho por la Dra. Catalina Beltrán en Medellín"), parents=[TRAT], schema_type="MedicalWebPage",
    title="Carillas de resina: precio, duración y desventajas",
    desc="Carillas y diseño de sonrisa en resina en Medellín: USD 145 por diente, sin desgaste, de 5 a 7 años. Resina o porcelana E-max: cuál elegir según tu caso.",
    h1="Carillas de resina",
    lead=("Las carillas de resina, con las que se hace el diseño de sonrisa en resina, son láminas ultradelgadas del color del diente que cubren cada pieza completa para cambiar su forma, tamaño y color. Las fabrica un laboratorio con equipos CNC a partir de un escáner 3D de tu boca. "
          f"Con la Dra. Catalina Beltrán en <a href='{P_MED}'>Medellín</a> cuestan USD 145 por diente, sin desgaste dental, y son la opción de menor inversión para hacer un diseño de sonrisa completo."),
    wa=wa("carillas de resina"), faqs=RES_FAQS,
    body=f"""<section><h2>Un caso real en resina</h2><p>Este paciente viajó desde Estados Unidos para su diseño de sonrisa en resina con la Dra. Catalina Beltrán: 12 dientes, 6 superiores y 6 inferiores.</p>{ba_slider("caso3")}<p><a href="{P_BA}">Ver todos los casos de antes y después</a></p></section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa en resina?</h2>
<p>El diseño de sonrisa en resina cuesta USD 145 por diente con la Dra. Catalina Beltrán en Medellín: 6 carillas son USD 870 y 10 son USD 1.450. El total depende de cuántos dientes necesitas; la doctora te lo confirma gratis por WhatsApp. Si vives en Colombia, pide tu precio en pesos. <a href="{P_PRICE}">Ver todos los precios</a>.</p></section>
<section><h2>¿Qué es mejor, resina o porcelana?</h2>
<p>La porcelana E-max dura más (entre 10 y 20 años, e incluso más con buen mantenimiento) y conserva su color; la resina cuesta menos de la mitad y se puede retocar. Si buscas el resultado más duradero, conviene porcelana; si quieres un cambio completo con menor inversión, o probar un diseño, conviene resina.</p>
<table><thead><tr><th></th><th>Resina</th><th><a href="{P_EMAX}">Porcelana E-max</a></th></tr></thead><tbody>
<tr><td>Precio por diente</td><td>USD 145</td><td>USD 380</td></tr><tr><td>Color con los años</td><td>Puede pigmentarse</td><td>Lo conserva</td></tr>
<tr><td>Duración</td><td>De 5 a 7 años en promedio, hasta 10 con mantenimiento</td><td>Entre 10 y 20 años, o más</td></tr><tr><td>Si se daña</td><td>Se puede retocar</td><td>Se reemplaza la pieza</td></tr>
<tr><td>Aspecto de cerca</td><td>Estético; con los años puede perder brillo y pigmentarse</td><td>Deja pasar la luz de forma parecida al esmalte</td></tr>
<tr><td>Desgaste dental</td><td>Ninguno</td><td>Ninguno</td></tr></tbody></table>
<p>Con la Dra. Catalina, las dos se colocan <a href="{P_SD}">sin desgaste dental</a>, así que la elección no depende de cuánto diente se conserva sino de la duración, el color y la inversión.</p></section>
<section><h2>¿Resina o porcelana: cuál elegir según tu caso?</h2>
<p>Elige porcelana E-max si lo que más te importa es la duración y que el color no cambie, por ejemplo si tomas café o vino a diario. Elige resina si quieres un diseño de sonrisa completo con menor inversión, o probar un diseño antes de pasar a porcelana. Si solo quieres mejorar los bordes de tus dientes, basta un microdiseño.</p>
<ul><li><strong>Porcelana E-max (USD 380 por diente):</strong> dura de 10 a 20 años o más y conserva su color.</li>
<li><strong>Resina (USD 145 por diente):</strong> cuesta menos de la mitad, se puede retocar y se puede cambiar después a porcelana.</li>
<li><strong><a href="{P_MICRO}">Microdiseño</a> (en promedio USD 40 por diente):</strong> solo trabaja los bordes de los dientes y se hace en una cita.</li></ul>
<p>La doctora te recomienda el material en la valoración gratis por WhatsApp, después de ver 3 fotos de tu sonrisa.</p></section>
<section><h2>¿Cuáles son las ventajas y desventajas del diseño de sonrisa en resina?</h2>
<p>Las ventajas de la resina son que cuesta menos de la mitad que la porcelana, se coloca sin desgaste y se puede retocar. Sus desventajas son que dura menos, es menos resistente y puede pigmentarse con bebidas oscuras, por lo que necesita pulidos en los controles.</p>
<table><thead><tr><th>Ventajas</th><th>Desventajas</th></tr></thead><tbody>
<tr><td>Menor inversión: USD 145 por diente</td><td>Dura menos: de 5 a 7 años, hasta 10 con mantenimiento</td></tr>
<tr><td>Se coloca sin desgaste dental</td><td>Es menos resistente que la porcelana</td></tr>
<tr><td>Si se daña, se puede retocar</td><td>Se pigmenta como el diente natural, con café o vino</td></tr>
<tr><td>Se puede retirar con láser o con pieza de mano, y pasar después a porcelana</td><td>Necesita pulidos en los controles</td></tr></tbody></table>
<p>Si para ti pesa más la duración que el precio, revisa las <a href="{P_EMAX}">carillas de porcelana E-max</a>.</p></section>
<section><h2>¿Cómo quedan los dientes si se quitan las carillas de resina?</h2>
<p>Quedan como estaban antes del tratamiento, porque la Dra. Catalina coloca las carillas de resina sin desgastar tus dientes: el diente natural se conserva debajo. Las carillas de resina se pueden retirar con láser o con pieza de mano, y después puedes dejar tus dientes así o pasar a carillas de porcelana E-max.</p></section>
<section><h2>¿Cuánto dura un diseño de sonrisa en resina?</h2>
<p>Un diseño de sonrisa en resina dura en promedio de 5 a 7 años y, con un buen mantenimiento, puede llegar hasta los 10 años. Dura menos que la porcelana y con los años puede necesitar pulido o retoques. La duración depende sobre todo de la higiene, los controles y hábitos como el café o el cigarrillo. La doctora te dice qué esperar en tu caso.</p></section>
<section><h2>¿Para quién es el diseño de sonrisa en resina?</h2><p>El diseño de sonrisa en resina es para quien quiere un cambio completo con menor inversión, o quiere probar un diseño antes de pasar a porcelana. Si solo quieres mejorar los bordes de tus dientes, el <a href="{P_MICRO}">microdiseño</a> cuesta menos porque no cubre el diente completo.</p></section>
<section><h2>¿Cómo se cuidan las carillas de resina?</h2><p>Las carillas de resina se cuidan con higiene diaria, controles y pulidos cuando la doctora los indique:</p><ul><li>Cepillado y seda dental todos los días.</li><li>Pulido en los controles.</li><li>Moderar café, vino y cigarrillo.</li><li>No morder objetos duros.</li></ul></section>""",
    related=[("Carillas de porcelana E-max", P_EMAX), ("Guía de diseño de sonrisa", T), ("Precios", P_PRICE)]))

# ---------------- MICRODISEÑO ----------------
MICRO_FAQS = [
    ("¿Se puede hacer el microdiseño en porcelana?", "No. El microdiseño solo se hace en resina de alta estética, porque la doctora lo hace a mano directamente sobre tus dientes. Las carillas, en cambio, las fabrica un laboratorio."),
    ("¿Quién no es candidato para un microdiseño?", "Las personas con dientes muy desalineados. Las manchas, en cambio, se pueden corregir. La doctora te dice si eres candidato al ver 3 fotos de tu sonrisa."),
]
PAGES.append(dict(path=P_MICRO, lang="es", crumb="Microdiseño de sonrisa", updated="2026-12-21", parents=[TRAT], schema_type="MedicalWebPage",
    title="Micro diseño de sonrisa: qué es, precio y cuánto dura",
    desc="Microdiseño de sonrisa en Medellín: resina en los bordes, sin desgaste y en 1 cita. En promedio USD 40 por diente y dura hasta 3 años. Valoración gratis.",
    h1="Microdiseño de sonrisa en Medellín",
    lead=("El microdiseño de sonrisa (también llamado micro diseño o mini diseño de sonrisa) mejora solo los bordes de tus dientes con resina de alta estética, sin cubrir el diente completo y sin ningún tipo de desgaste. "
          "Se tratan como mínimo los 6 dientes de arriba y los 6 de abajo que se ven al sonreír, y se hace en una sola cita. "
          "Con la Dra. Catalina Beltrán en Medellín es más rápido y de menor inversión que las carillas."),
    wa=wa("microdiseño de sonrisa"), faqs=MICRO_FAQS,
    body=f"""<section><h2>¿Qué es el microdiseño de sonrisa?</h2>
<p>El microdiseño de sonrisa es un tratamiento en el que la doctora agrega resina de alta estética solo en los bordes de cada diente, a mano y directamente en el consultorio. A diferencia de las carillas, no cubre el diente completo. Con la resina se logran <a href="{P_NAT}">texturas muy naturales</a> y, si lo deseas, un borde translúcido como el de un diente natural.</p></section>
<section><h2>¿Mini diseño, semi diseño y micro diseño de sonrisa son lo mismo?</h2>
<p>Son nombres que se usan para buscar un tratamiento más sencillo que el diseño de sonrisa completo. En el consultorio de la Dra. Catalina, esa opción es el microdiseño: resina de alta estética en los bordes de mínimo 12 dientes, sin desgaste y en una sola cita, por un promedio de USD 40 por diente.</p>
<p>Si lo que quieres es cambiar por completo la forma, el tamaño y el color de tus dientes, lo que buscas es un diseño de sonrisa con <a href="{P_RES}">carillas de resina</a> o de <a href="{P_EMAX}">porcelana E-max</a>.</p></section>
<section><h2>¿Qué incluye un microdiseño de sonrisa?</h2>
<p>Un microdiseño incluye como mínimo 6 dientes arriba y 6 abajo, que son los que se ven cuando sonríes, trabajados con resina de alta estética en una sola cita. Antes, la valoración es gratis: envías 3 fotos de tu sonrisa por WhatsApp y la doctora te dice si eres candidato y cuántos dientes conviene incluir.</p>
<p>Si tu sonrisa es más amplia y muestra más dientes, la doctora puede incluir algunos más.</p></section>
<section><h2>¿El microdiseño desgasta los dientes?</h2>
<p>No. El microdiseño no requiere ningún tipo de desgaste: la resina se agrega sobre tus dientes naturales, que se conservan. Es el mismo principio que sigue la Dra. Catalina en sus <a href="{P_SD}">carillas sin desgaste dental</a>.</p></section>
<section><h2>¿Cuánto tiempo toma el microdiseño?</h2>
<p>El microdiseño se hace en una sola cita, en el <a href="{P_MED}">consultorio de El Poblado, Medellín</a>. Por eso puedes hacértelo en un viaje corto: si vienes de otro país, escríbele por WhatsApp para organizar la cita dentro de tu viaje. <a href="{P_INT}">Ver cómo funciona para pacientes internacionales</a>.</p></section>
<section><h2>¿Cuál es la diferencia entre microdiseño y diseño de sonrisa con carillas?</h2>
<p>El diseño de sonrisa con carillas cubre el diente completo y puede cambiar su forma, tamaño y color; el microdiseño solo trabaja los bordes. Las carillas las fabrica un laboratorio con equipos CNC a partir de un escáner 3D de tu boca; el microdiseño lo hace la doctora a mano, por eso es más rápido y de menor inversión.</p>
<table><thead><tr><th></th><th>Microdiseño</th><th><a href="{P_RES}">Resina</a></th><th><a href="{P_EMAX}">E-max</a></th></tr></thead><tbody>
<tr><td>Qué cubre</td><td>Solo los bordes de cada diente</td><td>El diente completo</td><td>El diente completo</td></tr>
<tr><td>Cómo se hace</td><td>A mano, por la doctora</td><td>En laboratorio, con escáner 3D</td><td>En laboratorio, con escáner 3D</td></tr>
<tr><td>Material</td><td>Resina de alta estética</td><td>Resina</td><td>Disilicato de litio</td></tr>
<tr><td>Manchas</td><td>Puede pigmentarse con bebidas oscuras, como el diente natural</td><td>Puede pigmentarse, como el diente natural</td><td>No se mancha</td></tr>
<tr><td>Precio</td><td>En promedio USD 40 por diente; te lo confirma la doctora</td><td>USD 145 por diente</td><td>USD 380 por diente</td></tr>
</tbody></table>
<p>Ordenados de mayor a menor inversión: carillas de porcelana E-max, carillas de resina y microdiseño. Si quieres cambiar por completo la forma, el tamaño y el color de tus dientes, conviene una carilla; si solo quieres mejorar los bordes, el microdiseño puede ser suficiente.</p></section>
<section><h2>¿Quién puede hacerse un microdiseño?</h2>
<p>El microdiseño es para quien quiere mejorar los bordes, la forma y la textura de sus dientes sin cubrirlos por completo. No es una opción si los dientes están muy desalineados. Las manchas no son un impedimento, porque se pueden corregir. La doctora te dice si eres candidato después de ver 3 fotos de tu sonrisa por WhatsApp.</p></section>
<section><h2>¿Cuánto vale un microdiseño de sonrisa en Colombia?</h2>
<p>Con la Dra. Catalina, el microdiseño cuesta en promedio USD 40 por diente, menos que las carillas de resina (USD 145 por diente). Como se tratan mínimo 12 dientes, 6 arriba y 6 abajo, la referencia es desde unos USD 480; la doctora te confirma el precio exacto gratis por WhatsApp al ver 3 fotos de tu sonrisa. Si vives en Colombia, pide tu precio en pesos. <a href="{P_PRICE}">Ver todos los precios</a>.</p></section>
<section><h2>¿Cuánto dura un microdiseño?</h2>
<p>Un microdiseño dura aproximadamente hasta 3 años. Cuánto dura en tu caso depende de los cuidados y de tus hábitos de alimentación: al ser resina, las bebidas oscuras pueden pigmentarlo, como al diente natural. Si buscas un resultado más duradero, pregúntale a la doctora por las <a href="{P_EMAX}">carillas de porcelana E-max</a>.</p></section>
<section><h2>¿Cuáles son las desventajas del microdiseño de sonrisa?</h2>
<p>El microdiseño tiene tres desventajas: dura aproximadamente hasta 3 años, puede pigmentarse con bebidas oscuras porque es de resina, y solo mejora los bordes de los dientes, así que no cambia por completo su forma, tamaño o color. A cambio, no requiere ningún desgaste y es más rápido y de menor inversión que las carillas.</p>
<p>Si buscas un resultado que dure más y no se manche, las carillas E-max duran de 10 a 20 años o más.</p></section>
<section><h2>¿Quién hace el microdiseño?</h2>
<p>La Dra. Catalina Beltrán, odontóloga estética con 15 años de experiencia, hace personalmente cada microdiseño en su consultorio de El Poblado.</p>
{DOCTOR_ES}</section>""",
    related=[("Carillas de resina", P_RES), ("Guía de diseño de sonrisa", T), ("Precios", P_PRICE)]))

# ---------------- CARILLAS SIN DESGASTE ----------------
PAGES.append(dict(path=P_SD, lang="es", alt="/en/no-prep-veneers/", crumb="Carillas sin desgaste", updated="2026-12-09", parents=[TRAT], schema_type="MedicalWebPage",
    title="Carillas sin desgaste en Medellín: sin tallar ni anestesia",
    desc="Carillas sin desgaste en Medellín: no se talla el diente, no duelen ni necesitan anestesia. Porcelana E-max o resina, casos reales y valoración gratis.",
    h1="Carillas sin desgaste dental",
    lead=("Las carillas sin desgaste son carillas que se adhieren sobre tus dientes sin tallarlos: el esmalte se conserva. "
          "Con la Dra. Catalina Beltrán, en su consultorio de El Poblado, Medellín, no duelen, no necesitan anestesia y no tienen recuperación. "
          "Se hacen en porcelana E-max (USD 380 por diente) o en resina (USD 145 por diente)."),
    wa=wa("carillas sin desgaste"), image="/img/carillas-sin-desgaste-despues-caso-2.webp",
    body=f"""<section><h2>¿Qué son las carillas sin desgaste?</h2>
<p>Las carillas sin desgaste son láminas ultradelgadas de porcelana o de resina que se adhieren sobre la cara visible del diente sin tallarlo ni desgastarlo. En inglés se conocen como <i lang="en">no-prep veneers</i>. La Dra. Catalina Beltrán trabaja así: no talla, no desgasta ni afecta el tejido del diente, y tus dientes naturales se conservan debajo de la carilla.</p>
<p>Cambian la forma, el tamaño y el color de los dientes que se ven al sonreír, igual que cualquier <a href="{T}">diseño de sonrisa</a>.</p></section>
<section><h2>¿Las carillas sin desgaste duelen?</h2>
<p>No. Con la Dra. Catalina, las carillas sin desgaste no duelen, no necesitan anestesia y no tienen recuperación. No duelen porque el diente no se talla ni se desgasta; no necesitan anestesia porque el nervio no se toca; y no tienen recuperación porque ese mismo día sigues tu vida normal.</p>
<ul><li><b>Dolor:</b> no hay, porque no se talla el diente.</li><li><b>Anestesia:</b> no es necesaria, porque el nervio no se toca.</li><li><b>Recuperación:</b> no hay; ese día sigues tu vida normal.</li></ul></section>
<section><h2>¿Qué diferencia hay entre carillas con desgaste y sin desgaste?</h2>
<p>La diferencia está en qué le pasa a tu diente. En las carillas tradicionales se talla una capa del esmalte para hacerle espacio a la carilla; en las carillas sin desgaste el diente no se toca y la carilla se adhiere sobre él. Con la Dra. Catalina todas las carillas se colocan sin desgaste.</p>
<table><thead><tr><th></th><th>Carillas tradicionales</th><th>Carillas sin desgaste (Dra. Catalina)</th></tr></thead><tbody>
<tr><td>Qué pasa con el diente</td><td>Se talla una capa del esmalte</td><td>No se talla ni se desgasta</td></tr>
<tr><td>Tus dientes naturales</td><td>Pierden una capa de esmalte</td><td>Se conservan debajo de la carilla</td></tr>
<tr><td>Anestesia</td><td>Según el caso</td><td>No es necesaria</td></tr>
<tr><td>Recuperación</td><td>Según el caso</td><td>No tiene: sigues tu vida normal ese día</td></tr>
</tbody></table>
<p>Y si algún día quieres retirarlas, se pueden quitar: <a href="{P_EMAX}">así se retiran las carillas E-max y de resina</a>.</p></section>
<section><h2>¿Carillas sin desgaste en porcelana E-max o en resina?</h2>
<p>La Dra. Catalina hace carillas sin desgaste en los dos materiales. La porcelana E-max dura más y no se mancha; la resina cuesta menos. La doctora te recomienda el material en la valoración, según tu mordida, tus hábitos y lo que buscas.</p>
<table><thead><tr><th></th><th><a href="{P_EMAX}">Porcelana E-max</a></th><th><a href="{P_RES}">Resina</a></th></tr></thead><tbody>
<tr><td>Sin desgaste</td><td>Sí</td><td>Sí</td></tr>
<tr><td>Duración</td><td>De 10 a 20 años o más con mantenimiento</td><td>De 5 a 7 años en promedio, hasta 10 con mantenimiento</td></tr>
<tr><td>Manchas</td><td>No se mancha</td><td>Puede pigmentarse, como el diente natural</td></tr>
<tr><td>Precio</td><td>USD 380 por diente</td><td>USD 145 por diente</td></tr>
</tbody></table>
<p>Si solo quieres mejorar los bordes de tus dientes, el <a href="{P_MICRO}">microdiseño de sonrisa</a> también se hace sin ningún tipo de desgaste.</p></section>
<section><h2>Caso real de carillas sin desgaste</h2>
<p>Un caso real de la Dra. Catalina: 6 carillas superiores de porcelana E-max colocadas sin desgaste dental en su consultorio de El Poblado, Medellín. El paciente viajó desde Francia.</p>
{ba_page("caso2", "carillas-sin-desgaste-antes-caso-2.webp", "carillas-sin-desgaste-despues-caso-2.webp",
 "Sonrisa antes de las carillas sin desgaste, caso real en Medellín",
 "La misma sonrisa con 6 carillas de porcelana E-max colocadas sin desgaste dental, El Poblado, Medellín",
 "Caso real de la Dra. Catalina Beltrán: 6 carillas superiores de porcelana E-max sin desgaste dental. El paciente viajó desde Francia.")}
<p><a href="{P_BA}">Ver más casos de antes y después</a></p></section>
<section><h2>¿Cuánto cuestan las carillas sin desgaste?</h2>
<p>Con la Dra. Catalina Beltrán, las carillas sin desgaste cuestan USD 380 por diente en porcelana E-max y USD 145 por diente en resina. Diez carillas E-max cuestan USD 3.800 y la sonrisa completa de 20 carillas E-max, USD 5.900. El precio se cierra antes de empezar. Si vives en Colombia, pide tu precio en pesos por WhatsApp. <a href="{P_PRICE}">Ver precios y qué incluyen</a>.</p></section>
<section><h2>¿Cómo es el proceso de las carillas sin desgaste?</h2>
<p>El proceso empieza por WhatsApp y termina con un control por videollamada:</p>
<ol><li>Envías 3 fotos de tu sonrisa por WhatsApp y recibes la valoración gratis.</li>
<li>La doctora hace el diseño digital de tu sonrisa y te da el precio cerrado.</li>
<li>En el <a href="{P_MED}">consultorio de El Poblado, Medellín</a>, se toma un escáner 3D de tu boca y el laboratorio fabrica las carillas a la medida.</li>
<li>La doctora coloca las carillas sobre tus dientes, sin tallarlos.</li>
<li>El primer control es por videollamada.</li></ol>
<p>Si vives fuera de Colombia, <a href="{P_INT}">así se organiza el viaje</a>.</p></section>
<section><h2>¿Quién coloca las carillas sin desgaste?</h2>
<p>La Dra. Catalina Beltrán, odontóloga estética con 15 años de experiencia, coloca personalmente cada carilla en su consultorio de El Poblado y atiende en español e inglés.</p>
{DOCTOR_ES}</section>""",
    related=[("Carillas de porcelana E-max", P_EMAX), ("Carillas de resina", P_RES), ("Antes y después", P_BA)]))

# ---------------- DISEÑO DE SONRISA NATURAL ----------------
NAT_FAQS = [
    ("¿Puedo pedir un tono más blanco y que se siga viendo natural?", "Sí. Se puede escoger un tono más claro y que la sonrisa se siga viendo estética y muy natural."),
    ("¿La valoración tiene costo?", "No. La valoración es gratis por WhatsApp: envías 3 fotos de tu sonrisa y la Dra. Catalina te dice qué opción te conviene y el precio de tu caso."),
]
PAGES.append(dict(path=P_NAT, lang="es", crumb="Diseño de sonrisa natural", updated="2026-12-16", parents=[TRAT], schema_type="MedicalWebPage",
    title="Diseño de sonrisa natural: cómo se logra y cuánto cuesta",
    desc="Diseño de sonrisa natural en Medellín: planeado según tu cara, sin desgaste dental, en porcelana E-max o resina. Casos reales, precios y valoración gratis.",
    h1="Diseño de sonrisa natural",
    lead=("Un diseño de sonrisa natural es el que se planea según tu cara, tu tono de piel y tu mordida, para que el resultado se vea tuyo y no exagerado. "
          "La Dra. Catalina Beltrán lo hace en su consultorio de El Poblado, Medellín, con carillas sin desgaste en porcelana E-max (USD 380 por diente) o en resina (USD 145 por diente)."),
    wa=wa("sonrisa natural"), faqs=NAT_FAQS, image="/img/carillas-emax-20-dientes-despues-caso-5.webp",
    body=f"""<section><h2>¿Qué es un diseño de sonrisa natural?</h2>
<p>Es un diseño de sonrisa que cambia la forma, el tamaño o el color de tus dientes sin que se note que son carillas. Se planea de forma digital según tu cara, tu tono de piel y tu mordida. Con la Dra. Catalina se hace sin desgastar tus dientes en la mayoría de los casos, en porcelana E-max o en resina, o con microdiseño si solo necesitas los bordes.</p></section>
<section><h2>¿Cómo se logra que una sonrisa se vea natural?</h2>
<p>Con un plan hecho a la medida y un material que imite al diente. Estos son los pasos que sigue la Dra. Catalina para que el resultado se vea natural:</p>
<ol><li><strong>Diseño digital según tu cara:</strong> la sonrisa se planea con tu cara, tu tono de piel y tu mordida, no con un modelo igual para todos.</li>
<li><strong>Carillas a la medida:</strong> se toma un escáner 3D de tu boca y un laboratorio fabrica cada carilla con equipos CNC.</li>
<li><strong>Sin desgaste:</strong> las carillas se colocan <a href="{P_SD}">sin tallar tus dientes</a>, que se conservan debajo.</li>
<li><strong>Un tono a tu gusto:</strong> se puede escoger un tono más claro sin que la sonrisa pierda naturalidad.</li>
<li><strong>Un material que imite al diente:</strong> la porcelana E-max deja pasar la luz de forma parecida al esmalte; en el microdiseño, la resina de alta estética logra texturas muy naturales.</li></ol></section>
<section><h2>Resultados de diseño de sonrisa natural</h2>
<p>Estos son casos reales de la Dra. Catalina Beltrán en Medellín, publicados con autorización de los pacientes. Arriba, una sonrisa completa con 20 carillas de porcelana E-max; abajo, un diseño en resina en 12 dientes de un paciente que viajó desde Estados Unidos.</p>
{ba("caso5")}{ba("caso3")}<p><a href="{P_BA}">Ver todos los casos de antes y después</a></p></section>
<section><h2>¿Qué carillas se ven más naturales?</h2>
<p>La porcelana E-max deja pasar la luz de forma parecida al esmalte y no se mancha, por eso se ve real de cerca. La resina también logra un resultado estético, pero puede pigmentarse con el tiempo con bebidas oscuras. La doctora te recomienda el material en la valoración, según tu caso.</p>
<table><thead><tr><th>Opción</th><th>Qué cambia</th><th>Precio</th><th>Duración</th></tr></thead><tbody>
<tr><td><a href="{P_EMAX}">Porcelana E-max</a></td><td>Forma, tamaño y color</td><td>USD 380 por diente</td><td>10 a 20 años o más con mantenimiento</td></tr>
<tr><td><a href="{P_RES}">Resina</a></td><td>Forma, tamaño y color</td><td>USD 145 por diente</td><td>5 a 7 años; hasta 10 con mantenimiento</td></tr>
<tr><td><a href="{P_MICRO}">Microdiseño</a></td><td>Solo los bordes</td><td>En promedio USD 40 por diente</td><td>Hasta 3 años aprox.</td></tr></tbody></table></section>
<section><h2>¿Se puede hacer un diseño de sonrisa natural sin carillas?</h2>
<p>Sí, cuando tus dientes ya tienen buena forma. El <a href="{P_MICRO}">microdiseño</a> agrega resina de alta estética solo en los bordes, sin desgaste, con texturas naturales y borde translúcido si lo deseas. Si solo te molesta el color, el <a href="{P_BLANQ}">blanqueamiento dental</a> aclara tus dientes naturales sin cambiar su forma.</p></section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa natural en Colombia?</h2>
<p>Con la Dra. Catalina Beltrán, las carillas de porcelana E-max cuestan USD 380 por diente y las de resina, USD 145 por diente. La sonrisa completa de 20 carillas E-max cuesta USD 5.900. Si vives en Colombia, pide tu precio en pesos por WhatsApp. <a href="{P_PRICE}">Ver todos los precios y qué incluyen</a>.</p></section>
<section><h2>¿Cómo empiezo mi diseño de sonrisa natural?</h2>
<p>Empiezas con una valoración gratis por WhatsApp, sin viajar:</p>
<ol><li>Envías 3 fotos de tu sonrisa por WhatsApp.</li><li>La Dra. Catalina te dice qué opción te conviene y el precio de tu caso.</li><li>Si vives fuera de Colombia, planeas un solo viaje de mínimo 4 días a Medellín. <a href="{P_INT}">Ver cómo funciona el viaje</a>.</li></ol></section>
<section><h2>¿Quién hace tu diseño de sonrisa?</h2>
<p>La Dra. Catalina Beltrán, odontóloga estética con 15 años de experiencia, planea y hace personalmente cada diseño de sonrisa en su consultorio de El Poblado, Medellín.</p>
{DOCTOR_ES}</section>""",
    related=[("Carillas sin desgaste", P_SD), ("Antes y después", P_BA), ("Cómo elegir diseño de sonrisa", P_MEJOR)]))


# ---------------- NUEVA HOME (vista previa, noindex) ----------------
# Diseño interactivo de /borrador/ integrado al sitio: plantilla _src/tpl_inicio.html.
# Al lanzarla: path="/", quitar noindex, wa=wa("inicio"), og del inicio actual.
NH_FAQS = [
    ('¿Me van a tallar los dientes?', 'No. Las carillas de porcelana E-max y de resina van sobre tu diente, sin desgastarlo. Por eso no duelen ni necesitan anestesia.'),
    ('¿Cuánto cuesta?', 'Porcelana E-max USD 380 por diente, resina USD 145 por diente y sonrisa completa de 20 carillas de porcelana USD 5.900. Incluye valoración, diseño digital, limpieza previa y control por videollamada. El precio exacto lo confirma la doctora tras ver tus fotos.'),
    ('¿Cuánto duran las carillas?', 'La porcelana E-max dura entre 10 y 20 años, o más con buen mantenimiento, y conserva su color. La resina dura de 5 a 7 años en promedio y hasta 10 con mantenimiento.'),
    ('¿Necesito radiografías para la valoración?', 'Casi nunca. Escribes por WhatsApp, cuentas qué te gustaría cambiar y envías 3 fotos con tu celular; solo en casos muy puntuales la doctora pide una radiografía. La respuesta llega el mismo día.'),
    ('Vivo fuera de Colombia, ¿cómo funciona?', 'La valoración es por WhatsApp y el tratamiento se hace en un solo viaje de mínimo 4 días al consultorio de El Poblado, Medellín. El control posterior es por videollamada.'),
    ('¿Atienden en inglés?', 'Sí. La doctora atiende en español e inglés, por WhatsApp y en el consultorio.'),
    ('¿Puedo ver cómo quedaría antes de empezar?', 'Sí. Con el escáner 3D y el diseño digital ves cómo quedaría tu sonrisa y escogen juntos forma, tamaño y tono antes de tocar un diente.'),
    ('¿Se va a ver natural?', 'Esa es la meta: que nadie note las carillas, que solo noten que sonríes más. El diseño parte de las proporciones de tu cara.'),
    ('¿Cómo empiezo?', 'Escribe por WhatsApp al +57 320 311 8517 con 3 fotos de tu sonrisa. La valoración es gratis y sin compromiso.'),
]
PAGES.append(dict(path="/nueva-home/", lang="es", byline=False, noindex=True, tpl="tpl_inicio.html", canon="/",
    title="Vista previa · Dra. Catalina Beltrán | Odontóloga estética en Medellín",
    desc="Odontóloga estética en El Poblado, Medellín. Carillas sin desgaste en porcelana E-max y resina, con precio cerrado. 15 años de experiencia, 5,0 en Google.",
    h1="Dra. Catalina Beltrán, odontóloga estética en Medellín", body="", faqs=NH_FAQS, wa=wa("inicio nuevo")))

# ---------------- BLANQUEAMIENTO (BORRADOR) ----------------
BLANQ_FAQS = [
    ("¿El blanqueamiento funciona sobre carillas o coronas?", "No. El blanqueamiento solo aclara dientes naturales libres de otros materiales; no cambia el color de coronas, carillas, lentes ni otras restauraciones."),
    ("¿Puedo blanquearme los dientes en casa sin supervisión?", "No es recomendable. Usado de forma inadecuada, el producto puede causar hipersensibilidad y dañar el esmalte; por eso la Dra. Catalina hace una valoración previa y acompaña el proceso antes, durante y después."),
    ("¿Sirve para manchas por medicamentos o de origen genético?", "No. El blanqueamiento no tiene efecto en manchas de origen genético ni en las causadas por medicamentos."),
]
PAGES.append(dict(path=P_BLANQ, lang="es", alt="/en/teeth-whitening-medellin/", crumb="Blanqueamiento dental", updated="2026-12-22", parents=[TRAT], schema_type="MedicalWebPage",
    title="Blanqueamiento dental en Medellín: precio COP 650.000",
    desc="¿Cuánto vale un blanqueamiento dental en Medellín? COP 650.000 con limpieza y 2 sesiones el mismo día. Valoración gratis por WhatsApp. Qué incluye.",
    h1="Blanqueamiento dental en Medellín",
    lead=("El blanqueamiento dental en consultorio, o aclaramiento dental, aclara el color de tus dientes naturales con supervisión profesional. "
          "El resultado depende del color de base: en los dientes amarillos es muy probable un resultado excelente, en los marrones el cambio es menor y los grisáceos rara vez mejoran. "
          "Con la Dra. Catalina Beltrán en El Poblado, Medellín, se hace en 2 sesiones el mismo día, incluye limpieza y cuesta COP 650.000."),
    wa=wa("blanqueamiento dental"), faqs=BLANQ_FAQS,
    body=f"""<section><h2>¿Qué es el blanqueamiento dental en consultorio?</h2>
<p>Es un tratamiento que rompe las manchas del diente en fragmentos más pequeños, de modo que el color se ve más claro. La Dra. Catalina lo llama aclaramiento dental. Se hace con diagnóstico previo y con acompañamiento antes, durante y después.</p>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/bUBDaLC4lJk?rel=0" title="Blanqueamiento dental en consultorio con la Dra. Catalina Beltrán" width="560" height="315" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div></section>
<section><h2>¿Cuánto cuesta un blanqueamiento dental en Medellín?</h2>
<p>El blanqueamiento dental en consultorio con la Dra. Catalina Beltrán cuesta COP 650.000 en diciembre de 2026. Ese valor incluye la limpieza dental previa y las 2 sesiones de aclaramiento, que se hacen el mismo día en El Poblado. La valoración inicial con 3 fotos por WhatsApp es gratis.</p>
<table><thead><tr><th>Concepto</th><th>Detalle</th></tr></thead><tbody>
<tr><td>Precio</td><td>COP 650.000</td></tr>
<tr><td>Incluye</td><td>Limpieza dental y 2 sesiones de aclaramiento</td></tr>
<tr><td>Tiempo</td><td>Una sola visita: las 2 sesiones se hacen el mismo día</td></tr>
<tr><td>Valoración previa</td><td>Gratis, con 3 fotos de tu sonrisa por WhatsApp</td></tr>
<tr><td>Formas de pago</td><td>Efectivo, transferencia o tarjeta</td></tr>
</tbody></table>
<p class="muted">Precio vigente en diciembre de 2026. Antes de agendar, la doctora revisa tus fotos y te dice si eres candidato y qué resultado puedes esperar según el color de tus dientes. <a href="{P_PRICE}">Ver los precios de carillas y diseño de sonrisa</a>.</p></section>
<section><h2>¿Por qué el precio del blanqueamiento cambia tanto de un consultorio a otro?</h2>
<p>El precio cambia porque cada consultorio incluye cosas distintas en el valor. Al comparar, revisa si el valor incluye la limpieza previa, cuántas sesiones son, si la valoración se cobra aparte y si el tratamiento se hace en el consultorio con supervisión profesional o en casa.</p>
<ul><li><strong>Limpieza:</strong> en algunos lugares se cobra aparte; aquí está incluida.</li>
<li><strong>Sesiones:</strong> un precio por una sola sesión no es comparable con uno que incluye dos.</li>
<li><strong>Valoración:</strong> aquí la primera revisión con fotos es gratis.</li>
<li><strong>Restauraciones visibles:</strong> el blanqueamiento no aclara coronas, carillas ni otras restauraciones, así que conviene revisarlas en la valoración.</li></ul></section>
<section><h2>¿Cuántos tonos se aclaran con un blanqueamiento?</h2>
<p>Depende del color de base de tus dientes. En los dientes amarillos es muy probable un resultado excelente; en los marrones el cambio es algo menos notorio, de uno a uno y medio tonos; y en los grisáceos es muy poco frecuente que mejoren.</p>
<table><thead><tr><th>Color de base</th><th>Qué esperar</th></tr></thead><tbody>
<tr><td>Amarillo</td><td>Es muy probable un resultado excelente</td></tr>
<tr><td>Marrón</td><td>Cambio algo menos notorio: de uno a uno y medio tonos</td></tr>
<tr><td>Gris</td><td>Es muy poco frecuente que mejore</td></tr>
<tr><td>Manchas genéticas o por medicamentos</td><td>El blanqueamiento no tiene efecto</td></tr>
</tbody></table></section>
<section><h2>¿Cómo es el procedimiento y cuánto tiempo toma?</h2>
<p>El blanqueamiento se hace en 2 sesiones el mismo día en el <a href="{P_CONT}">consultorio de El Poblado</a>, e incluye una limpieza dental. Antes, la doctora hace la valoración para confirmar que eres candidato y qué resultado puedes esperar según el color de tus dientes.</p></section>
<section><h2>¿Cuánto dura un blanqueamiento dental?</h2>
<p>El resultado de un blanqueamiento dura en promedio entre 1 y 3 años. No es un tratamiento permanente: cuánto se mantiene depende de tus hábitos.</p></section>
<section><h2>¿Quién puede hacerse un blanqueamiento dental?</h2>
<p>No todas las personas son candidatas, por eso siempre hay una valoración previa. El blanqueamiento solo funciona en dientes naturales libres de otros materiales: no aclara coronas, carillas, lentes ni restauraciones.</p></section>
<section><h2>¿El blanqueamiento da sensibilidad?</h2>
<p>Puede darla. El producto, usado de forma inadecuada, puede causar hipersensibilidad y dañar el esmalte; por eso se usan productos desensibilizantes antes, durante y después del tratamiento. En algunos casos la sensibilidad obliga a suspender el aclaramiento, aunque en ciertas situaciones se puede tratar.</p></section>
<section><h2>¿Qué cuidados hay después del blanqueamiento?</h2>
<ul><li>No tomar bebidas oscuras.</li>
<li>Evitar alimentos que te causen sensibilidad justo después del procedimiento.</li>
<li>Seguir usando el desensibilizante que te indique la doctora.</li>
<li>No hacer ningún blanqueamiento por tu cuenta sin supervisión profesional.</li></ul></section>
<section><h2>¿Blanqueamiento o carillas?</h2>
<p>El blanqueamiento aclara el color pero no cambia la forma ni el tamaño de los dientes. Si además quieres cambiar la forma, conviene un diseño de sonrisa con <a href="{P_RES}">carillas de resina</a> o <a href="{P_EMAX}">carillas de porcelana E-max</a>; y si vas a hacerte carillas, conviene blanquear antes para elegir el tono final. <a href="{T}">Compara todas las opciones en la guía de diseño de sonrisa</a>.</p></section>
<section><h2>¿Quién hace el blanqueamiento?</h2>
<p>La Dra. Catalina Beltrán, odontóloga estética, en su consultorio de El Poblado, Medellín.</p>
{DOCTOR_ES}</section>""",
    related=[("Guía de diseño de sonrisa", T), ("Carillas de resina", P_RES), ("Precios", P_PRICE)]))

# ---------------- PRECIOS ----------------
PRICE_FAQS = [
    ("¿Cuánto vale un diseño de sonrisa en dólares?", "Una sonrisa superior de 10 carillas de porcelana E-max cuesta USD 3.800 y la sonrisa completa de 20 carillas, USD 5.900, que equivale a USD 295 por diente."),
    ("¿Puedo pagar en pesos colombianos?", "Sí. La doctora te confirma el valor en pesos por WhatsApp. Puedes pagar en efectivo, por transferencia bancaria o con tarjeta."),
]
PAGES.append(dict(path=P_PRICE, lang="es", alt="/en/cost-of-veneers-colombia/", crumb="Precios", schema_type="WebPage",
    title="¿Cuánto cuesta un diseño de sonrisa en Colombia? Precio 2027",
    desc="Precios reales de diseño de sonrisa en Colombia: porcelana E-max USD 380, resina USD 145, 20 carillas USD 5.900. Qué incluye y comparación con EE. UU.",
    h1="¿Cuánto cuesta un diseño de sonrisa en Colombia?",
    lead=("Con la Dra. Catalina Beltrán, en Medellín, una sonrisa completa de 20 carillas de porcelana E-max cuesta USD 5.900, es decir, USD 295 por diente. "
          "La carilla de porcelana suelta cuesta USD 380 y la de resina USD 145. El precio es cerrado y lo sabes antes de empezar."),
    wa=wa("precios"), faqs=PRICE_FAQS,
    body=f"""<section><h2>Precios de referencia 2027</h2><p>Hoy, con la Dra. Catalina Beltrán en Medellín, la carilla de porcelana E-max cuesta USD 380 por diente, la de resina USD 145 y la sonrisa completa de 20 carillas de porcelana USD 5.900.</p>{PRICE_TABLE_ES}
<p class="muted">Precios vigentes en diciembre de 2026. Tu precio exacto depende de cuántos dientes necesitas: la doctora te lo confirma gratis por WhatsApp.</p>
<p>Otros tratamientos: el <a href="{P_BLANQ}">blanqueamiento dental</a> cuesta COP 650.000 con limpieza incluida, y el <a href="{P_MICRO}">microdiseño de sonrisa</a> cuesta en promedio USD 40 por diente; el precio exacto lo confirma la doctora en cada caso.</p></section>
<section><h2>¿Qué incluye el precio?</h2><p>El precio incluye la valoración y el diseño digital, las carillas sin desgaste dental, la limpieza previa y el control por videollamada. No incluye vuelos ni hotel.</p>{INCLUDES_ES}<p>Si vives fuera de Colombia, <a href="{P_INT}">así funciona el viaje</a>.</p></section>
<section><h2>¿Qué resultado obtienes por ese precio?</h2>
<p>Este es un caso real de 6 carillas superiores de porcelana E-max de la Dra. Catalina, del tipo de tratamiento que se cotiza con precio cerrado en dólares. El precio exacto de tu caso depende de cuántos dientes necesitas.</p>
{ba_page("caso2", "precio-carillas-emax-colombia-antes.webp", "precio-carillas-emax-colombia-despues.webp",
 "Sonrisa antes de carillas de porcelana E-max cotizadas con precio cerrado", "Resultado de carillas de porcelana E-max sin desgaste con precio cerrado en dólares, Medellín, Colombia",
 "Resultado real de carillas E-max sin desgaste en Medellín, con precio cerrado antes de empezar.")}</section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa de 6, 8 o 10 dientes?</h2>
<p>Con la Dra. Catalina Beltrán en Medellín, el diseño de sonrisa se cobra por diente: USD 145 en <a href="{P_RES}">carillas de resina</a> y USD 380 en porcelana E-max. Con 6 dientes son USD 870 en resina o USD 2.280 en porcelana; con 10, USD 1.450 o USD 3.800. El número exacto lo define ella al ver tus fotos.</p>
<table><thead><tr><th>Dientes</th><th>Resina (USD 145 por diente)</th><th>Porcelana E-max (USD 380 por diente)</th></tr></thead><tbody>
<tr><td>6</td><td>USD 870</td><td>USD 2.280</td></tr>
<tr><td>8</td><td>USD 1.160</td><td>USD 3.040</td></tr>
<tr><td>10</td><td>USD 1.450</td><td>USD 3.800</td></tr></tbody></table>
<p class="muted">Cálculo con los precios por diente vigentes en diciembre de 2026. La sonrisa completa de 20 carillas de porcelana tiene precio especial: USD 5.900.</p></section>
<section><h2>¿Resina o porcelana: cuál rinde más por cada año de duración?</h2>
<p>Por cada año de duración, la resina y la porcelana quedan en rangos parecidos: la resina, de USD 14,50 a 29 por año; la porcelana E-max, de USD 19 a 38. La resina (USD 145) dura de 5 a 7 años en promedio, hasta 10 con mantenimiento; la porcelana (USD 380), de 10 a 20 años o más con mantenimiento.</p>
<table><thead><tr><th>Material</th><th>Precio por diente</th><th>Duración</th><th>Costo aproximado por año</th></tr></thead><tbody>
<tr><td><a href="{P_EMAX}">Porcelana E-max</a></td><td>USD 380</td><td>10 a 20 años o más, con mantenimiento</td><td>USD 19 a 38</td></tr>
<tr><td><a href="{P_RES}">Resina</a></td><td>USD 145</td><td>5 a 7 años en promedio, hasta 10 con mantenimiento</td><td>USD 14,50 a 29</td></tr></tbody></table>
<p>La resina es la opción de menor inversión inicial. Son promedios: la duración real depende del cuidado y de los controles, y la doctora te dice qué material conviene en tu caso.</p></section>
<section><h2>¿Cuánto cuesta en Colombia frente a Estados Unidos?</h2>
<p>Una carilla de porcelana cuesta USD 380 con la Dra. Catalina en Medellín, frente a USD 925 a 2.500 en Estados Unidos según MedicineNet. La de resina cuesta USD 145, frente a USD 250 a 1.500.</p>
<table><thead><tr><th>Tratamiento</th><th>EE. UU. (rango publicado)</th><th>Dra. Catalina, Medellín</th></tr></thead><tbody>
<tr><td>Carilla de porcelana</td><td>USD 925–2.500</td><td>USD 380</td></tr><tr><td>Carilla de resina</td><td>USD 250–1.500</td><td>USD 145</td></tr></tbody></table>
<p class="muted">Rangos de Estados Unidos: <a href="https://www.medicinenet.com/how_much_do_teeth_veneers_cost/article.htm" rel="noopener">MedicineNet, “How Much Do Teeth Veneers Cost?”</a>, consultado el {fecha_es(UPDATED)}.</p></section>
<section><h2>¿Por qué varía tanto el precio de una clínica a otra?</h2>
<p>Cambia según el material (resina o porcelana), la marca de la porcelana, cuántos dientes se tratan, si hay que tratar caries o encías antes y si incluye diseño digital y controles. Al comparar, pregunta siempre qué incluye el precio y si es cerrado. Si estás comparando clínicas, revisa <a href="{P_MEJOR}">cómo elegir el mejor diseño de sonrisa en Medellín</a>. Para elegir material, mira <a href="{P_RES}">resina o porcelana: cuál conviene</a>.</p></section>""",
    related=[("Diseño de sonrisa en Medellín", P_MED), ("Carillas de porcelana E-max", P_EMAX), ("Carillas de resina", P_RES)]))

# ---------------- DRA ----------------
PAGES.append(dict(path=P_DRA, lang="es", alt="/en/dr-catalina-beltran/", crumb="Dra. Catalina Beltrán", schema_type="ProfilePage", byline=False,
    title="Quién es la Dra. Catalina Beltrán: formación y RETHUS 2011",
    desc="Dra. Catalina Beltrán: odontóloga con 15 años de experiencia, especialista en Estética Dental, RETHUS desde 2011. Consultorio en El Poblado, Medellín.",
    h1="Dra. Catalina Beltrán",
    lead=("La Dra. Catalina Beltrán es odontóloga con 15 años de experiencia, registrada en el RETHUS desde 2011 y especialista en Estética Dental. "
          "Atiende personalmente a cada paciente en su consultorio de El Poblado, Medellín."),
    wa=wa("perfil de la Dra."), image="/img/dra-catalina-beltran-odontologa-estetica-medellin.webp",
    body=f"""<img src="/img/dra-catalina-beltran-odontologa-estetica-medellin.webp" width="900" height="1200" alt="Dra. Catalina Beltrán, odontóloga estética" style="max-width:360px;border-radius:16px;margin:18px 0">
<section><h2>Formación</h2><p>La Dra. Catalina Beltrán es odontóloga con énfasis en ciencias quirúrgicas, especialista en Estética Dental y registrada en el RETHUS desde 2011.</p><table><tbody>
<tr><td>Odontóloga con énfasis en ciencias quirúrgicas</td><td>Colegio Odontológico Colombiano</td></tr>
<tr><td>Especialista en Estética Dental</td><td>Federación Odontológica Colombiana</td></tr>
<tr><td>Especialización en Auditoría y Garantía de Calidad en Salud</td><td>Universidad EAN</td></tr>
<tr><td>Registro profesional</td><td>RETHUS, desde 2011</td></tr></tbody></table></section>
<p>Si estás eligiendo odontóloga, revisa <a href="{P_MEJOR}">qué conviene verificar antes de un diseño de sonrisa en Medellín</a>.</p>
<section><h2>Cómo trabaja</h2><p>Revisa personalmente las fotos de cada paciente, diseña la sonrisa según la cara, el tono de piel y la mordida, y da un precio cerrado antes de empezar. Trabaja <a href="{P_SD}">carillas sin desgaste dental</a> y atiende en español e inglés.</p></section>
<section><h2>Pacientes</h2><p>Calificación de 5,0 en Google.</p>{PATIENTS_ES}</section>
<section><h2>Tratamientos</h2><p>La Dra. Catalina Beltrán hace diseños de sonrisa con carillas de porcelana E-max y carillas de resina, sin desgaste dental.</p><div class="related"><a href="{P_EMAX}">Carillas de porcelana E-max</a><a href="{P_RES}">Carillas de resina</a><a href="{T}">Guía de diseño de sonrisa</a></div></section>
<section><h2>Consultorio</h2><p>{ADDRESS}. <a href="{P_CONT}">Contacto y mapa</a> · <a href="{INSTAGRAM}">Instagram</a></p></section>""",
    related=[("Diseño de sonrisa en Medellín", P_MED), ("Antes y después", P_BA)]))

# ---------------- ANTES Y DESPUÉS ----------------
PAGES.append(dict(path=P_BA, lang="es", alt="/en/veneers-before-and-after/", crumb="Antes y después", schema_type="WebPage",
    title="Diseño de sonrisa antes y después | Casos reales en Medellín",
    desc="Fotos reales y sin retoques de antes y después de diseño de sonrisa en Medellín con la Dra. Catalina Beltrán, y el video de un paciente al ver su sonrisa.",
    h1="Diseño de sonrisa antes y después: casos reales en Medellín",
    lead="Pacientes reales, resultados naturales. El diseño de sonrisa rejuvenece la expresión de tu boca y de tu rostro, porque cada sonrisa se diseña según la cara, el tono de piel y la mordida de cada paciente. Casos de la Dra. Catalina Beltrán en Medellín, publicados con autorización y con fotos sin retoques.",
    wa=wa("antes y después"), video=True, no_top_cta=True, float_label="Pregúntale a la Dra.",
    pre_h1=f"""<section><h2 class="pre-h">Pacientes que viajaron a Medellín por su sonrisa</h2><p>Pacientes de Estados Unidos, Italia y otras ciudades de Colombia se han hecho su diseño de sonrisa con la Dra. Catalina Beltrán en Medellín.</p>{PATIENTS_ES.replace('loading="lazy"', 'fetchpriority="high"', 2)}</section>
""",
    body=f"""<section><h2>¿Qué cambia en un diseño de sonrisa antes y después?</h2><p>En un diseño de sonrisa cambian la forma, el tamaño y el color de los dientes, en proporción con la cara de cada paciente. Estos son casos reales de <a href="{P_MED}">diseño de sonrisa en Medellín</a> de la Dra. Catalina Beltrán, con carillas de porcelana E-max o de resina, publicados con autorización de los pacientes. Los casos 2 a 4, en resumen:</p>
<table><thead><tr><th>Caso</th><th>Tratamiento</th><th>Material</th></tr></thead><tbody>
<tr><td>Caso 2</td><td>6 carillas superiores sin desgaste; paciente de Francia</td><td><a href="{P_EMAX}">Porcelana E-max</a></td></tr>
<tr><td>Caso 3</td><td>Sonrisa completa: 20 carillas, arriba y abajo</td><td>Porcelana E-max</td></tr>
<tr><td>Caso 4</td><td>12 dientes, 6 superiores y 6 inferiores; paciente de Estados Unidos</td><td><a href="{P_RES}">Resina</a></td></tr></tbody></table></section>
<section><h2>¿Las fotos de antes y después tienen retoques?</h2><p>No. Todas las fotos de antes y después de esta página son reales y no tienen retoques: muestran los dientes de cada paciente tal como son, sin editar, en casos de la Dra. Catalina Beltrán en Medellín. Se publican con autorización de cada paciente, para que compares tu propia sonrisa con casos reales. Los resultados varían según cada caso.</p></section>
<section><h2>Caso 1: diseño de sonrisa</h2><p>Caso real de diseño de sonrisa de la Dra. Catalina Beltrán en Medellín: la forma, el tamaño y el color de los dientes cambian en proporción con la cara del paciente.</p>{ba("caso1")}</section>
<section><h2>Caso 2: carillas de porcelana E-max sin desgaste</h2><p>Caso real de 6 carillas superiores de porcelana E-max sin desgaste dental de la Dra. Catalina Beltrán, visto de perfil. El paciente viajó desde Francia.</p>{ba("caso2b")}<p><a href="{P_EMAX}">Qué son las carillas E-max y cuánto cuestan</a></p></section>
<section id="caso-20-carillas-emax"><h2>Caso 3: sonrisa completa con 20 carillas de disilicato E-max</h2><p>Caso real de sonrisa completa de la Dra. Catalina Beltrán en Medellín: 20 carillas de disilicato E-max Press, que cubren los dientes que se ven al sonreír arriba y abajo. Así cambia la sonrisa en proporción con todo el rostro.</p>{ba("caso5")}<p><a href="{P_PRICE}">Cuánto cuesta una sonrisa completa con 20 carillas E-max</a></p></section>
<section><h2>Caso 4: diseño de sonrisa en resina, antes y después</h2><p>Caso real de diseño de sonrisa en resina de la Dra. Catalina Beltrán: 12 dientes, 6 superiores y 6 inferiores. El paciente viajó desde Estados Unidos a Medellín.</p>{ba("caso3")}<p><a href="{P_RES}">Qué son las carillas de resina y cuánto cuestan</a></p></section>
<section><h2>El momento en que se ve por primera vez</h2><p>Este paciente viajó desde Estados Unidos a Medellín para su diseño de sonrisa con la Dra. Catalina. El video lo muestra en el consultorio de El Poblado, al terminar el tratamiento, cuando se mira por primera vez.</p>{VIDEO_ES}</section>
<section><h2>Testimonio de un paciente</h2><p>Al terminar su diseño de sonrisa, este paciente cuenta en el consultorio de El Poblado cómo fue su experiencia con la Dra. Catalina Beltrán.</p>{VIDEO2_ES}</section>
<p class="note">Los resultados varían según cada caso. La doctora te dice qué es posible en el tuyo después de ver tus fotos.</p>""",
    related=[("Carillas de porcelana E-max", P_EMAX), ("Precios", P_PRICE), ("Diseño de sonrisa en Medellín", P_MED)]))

# ---------------- INTERNACIONALES ----------------
INT_FAQS = [
    ("¿Cuántos días necesito en Medellín?", "Mínimo 4 días, en un solo viaje."),
    ("¿Necesito radiografías para la cotización?", "Casi nunca. Para el precio exacto bastan 3 fotos tomadas con tu celular; la doctora te indica cómo. Solo en casos muy puntuales pide una radiografía."),
    ("¿El precio puede cambiar al llegar?", "No. El precio es cerrado y lo conoces antes de comprar el vuelo."),
]
PAGES.append(dict(path=P_INT, lang="es", alt="/en/dental-tourism-medellin/", crumb="Pacientes internacionales", schema_type="WebPage",
    title="Diseño de sonrisa en Colombia para extranjeros | 4 días",
    desc="Diseño de sonrisa en Medellín para pacientes del exterior: precio cerrado en dólares antes de viajar, un solo viaje de 4 días y control por videollamada.",
    h1="Diseño de sonrisa para pacientes internacionales",
    lead=("Si vives fuera de Colombia, recibes la valoración y el precio cerrado en dólares por WhatsApp antes de comprar el vuelo, y haces tu diseño de sonrisa en un solo viaje de mínimo 4 días a Medellín. "
          "El control posterior es por videollamada."),
    wa=wa("pacientes internacionales"), faqs=INT_FAQS, video=True,
    body=f"""<section><h2>¿Cómo funciona el diseño de sonrisa si vives fuera de Colombia?</h2><p>Todo se coordina por WhatsApp antes de viajar, y el tratamiento se hace en un solo viaje de mínimo 4 días a Medellín.</p><ol>
<li><b>Escríbele por WhatsApp</b> desde tu país. Cuéntale qué quieres cambiar y envía 3 fotos con tu celular.</li>
<li><b>Recibe tu valoración y tu precio cerrado</b> en dólares. Si prefieres, por videollamada.</li>
<li><b>Compra tu vuelo</b> sabiendo exactamente cuánto vas a pagar.</li>
<li><b>Viaja a Medellín</b> mínimo 4 días. La doctora ya tiene tu diseño planificado.</li>
<li><b>Vuelve a casa</b> con tu sonrisa terminada. El control es por videollamada.</li></ol></section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa para pacientes del exterior?</h2><p>Con la Dra. Catalina Beltrán, el precio es cerrado y en dólares. {PRICE_LINE}</p>{INCLUDES_ES}</section>
<section><h2>¿Dónde hospedarse en Medellín durante el tratamiento?</h2><p>Lo más práctico es hospedarse en El Poblado, donde queda <a href="{P_CONT}">el consultorio</a>. Recomendamos el hotel Ibis Medellín, a 300 m del consultorio.</p></section>
<section><h2>¿Cómo es el control después de volver a tu país?</h2><p>El control posterior se hace por videollamada con la Dra. Catalina Beltrán.</p></section>
<section><h2>Un paciente de Estados Unidos al ver su nueva sonrisa</h2><p>Este paciente viajó desde Estados Unidos a Medellín para su diseño de sonrisa con la Dra. Catalina. El video lo muestra en el consultorio de El Poblado, al terminar el tratamiento, cuando se mira por primera vez.</p>{VIDEO_ES}</section>""",
    related=[("Precios", P_PRICE), ("Diseño de sonrisa en Medellín", P_MED), ("English", "/en/dental-tourism-medellin/")]))

# ---------------- CONTACTO ----------------
# ---------------- LANDING PARA ANUNCIOS (prueba, noindex) ----------------
P_VAL = "/valoracion-diseno-de-sonrisa/"
VAL_FAQS = [
    ("¿Necesito radiografías para saber el precio?", "Casi nunca. Bastan 3 fotos tomadas con tu celular; la doctora te indica cómo. Solo en casos muy puntuales pide una radiografía."),
    ("¿El precio puede cambiar al llegar a Medellín?", "No. Conoces tu precio en dólares antes de comprar el vuelo y no cambia al llegar."),
    ("¿Cómo puedo pagar?", "En efectivo, por transferencia o con tarjeta."),
    ("¿Cuánto duran las carillas?", "Las de porcelana E-max duran de 10 a 20 años o más con mantenimiento; las de resina, de 5 a 7 años en promedio y hasta 10 con mantenimiento."),
]
PAGES.append(dict(path=P_VAL, lang="es", noindex=True, crumb="Valoración gratis", schema_type="MedicalWebPage", updated="2027-01-01",
    title="Diseño de sonrisa en Medellín: valoración gratis y precio",
    desc="Diseño de sonrisa en Medellín sin desgaste dental: E-max USD 380 y resina USD 145 por diente. Valoración gratis por WhatsApp y un solo viaje de 4 días.",
    h1="Diseño de sonrisa en Medellín sin desgaste, desde USD 145 por diente",
    lead=("Envía 3 fotos por WhatsApp y la Dra. Catalina Beltrán te dice gratis qué te conviene y cuánto cuesta, en dólares, antes de comprar el vuelo. "
          "Un solo viaje de 4 días a El Poblado, Medellín, Colombia."),
    wa=wa("valoración"), faqs=VAL_FAQS, video=True, image="/img/diseno-de-sonrisa-medellin-despues-caso-1.webp",
    body=f"""<div class="cards"><div class="card"><b>5,0</b><span>calificación en Google</span></div><div class="card"><b>15 años</b><span>de experiencia · RETHUS 2011</span></div>
<div class="card"><b>4 días</b><span>un solo viaje a Medellín</span></div><div class="card"><b>Gratis</b><span>valoración por WhatsApp</span></div></div>
<section><h2>¿Cómo quedan las carillas sin desgaste?</h2>
<p>Estos son casos reales de la Dra. Catalina Beltrán en Medellín, publicados con autorización y con fotos sin retoques. Arriba, 6 carillas superiores de porcelana E-max sin desgaste en un paciente que viajó desde Francia; abajo, una sonrisa completa de 20 carillas E-max Press. Desliza para ver el antes y el después.</p>
{ba("caso2")}{ba("caso5")}<p>Los resultados varían según cada caso. <a href="{P_BA}">Ver todos los casos de antes y después</a>.</p></section>
<section><h2>¿Cuánto cuesta un diseño de sonrisa con la Dra. Catalina?</h2>
<p>El precio depende del material y del número de dientes: la carilla de resina cuesta USD 145 por diente y la de porcelana E-max USD 380 por diente. Una sonrisa completa de 20 carillas E-max cuesta USD 5.900. Incluye valoración, diseño digital, limpieza previa y control por videollamada.</p>
<table><thead><tr><th>Tratamiento</th><th>Precio</th><th>Duración</th></tr></thead><tbody>
<tr><td><a href="{P_RES}">Carillas de resina</a></td><td>USD 145 por diente</td><td>5 a 7 años, hasta 10 con mantenimiento</td></tr>
<tr><td><a href="{P_EMAX}">Carillas de porcelana E-max</a></td><td>USD 380 por diente</td><td>10 a 20 años o más con mantenimiento</td></tr>
<tr><td>Sonrisa completa, 20 carillas E-max</td><td>USD 5.900</td><td>10 a 20 años o más con mantenimiento</td></tr></tbody></table>
<p class="muted">Precios vigentes en diciembre de 2026. No incluye vuelos ni hotel. Si vives en Colombia, pide tu precio en pesos por WhatsApp.</p></section>
<section><h2>¿Cómo es el proceso si vives fuera de Colombia?</h2>
<p>Todo se coordina por WhatsApp desde tu país y el tratamiento se hace en un solo viaje de mínimo 4 días a Medellín.</p>
<ol><li><b>Escríbele a la doctora por WhatsApp</b> y envía 3 fotos de tu sonrisa tomadas con el celular.</li>
<li><b>Recibe tu valoración gratis y tu precio en dólares</b>, por videollamada si prefieres.</li>
<li><b>Viaja a Medellín mínimo 4 días.</b> La doctora ya tiene tu diseño planificado cuando llegas.</li>
<li><b>Vuelve a casa con tu sonrisa terminada.</b> El control posterior es por videollamada.</li></ol>
<p>El hotel Ibis Medellín queda a 300 m del consultorio. <a href="{P_INT}">Más información para pacientes internacionales</a>.</p></section>
<section><h2>Un paciente de Estados Unidos al ver su nueva sonrisa</h2>
<p>Este paciente viajó desde Estados Unidos a Medellín para su diseño de sonrisa con la Dra. Catalina. El video lo muestra en el consultorio de El Poblado, al terminar el tratamiento, cuando se mira por primera vez.</p>
{VIDEO_ES}</section>
<section><h2>¿Quién es la Dra. Catalina Beltrán?</h2>
<p>La <a href="{P_DRA}">Dra. Catalina Beltrán</a> es odontóloga estética con 15 años de experiencia, registrada en el RETHUS desde 2011. Coloca las <a href="{P_SD}">carillas sin desgaste dental</a> en su consultorio de El Poblado, Medellín, y atiende en español e inglés.</p>
{DOCTOR_ES}</section>
<section><h2>¿Dónde queda el consultorio?</h2><p><b>Dra. Catalina Beltrán - Diseño de Sonrisa en Medellín</b><br>Cra. 25 #12 Sur 59, El Poblado, Medellín · WhatsApp <a href="{{WA}}">{PHONE}</a></p><p>Formas de pago: efectivo, transferencia y tarjeta.</p>{MAP}</section>""",
    related=[("Precios", P_PRICE), ("Antes y después", P_BA), ("Pacientes internacionales", P_INT)]))

PAGES.append(dict(path=P_CONT, lang="es", crumb="Contacto", schema_type="ContactPage", byline=False,
    title="Contacto | Dra. Catalina Beltrán, El Poblado, Medellín",
    desc=f"Consultorio de la Dra. Catalina Beltrán en {ADDRESS}. WhatsApp {PHONE}. Pago en efectivo, transferencia o tarjeta.",
    h1="Contacto", lead=f"Escríbele a la Dra. Catalina por WhatsApp al {PHONE}. El consultorio queda en {ADDRESS}.",
    wa=wa("contacto"),
    body=f"""<section><h2>Consultorio en Medellín</h2><p>{ADDRESS}, Antioquia, Colombia.</p>{MAP}</section>
<section><h2>Horario</h2><p>Lunes a viernes de 7:00 a 21:00, sábados de 7:00 a 17:30 y domingos de 7:00 a 14:00.</p></section>
<section><h2>Otros canales</h2><ul><li>WhatsApp: <a href="{{WA}}">{PHONE}</a></li><li>Correo: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{INSTAGRAM}">Instagram @dracatalinabeltran</a></li></ul></section>""",
    related=[("Diseño de sonrisa en Medellín", P_MED), ("Pacientes internacionales", P_INT)]))

# ---------------- PRIVACIDAD ----------------
PAGES.append(dict(path="/privacidad/", lang="es", crumb="Privacidad", byline=False, no_top_cta=True,
    title="Política de privacidad | Dra. Catalina Beltrán", desc="Qué datos técnicos registra el sitio de la Dra. Catalina Beltrán, qué recibimos si nos escribes por WhatsApp y para qué se usan exactamente esos datos.",
    h1="Política de privacidad y tratamiento de datos", wa=wa("privacidad"),
    body=f"""<p class="muted">Última actualización: {fecha_es(UPDATED)}</p>
<h2>Responsable</h2><p>Dra. Catalina Beltrán, consultorio de odontología estética. {ADDRESS}, Colombia. WhatsApp: {PHONE}. Correo: {EMAIL}.</p>
<h2>Qué datos recogemos</h2><p>Este sitio no pide nombre, teléfono ni correo. Para saber qué páginas son útiles, registra datos técnicos anónimos de la visita (página, país aproximado por zona horaria, tipo de dispositivo, tiempo en la página) y un código de referencia que viaja en tu mensaje si haces clic en WhatsApp. Si nos escribes por WhatsApp, recibimos los datos que tú decides enviarnos, como tu nombre, número o fotos de tu sonrisa.</p>
<h2>Para qué los usamos</h2><p>Para responder tu solicitud, hacer tu valoración, darte un presupuesto, hacer seguimiento a tu caso y mejorar este sitio. No vendemos ni compartimos tus datos con terceros para fines comerciales. Tus fotos y datos de salud solo los ve el equipo del consultorio y no se usan en publicidad sin tu autorización expresa y por escrito.</p>
<h2>Tus derechos</h2><p>De acuerdo con la Ley 1581 de 2012 y el Decreto 1377 de 2013 de Colombia, puedes conocer, actualizar, rectificar y pedir que eliminemos tus datos, así como revocar tu autorización. Escríbenos por WhatsApp o al correo indicado y te respondemos en un máximo de 15 días hábiles.</p>
<h2>Cuánto tiempo los guardamos</h2><p>Mientras sean necesarios para tu atención y por el tiempo que exige la normatividad colombiana para historias clínicas.</p>"""))

# Imagen para compartir (og:image) y foto principal de cada página (la convierte en ImageObject build.py)
OG_ES = {
    "/": dict(image="/img/diseno-de-sonrisa-medellin-despues-caso-1.webp"),
    P_MED: dict(updated="2027-01-02", og="/img/og-diseno-de-sonrisa-medellin.jpg",
                og_alt="Antes y después de carillas de porcelana E-max sin desgaste con la Dra. Catalina Beltrán en El Poblado, Medellín",
                image_caption="Paciente de Estados Unidos se ve por primera vez después de su diseño de sonrisa en Medellín"),
    T: dict(updated="2026-12-18", og="/img/og-que-es-diseno-de-sonrisa.jpg", image="/img/que-es-diseno-de-sonrisa-despues.webp",
            og_alt="Antes y después de un diseño de sonrisa hecho por la Dra. Catalina Beltrán en Medellín"),
    P_EMAX: dict(updated="2026-12-15", og="/img/og-carillas-de-porcelana-emax.jpg",
                 og_alt="Antes y después de carillas de porcelana E-max sin desgaste, caso real de la Dra. Catalina Beltrán"),
    P_PRICE: dict(updated="2026-12-12", og="/img/og-precio-diseno-de-sonrisa-colombia.jpg", image="/img/precio-carillas-emax-colombia-despues.webp",
                  og_alt="Antes y después de carillas de porcelana E-max y el precio de 20 carillas por USD 5.900"),
    P_DRA: dict(og="/img/og-dra-catalina-beltran.jpg", og_alt="Dra. Catalina Beltrán, odontóloga estética en Medellín"),
    P_BA: dict(updated="2026-12-29", og="/img/og-antes-y-despues-diseno-de-sonrisa.jpg", image="/img/diseno-de-sonrisa-medellin-despues-caso-1.webp",
               og_alt="Antes y después de un diseño de sonrisa, caso real de la Dra. Catalina Beltrán en Medellín"),
    P_INT: dict(updated="2026-11-16", og="/img/og-pacientes-internacionales.jpg",
                og_alt="Paciente de Estados Unidos junto a la Dra. Catalina Beltrán en su consultorio de Medellín"),
    P_CONT: dict(og="/img/og-contacto-dra-catalina-beltran.jpg",
                 og_alt="Dra. Catalina Beltrán, odontóloga estética, consultorio en El Poblado, Medellín",
                 image_caption="Dra. Catalina Beltrán, odontóloga estética en Medellín"),
}
for _p in PAGES:
    _p.update(OG_ES.get(_p["path"], {}))


for _p in PAGES:
    if _p["path"] in ("/", P_DRA):
        _p["updated"] = "2026-11-16"
