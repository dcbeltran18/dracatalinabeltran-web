"""English pages, each paired with its Spanish version via hreflang."""
from common import *

E_VEN = "/en/veneers-medellin/"
E_COST = "/en/cost-of-veneers-colombia/"
E_DRA = "/en/dr-catalina-beltran/"
E_NP = "/en/no-prep-veneers/"
E_COMP = "/en/composite-veneers-colombia/"
E_WHITE = "/en/teeth-whitening-medellin/"
E_BA = "/en/veneers-before-and-after/"
E_EMAX = "/en/emax-veneers-colombia/"
E_TRIP = "/en/dental-tourism-medellin/"

def wa_en(t): return f"Hi Dr. Catalina 👋 I saw your website ({t}) and I have a question. My name is: "

PAGES = []

VEN_FAQS = [
    ("How many days do I need in Medellín?", "One trip of at least 4 days. You know your fixed price before you book your flight."),
    ("Does the doctor speak English?", "Yes. Dr. Catalina treats patients in English and Spanish, on WhatsApp and in person."),
    ("Do I need X-rays to get a quote?", "Rarely. For an exact price you send 3 photos taken with your phone, and the doctor shows you how. Only in very specific cases does she ask for an X-ray."),
    ("Where is the office?", f"At {ADDRESS}, Colombia, in El Poblado. The Ibis Medellín hotel is 300 m away."),
]
PAGES.append(dict(path=E_VEN, lang="en", alt="/diseno-de-sonrisa-medellin/", schema_type="MedicalWebPage",
    title="Veneers in Medellín, Colombia | Dr. Catalina Beltrán",
    desc="Veneers in Medellín with no tooth reduction: E-max USD 380 per tooth, 20 veneers USD 5,900. Fixed price before you travel. English spoken.",
    h1="Veneers in Medellín, Colombia",
    lead=("Dr. Catalina Beltrán places E-max porcelain veneers (USD 380 per tooth) and composite veneers (USD 145 per tooth) with no tooth reduction at her office in El Poblado, Medellín. "
          "A full smile of 20 porcelain veneers is USD 5,900, and you get a fixed price in US dollars before you book your flight."),
    wa=wa_en("veneers Medellín"), faqs=VEN_FAQS, video=True, image="/img/diseno-de-sonrisa-medellin-despues-caso-1.webp",
    body=f"""<div class="cards"><div class="card"><b>USD 295</b><span>per tooth on a 20-veneer porcelain smile</span></div><div class="card"><b>4 days</b><span>one trip to Medellín</span></div>
<div class="card"><b>5.0</b><span>Google rating</span></div><div class="card"><b>15 years</b><span>of experience</span></div></div>
<section><h2>How does it work?</h2><p>Everything is arranged on WhatsApp before you travel, and treatment is done in one trip of at least 4 days to Medellín.</p><ol>
<li><b>Message us on WhatsApp.</b> Tell us what you'd like to change. For an exact price, send 3 photos with your phone. X-rays are needed only in very specific cases.</li>
<li><b>Get your assessment and fixed price.</b> The doctor tells you which option fits and how many teeth to treat. By video call if you prefer.</li>
<li><b>Travel once.</b> Your design is planned before any work starts. Plan at least 4 days in Medellín; see <a href="{E_TRIP}">how to plan your dental trip</a>.</li>
<li><b>Fly home smiling.</b> Follow-up is by video call.</li></ol></section>
<section><h2>How much do veneers cost?</h2><p>E-max porcelain USD 380 per tooth · composite USD 145 per tooth · full smile of 20 porcelain veneers USD 5,900, about USD 295 per tooth. The price includes assessment and digital design, a cleaning beforehand and video follow-up. <a href="{E_COST}">Full price details and US comparison</a>.</p><p>If you only want a lighter color, <a href="{E_WHITE}">teeth whitening in Medellín</a> is COP 650,000 in one visit, cleaning included.</p></section>
<section><h2>Porcelain or composite veneers: which should I choose?</h2><p>E-max porcelain veneers last 10 to 20 years, or more with proper care, and keep their color; composite veneers last 5 to 7 years on average, up to 10 with care, cost less than half (USD 145 per tooth versus USD 380) and can be touched up. Both are placed with no tooth reduction.</p>
<table><thead><tr><th></th><th>Composite</th><th>E-max porcelain</th></tr></thead><tbody>
<tr><td>Price per tooth</td><td>USD 145</td><td>USD 380</td></tr><tr><td>Color over time</td><td>Can stain</td><td>Keeps its color</td></tr><tr><td>Durability</td><td>5 to 7 years on average, up to 10 with care</td><td>10 to 20 years, or more</td></tr><tr><td>Repairs</td><td>Can be touched up</td><td>The piece is replaced</td></tr></tbody></table>
<p>For durability, care, zirconia and the pros and cons of porcelain, read <a href="{E_EMAX}">E-max veneers in Colombia</a>; for the lower-investment option, <a href="{E_COMP}">composite veneers in Colombia</a>.</p></section>
<section><h2>Real results</h2><p>These are real results of smile design by Dr. Catalina Beltrán at her office in El Poblado, Medellín, published with the patients' permission. The video shows a patient from the United States seeing his new smile for the first time.</p>{ba("caso1", False)}{VIDEO_EN}<p>See more <a href="{E_BA}">veneers before and after in Colombia</a>, with the material and price of each case.</p></section>
<section><h2>Patients who flew to Medellín</h2><p>Patients from the United States, Italy and other parts of Colombia have had their smile design with Dr. Catalina Beltrán in Medellín.</p>{PATIENTS_EN}</section>
<section><h2>Your dentist</h2>{DOCTOR_EN}</section>
<section><h2>Where to stay</h2><p>The office is in El Poblado, one of the areas of Medellín with the most hotels and restaurants. We recommend the Ibis Medellín, 300 m from the office.</p></section>""",
    related=[("Cost of veneers in Colombia", E_COST), ("About Dr. Catalina", E_DRA), ("Español", "/diseno-de-sonrisa-medellin/")]))

# ---------------- NO-PREP VENEERS ----------------
NP_FAQS = [
    ("Do I need days off after no-prep veneers?", "No. No-prep veneers have no recovery time: you go back to your normal life the same day."),
    ("Can no-prep veneers be removed?", "Yes. Ceramic veneers such as E-max are removed with a laser, and composite veneers with a laser or with a dental handpiece."),
    ("Do no-prep veneers stain?", "E-max porcelain veneers do not stain. Composite veneers can pick up stains over time."),
]
PAGES.append(dict(path=E_NP, lang="en", alt="/carillas-sin-desgaste/", crumb="No-prep veneers", updated="2026-12-11", schema_type="MedicalWebPage",
    title="No-Prep Veneers in Medellín: No Drilling, No Anesthesia",
    desc="No-prep veneers in Medellín, Colombia: your teeth are not shaved down, no pain and no anesthesia. E-max USD 380 or composite USD 145 per tooth.",
    h1="No-prep veneers in Medellín",
    lead=("No-prep veneers are bonded onto your teeth without shaving them down, so your natural enamel is preserved. "
          "With Dr. Catalina Beltrán, at her office in El Poblado, Medellín, they don't hurt, need no anesthesia and have no recovery time. "
          "They come in E-max porcelain (USD 380 per tooth) or composite (USD 145 per tooth)."),
    wa=wa_en("no-prep veneers"), faqs=NP_FAQS, image="/img/carillas-sin-desgaste-despues-caso-2.webp",
    body=f"""<section><h2>What are no-prep veneers?</h2>
<p>No-prep veneers are porcelain or composite veneers bonded to the front of your teeth without drilling or shaving them down. Dr. Catalina Beltrán works this way: she does not shave, grind or affect the tooth tissue, and your natural teeth stay underneath the veneer.</p>
<p>They change the shape, size and color of the teeth you show when you smile, just like any <a href="{E_VEN}">veneers in Medellín</a>.</p></section>
<section><h2>Do no-prep veneers hurt?</h2>
<p>No. With Dr. Catalina, no-prep veneers don't hurt, need no anesthesia and have no recovery time. They don't hurt because the tooth is not drilled or shaved; they need no anesthesia because the nerve is not touched; and there is no recovery because you go back to your normal life the same day.</p>
<ul><li><b>Pain:</b> none, because the tooth is not drilled.</li><li><b>Anesthesia:</b> not needed, because the nerve is not touched.</li><li><b>Recovery:</b> none; you go back to your normal life that day.</li></ul></section>
<section><h2>What is the difference between traditional and no-prep veneers?</h2>
<p>The difference is what happens to your tooth. With traditional veneers a layer of enamel is shaved off to make room for the veneer; with no-prep veneers the tooth is not touched and the veneer is bonded on top. Dr. Catalina places all her veneers with no tooth reduction.</p>
<table><thead><tr><th></th><th>Traditional veneers</th><th>No-prep veneers (Dr. Catalina)</th></tr></thead><tbody>
<tr><td>What happens to the tooth</td><td>A layer of enamel is shaved off</td><td>Not drilled or shaved</td></tr>
<tr><td>Your natural teeth</td><td>Lose a layer of enamel</td><td>Stay underneath the veneer</td></tr>
</tbody></table></section>
<section><h2>No-prep veneers in E-max porcelain or composite?</h2>
<p>Dr. Catalina places no-prep veneers in both materials. E-max porcelain lasts longer and keeps its color; <a href="{E_COMP}">composite veneers</a> cost less. The doctor recommends the material at your assessment, based on your bite, your habits and what you are looking for.</p>
<table><thead><tr><th></th><th>E-max porcelain</th><th>Composite</th></tr></thead><tbody>
<tr><td>No tooth reduction</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Durability</td><td>10 to 20 years or more with care</td><td>5 to 7 years on average, up to 10 with care</td></tr>
<tr><td>Color over time</td><td>Keeps its color</td><td>Can stain</td></tr>
<tr><td>Price</td><td>USD 380 per tooth</td><td>USD 145 per tooth</td></tr>
</tbody></table></section>
<section><h2>A real no-prep veneer case</h2>
<p>A real case by Dr. Catalina: 6 upper E-max porcelain veneers placed with no tooth reduction at her office in El Poblado, Medellín. The patient traveled from France.</p>
{ba("caso2", False)}</section>
<section><h2>How much do no-prep veneers cost?</h2>
<p>With Dr. Catalina Beltrán, no-prep veneers are USD 380 per tooth in E-max porcelain and USD 145 per tooth in composite. Ten E-max veneers are USD 3,800 and a full smile of 20 E-max veneers is USD 5,900. You get a fixed price before any work starts. <a href="{E_COST}">See prices and what's included</a>.</p></section>
<section><h2>How does the process work?</h2>
<p>Everything starts on WhatsApp and ends with a video follow-up:</p>
<ol><li>Send 3 photos of your smile on WhatsApp and get a free assessment.</li>
<li>The doctor designs your smile digitally and gives you a fixed price.</li>
<li>At the office in El Poblado, Medellín, your mouth is scanned in 3D and the lab makes your veneers to measure. Plan one trip of at least 4 days.</li>
<li>The doctor bonds the veneers onto your teeth, without drilling them.</li>
<li>Your first follow-up is by video call.</li></ol>
<p>If you only want whiter teeth, <a href="{E_WHITE}">teeth whitening in Medellín</a> may be enough.</p></section>
<section><h2>Who places the veneers?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, places every veneer herself at her office in El Poblado and treats patients in English and Spanish.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST), ("Español", "/carillas-sin-desgaste/")]))

# ---------------- E-MAX VENEERS ----------------
EMAXEN_FAQS = [
    ("Do E-max veneers require shaving down the teeth?", "No. Dr. Catalina places E-max veneers without shaving down your teeth. If a tooth was already reduced in a previous treatment, or your case needs orthodontics first, she explains it at the assessment."),
    ("Do E-max veneers stain?", "No. E-max porcelain does not absorb pigments from coffee or wine, so it keeps its color."),
    ("When can veneers not be placed?", "When there is untreated decay or gum disease, or severe uncontrolled bruxism (with severe bruxism the doctor usually uses zirconia). She checks this at the assessment and treats it first if needed."),
]
PAGES.append(dict(path=E_EMAX, lang="en", alt="/diseno-de-sonrisa/carillas-de-porcelana-emax/", crumb="E-max veneers in Colombia", updated="2026-12-30", schema_type="MedicalWebPage",
    title="E-max Veneers in Colombia: USD 380 per Tooth, No Drilling",
    desc="E-max porcelain veneers in Medellín, Colombia: USD 380 per tooth, 20 for USD 5,900, no tooth reduction, lasting 10 to 20 years. Real cases and trip length.",
    h1="E-max veneers in Colombia",
    lead=("E-max veneers are ultra-thin lithium disilicate porcelain veneers that cover the whole front of the tooth to change its shape, size and color. A lab makes them to measure from a 3D scan of your mouth. "
          "With Dr. Catalina Beltrán, at her office in El Poblado, Medellín, they are placed with no tooth reduction and cost USD 380 per tooth; a full smile of 20 E-max veneers costs USD 5,900."),
    wa=wa_en("E-max veneers"), faqs=EMAXEN_FAQS, image="/img/e-max-veneers-colombia-after-case-2.webp",
    body=f"""<section><h2>What are E-max veneers?</h2>
<p>E-max is a brand of lithium disilicate porcelain. It is strong and lets light through in a way similar to natural enamel, which is why it looks real up close. Each E-max veneer is made to measure from the digital design of your smile, and Dr. Catalina bonds it onto your tooth with no drilling.</p>
{ba("caso2", False)}</section>
<section><h2>Are ceramic veneers, lithium disilicate veneers and E-max the same thing?</h2>
<p>Almost always, yes. A ceramic smile makeover is done with porcelain veneers, and Dr. Catalina uses E-max lithium disilicate porcelain made with CAD-CAM. "Lithium disilicate" is the material; "E-max" is the brand name; very thin porcelain veneers placed without reduction are sometimes called contact lens veneers.</p>
<table><thead><tr><th>How you search for it</th><th>What it is</th></tr></thead><tbody>
<tr><td>Ceramic or porcelain veneers</td><td>Veneers made of porcelain</td></tr>
<tr><td>Lithium disilicate veneers</td><td>The material E-max veneers are made of</td></tr>
<tr><td>Contact lens veneers</td><td>Very thin porcelain veneers, usually placed with no reduction</td></tr></tbody></table>
<p>The real difference is the material and whether the tooth is shaved down. Dr. Catalina places them <a href="{E_NP}">with no tooth reduction</a>.</p></section>
<section><h2>What do E-max veneers look like on real patients?</h2>
<p>These are real patients of Dr. Catalina, published with their permission and unretouched. First, the patient who traveled from France for 6 upper E-max veneers with no tooth reduction, seen from the side; then a full smile of 20 E-max Press veneers, upper and lower.</p>
{ba("caso2b", False)}{ba("caso5", False)}<p>See every case, with material and price, in our <a href="{E_BA}">veneers before and after</a> gallery.</p></section>
<section><h2>How much do E-max veneers cost in Colombia?</h2>
<p>E-max veneers cost USD 380 per tooth with Dr. Catalina Beltrán in Medellín. Ten veneers for the upper smile are USD 3,800, and a full smile of 20 E-max veneers has a special price of USD 5,900, about USD 295 per tooth. The doctor confirms how many teeth you need for free on WhatsApp.</p>
<table><thead><tr><th>Veneers</th><th>E-max porcelain</th></tr></thead><tbody>
<tr><td>1</td><td>USD 380</td></tr><tr><td>6</td><td>USD 2,280</td></tr><tr><td>10</td><td>USD 3,800</td></tr><tr><td>20 (full smile)</td><td>USD 5,900</td></tr></tbody></table>
<p class="muted">Prices as of December 2026. Flights and hotel are not included. Compare all options in the <a href="{E_COST}">cost of veneers in Colombia</a>.</p></section>
<section><h2>Who are E-max veneers for?</h2>
<p>E-max veneers are for people who want a complete, long-lasting change: teeth that are stained and do not improve with whitening, worn, with gaps, irregular in shape or small. They are also for people who have old composite veneers and want to move to porcelain.</p></section>
<section><h2>E-max or zirconia veneers?</h2>
<p>With Dr. Catalina Beltrán, E-max is the choice for most patients: it works for about 90% of people with a normal bite, including those who already had a composite smile design. She uses zirconia mainly when the patient has severe bruxism, that is, clenches or grinds their teeth hard. The doctor decides the material at the assessment.</p>
<table><thead><tr><th>Material</th><th>When Dr. Catalina uses it</th></tr></thead><tbody>
<tr><td>E-max porcelain</td><td>Most cases: normal bite, also after composite veneers</td></tr>
<tr><td>Zirconia</td><td>Mainly with severe bruxism</td></tr></tbody></table></section>
<section><h2>How many years do E-max veneers last?</h2>
<p>E-max porcelain veneers last between 10 and 20 years, or even longer with proper care: daily hygiene, check-ups, not biting hard objects and wearing a night guard if you grind your teeth. They are the most durable option for a smile makeover, compared with 5 to 7 years for <a href="{E_COMP}">composite veneers</a>.</p></section>
<section><h2>Can E-max veneers be removed?</h2>
<p>Yes. Ceramic veneers such as E-max are removed with a laser, while composite veneers can be removed with a laser or a dental handpiece. And because Dr. Catalina places them with no tooth reduction, your natural teeth are not shaved down and stay underneath.</p></section>
<section><h2>What are the pros and cons of E-max veneers?</h2>
<p>The main advantage of E-max veneers is that they keep their color and last longer than composite; the main disadvantage is that they cost more, USD 380 per tooth versus USD 145 for composite, and they are made in a lab, so they are not done in a single visit.</p>
<table><thead><tr><th>Pros</th><th>Cons</th></tr></thead><tbody>
<tr><td>Keep their color</td><td>Cost more than composite</td></tr><tr><td>Natural look up close</td><td>Made in a lab, not in a single visit</td></tr>
<tr><td>Last longer than composite</td><td>If one fractures, the piece is replaced</td></tr><tr><td>No tooth reduction</td><td>Need hygiene and check-ups like any tooth</td></tr></tbody></table></section>
<section><h2>How long do I need to stay in Medellín for E-max veneers?</h2>
<p>If you live outside Colombia, E-max veneers are done in one trip of at least 4 days to Medellín, at the office in El Poblado. Before you travel you already have the free assessment, the digital design of your smile and your price, so you book your flight knowing what you will pay.</p>
<ol><li>Send 3 photos of your smile on WhatsApp and get a free assessment.</li>
<li>The doctor designs your smile digitally and confirms your price.</li>
<li>In Medellín, your mouth is scanned in 3D and the lab makes your veneers to measure.</li>
<li>The doctor bonds the veneers without drilling your teeth.</li>
<li>Your first follow-up after you fly home is by video call.</li></ol>
<p>For the whole trip, read our <a href="{E_TRIP}">dental tourism guide for Medellín</a>.</p></section>
<section><h2>How do you care for E-max veneers?</h2>
<p>E-max veneers are cared for with daily hygiene and check-ups, like natural teeth:</p>
<ul><li>Brush and floss every day.</li><li>Have check-ups with the doctor (the first one by video call).</li><li>Do not bite hard objects or open packages with your teeth.</li><li>Wear a night guard if you clench or grind your teeth.</li></ul></section>
<section><h2>Who places your E-max veneers?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, places every veneer herself at her office in El Poblado, Medellín, and treats patients in English and Spanish.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST), ("Español", "/diseno-de-sonrisa/carillas-de-porcelana-emax/")]))

# ---------------- DENTAL TOURISM ----------------
TRIP_FAQS = [
    ("Do I need X-rays before I travel?", "Rarely. For an exact price, 3 photos taken with your phone are enough, and the doctor shows you how to take them. Only in very specific cases does she ask for an X-ray."),
    ("Can the price change when I arrive?", "No. You get your price in US dollars before you book your flight, and it does not change when you arrive in Medellín."),
    ("How do I pay?", "You can pay in cash, by bank transfer or by card."),
]
PAGES.append(dict(path=E_TRIP, lang="en", alt="/pacientes-internacionales/", crumb="Dental tourism in Medellín", updated="2027-01-01", schema_type="MedicalWebPage",
    title="Dental Tourism in Medellín: Veneers in One 4-Day Trip",
    desc="Plan your veneers trip to Medellín, Colombia: free assessment by WhatsApp, your price in US dollars before you fly, one 4-day trip and video follow-up.",
    h1="Dental tourism in Medellín: plan your veneers trip",
    lead=("If you live outside Colombia, you can get veneers with Dr. Catalina Beltrán in one trip of at least 4 days to Medellín. "
          "You get your assessment and your price in US dollars on WhatsApp before you buy your flight, treatment is done at her office in El Poblado, and follow-up after you fly home is by video call."),
    wa=wa_en("dental trip"), faqs=TRIP_FAQS, video=True,
    body=f"""<section><h2>How does a veneers trip to Medellín work?</h2>
<p>A veneers trip to Medellín has three parts: everything is arranged on WhatsApp from home, treatment is done in one trip of at least 4 days to the office in El Poblado, and follow-up after you fly home is by video call. You know your price before you buy your flight.</p>
<ol><li><b>From home:</b> message Dr. Catalina on WhatsApp, tell her what you want to change and send 3 photos taken with your phone.</li>
<li><b>Before you fly:</b> you get your free assessment and your price in US dollars, by video call if you prefer.</li>
<li><b>In Medellín (at least 4 days):</b> your mouth is scanned in 3D and the doctor places your veneers with no tooth reduction.</li>
<li><b>Back home:</b> your follow-up is by video call.</li></ol></section>
<section><h2>How many days do I need in Medellín?</h2>
<p>Plan at least 4 days in Medellín, in a single trip. The doctor already has your design planned when you arrive; in Medellín your mouth is scanned in 3D, the lab makes your veneers and the doctor places them. You do not need a second trip: the follow-up is done by video call from your country.</p></section>
<section><h2>How much does the treatment cost for patients from abroad?</h2>
<p>For patients from abroad, prices are in US dollars: E-max porcelain veneers cost USD 380 per tooth, composite veneers USD 145 per tooth, and a full smile of 20 E-max veneers USD 5,900. The price includes the assessment, digital design, a cleaning beforehand and video follow-up. Flights and hotel are not included.</p>
<table><thead><tr><th>Treatment</th><th>Price</th></tr></thead><tbody>
<tr><td><a href="{E_COMP}">Composite veneer</a></td><td>USD 145 per tooth</td></tr>
<tr><td><a href="{E_EMAX}">E-max porcelain veneer</a></td><td>USD 380 per tooth</td></tr>
<tr><td>10 E-max veneers</td><td>USD 3,800</td></tr>
<tr><td>20 E-max veneers (full smile)</td><td>USD 5,900</td></tr></tbody></table>
<p class="muted">See how these prices compare with the US in the <a href="{E_COST}">cost of veneers in Colombia</a>.</p></section>
<section><h2>What do I need to send before I travel?</h2>
<p>Before you travel you only need to send 3 photos of your smile taken with your phone and tell the doctor what you would like to change. X-rays are needed only in very specific cases. With that, Dr. Catalina tells you which material fits your case, how many teeth to treat and your price.</p></section>
<section><h2>Where should I stay in Medellín?</h2>
<p>The most practical area to stay is El Poblado, where the office is located. The Ibis Medellín hotel is 300 m from the office, so you can walk to every appointment. The office is at {ADDRESS}, Colombia, and the doctor attends patients in English and Spanish.</p></section>
<section><h2>What happens after I fly home?</h2>
<p>After you fly home, your follow-up with Dr. Catalina Beltrán is done by video call, so you do not need to travel again for a check-up. Keep caring for your veneers like natural teeth: daily hygiene, regular check-ups and a night guard if you clench or grind your teeth.</p></section>
<section><h2>Who has already traveled for their smile?</h2>
<p>Patients from the United States, France, Italy and Manizales, in Colombia, have traveled to Medellín for their smile design with Dr. Catalina. In the video, a patient from the United States sees his new smile for the first time at the office in El Poblado. More cases are in our <a href="{E_BA}">veneers before and after</a> gallery.</p>
{VIDEO_EN}{PATIENTS_EN}</section>
<section><h2>Who will treat me?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, licensed in Colombia since 2011, sees patients at her office in El Poblado, Medellín. She speaks with patients in English and Spanish and answers on WhatsApp.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("No-prep veneers", E_NP), ("Español", "/pacientes-internacionales/")]))

# ---------------- COMPOSITE VENEERS ----------------
COMP_FAQS = [
    ("How much do 4 composite veneers cost in Colombia?", "With Dr. Catalina Beltrán in Medellín, 4 composite veneers are USD 580, at USD 145 per tooth. The doctor tells you how many teeth you need after seeing 3 photos of your smile."),
    ("Can composite veneers be removed later?", "Yes. Composite veneers can be removed with a laser or with a dental handpiece, and you can move to E-max porcelain later."),
    ("Does Dr. Catalina speak English?", "Yes. Dr. Catalina and her team treat patients in English and Spanish, on WhatsApp and at the office."),
]
PAGES.append(dict(path=E_COMP, lang="en", alt="/diseno-de-sonrisa/carillas-de-resina/", crumb="Composite veneers in Colombia", updated="2026-12-23", schema_type="MedicalWebPage",
    title="Composite Veneers in Colombia: USD 145 per Tooth (2026)",
    desc="Composite veneers in Medellín, Colombia: USD 145 per tooth with no tooth reduction, lasting 5 to 7 years. Real case, US price comparison and trip length.",
    h1="Composite veneers in Colombia",
    lead=("Composite veneers are thin, tooth-colored resin veneers that cover each tooth to change its shape, size and color. "
          "With Dr. Catalina Beltrán, at her office in El Poblado, Medellín, they cost USD 145 per tooth, are placed with no tooth reduction and are the lower-investment way to get a full smile makeover."),
    wa=wa_en("composite veneers"), faqs=COMP_FAQS, image="/img/composite-veneers-colombia-after-case-3.webp",
    body=f"""<section><h2>How much do composite veneers cost in Colombia?</h2>
<p>With Dr. Catalina Beltrán in Medellín, composite veneers cost USD 145 per tooth in December 2026. The total depends on how many teeth you show when you smile: 6 veneers are USD 870 and 10 are USD 1,450. The doctor confirms your exact number of teeth for free on WhatsApp.</p>
<table><thead><tr><th>Teeth</th><th>Composite (USD 145 per tooth)</th></tr></thead><tbody>
<tr><td>4</td><td>USD 580</td></tr><tr><td>6</td><td>USD 870</td></tr><tr><td>8</td><td>USD 1,160</td></tr><tr><td>10</td><td>USD 1,450</td></tr><tr><td>12</td><td>USD 1,740</td></tr></tbody></table>
<p class="muted">Calculated at the per-tooth price as of December 2026. The price includes assessment and digital design, a cleaning beforehand and video follow-up. Flights and hotel are not included.</p></section>
<section><h2>A real composite smile design</h2>
<p>This patient traveled from the United States to Medellín for a composite smile design with Dr. Catalina Beltrán: 12 teeth, 6 upper and 6 lower, published with his permission.</p>
{ba("caso3", False)}<p>Compare it with porcelain results in our <a href="{E_BA}">veneers before and after</a> gallery.</p></section>
<section><h2>How do composite veneer prices compare with the US?</h2>
<p>A composite veneer costs USD 145 with Dr. Catalina in Medellín, compared with USD 250 to 1,500 per tooth in the US according to MedicineNet. On 10 teeth, that is USD 1,450 in Medellín versus USD 2,500 to 15,000 at published US rates, before flights and hotel.</p>
<table><thead><tr><th>Teeth</th><th>US (published range)</th><th>Dr. Catalina, Medellín</th></tr></thead><tbody>
<tr><td>1</td><td>USD 250–1,500</td><td>USD 145</td></tr><tr><td>10</td><td>USD 2,500–15,000</td><td>USD 1,450</td></tr></tbody></table>
<p class="muted">US range: <a href="https://www.medicinenet.com/how_much_do_teeth_veneers_cost/article.htm" rel="noopener">MedicineNet, “How Much Do Teeth Veneers Cost?”</a>, accessed December 23, 2026. See all prices in the <a href="{E_COST}">cost of veneers in Colombia</a>.</p></section>
<section><h2>Composite or porcelain veneers: which is better?</h2>
<p>E-max porcelain lasts longer and keeps its color; composite costs less than half and can be touched up. Porcelain is better if durability matters most. Composite is better for a full makeover with a lower investment, or to try a design before moving to porcelain.</p>
<table><thead><tr><th></th><th>Composite</th><th>E-max porcelain</th></tr></thead><tbody>
<tr><td>Price per tooth</td><td>USD 145</td><td>USD 380</td></tr>
<tr><td>Durability</td><td>5 to 7 years on average, up to 10 with care</td><td>10 to 20 years, or more with care</td></tr>
<tr><td>Color over time</td><td>Can stain with coffee or wine</td><td>Keeps its color</td></tr>
<tr><td>If it chips</td><td>Can be touched up</td><td>The piece is replaced</td></tr>
<tr><td>Tooth reduction</td><td>None</td><td>None</td></tr></tbody></table>
<p>Both are placed <a href="{E_NP}">with no tooth reduction</a>. For porcelain prices, durability and results, see <a href="{E_EMAX}">E-max veneers in Colombia</a>.</p></section>
<section><h2>What are the pros and cons of composite veneers?</h2>
<p>The pros of composite veneers are that they cost less than half as much as porcelain, are placed with no tooth reduction and can be touched up. The cons are that they last less, are less resistant than porcelain and can stain with dark drinks, so they need polishing at check-ups.</p>
<table><thead><tr><th>Pros</th><th>Cons</th></tr></thead><tbody>
<tr><td>Lower investment: USD 145 per tooth</td><td>Last less: 5 to 7 years, up to 10 with care</td></tr>
<tr><td>No tooth reduction</td><td>Less resistant than porcelain</td></tr>
<tr><td>Can be touched up if damaged</td><td>Can stain like natural teeth, with coffee or wine</td></tr>
<tr><td>Can be removed and replaced with porcelain later</td><td>Need polishing at check-ups</td></tr></tbody></table></section>
<section><h2>How long does the trip to Medellín take?</h2>
<p>Composite veneers with Dr. Catalina are done in one trip of at least 4 days to Medellín. Before you travel, you send 3 photos of your smile on WhatsApp, get a free assessment and know your price. X-rays are needed only in very specific cases.</p>
<ol><li>Send 3 photos of your smile on WhatsApp and get a free assessment.</li>
<li>The doctor tells you how many teeth to treat and confirms your price.</li>
<li>Travel to Medellín for at least 4 days; the office is in El Poblado.</li>
<li>Your first follow-up after you fly home is by video call.</li></ol></section>
<section><h2>How do you care for composite veneers?</h2>
<p>Composite veneers are cared for like natural teeth, with polishing at the check-ups the doctor recommends:</p>
<ul><li>Brush and floss every day.</li><li>Have them polished at your check-ups.</li><li>Go easy on coffee and wine.</li><li>Do not bite hard objects.</li></ul>
<p>Whitening does not lighten composite, so if you want whiter teeth, the best time for <a href="{E_WHITE}">teeth whitening in Medellín</a> is before your veneers, to choose the final shade.</p></section>
<section><h2>Who places your veneers?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, places every veneer herself at her office in El Poblado, Medellín, and treats patients in English and Spanish.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST), ("Español", "/diseno-de-sonrisa/carillas-de-resina/")]))

# ---------------- TEETH WHITENING ----------------
WHITE_FAQS = [
    ("Can I whiten my teeth at home without supervision?", "It is not recommended. Used the wrong way, whitening products can cause sensitivity and damage the enamel. That is why Dr. Catalina assesses you first and follows the process before, during and after."),
    ("Does whitening remove stains caused by medication?", "No. Whitening has no effect on stains caused by medication or on stains of genetic origin."),
    ("Does Dr. Catalina speak English?", "Yes. Dr. Catalina and her team treat patients in English and Spanish, on WhatsApp and at the office in El Poblado."),
]
PAGES.append(dict(path=E_WHITE, lang="en", alt="/blanqueamiento-dental-medellin/", crumb="Teeth whitening in Medellín", updated="2026-12-25", schema_type="MedicalWebPage",
    title="Teeth Whitening in Medellín: COP 650,000 in One Visit",
    desc="In-office teeth whitening in El Poblado, Medellín: COP 650,000 with a cleaning and 2 sessions the same day. Free photo assessment on WhatsApp.",
    h1="Teeth whitening in Medellín",
    lead=("In-office teeth whitening lightens the color of your natural teeth under professional supervision. "
          "With Dr. Catalina Beltrán, at her office in El Poblado, Medellín, it costs COP 650,000, includes a dental cleaning and is done in 2 sessions on the same day, so it fits into a short stay in the city."),
    wa=wa_en("teeth whitening"), faqs=WHITE_FAQS,
    body=f"""<section><h2>How much does teeth whitening cost in Medellín?</h2>
<p>In-office teeth whitening with Dr. Catalina Beltrán costs COP 650,000 in December 2026. The price includes a dental cleaning beforehand and 2 whitening sessions, both done on the same day at the office in El Poblado. The first assessment, with 3 photos of your smile on WhatsApp, is free.</p>
<table><thead><tr><th>Item</th><th>Details</th></tr></thead><tbody>
<tr><td>Price</td><td>COP 650,000</td></tr>
<tr><td>Includes</td><td>Dental cleaning and 2 whitening sessions</td></tr>
<tr><td>Time</td><td>One visit: both sessions are done the same day</td></tr>
<tr><td>Assessment</td><td>Free, with 3 photos of your smile on WhatsApp</td></tr>
<tr><td>Payment</td><td>Cash, bank transfer or card</td></tr>
</tbody></table>
<p class="muted">Price as of December 2026, in Colombian pesos. If you would like the amount in US dollars, ask on WhatsApp.</p></section>
<section><h2>Can I get my teeth whitened while visiting Medellín?</h2>
<p>Yes. The treatment takes a single visit, because the cleaning and both whitening sessions are done on the same day. Send 3 photos of your smile on WhatsApp before your trip or as soon as you arrive: the doctor tells you if you are a candidate and what result to expect, and you book your visit.</p>
<ol><li>Send 3 photos of your smile on WhatsApp for a free assessment.</li>
<li>The doctor confirms whether whitening suits you and what result to expect.</li>
<li>Come to the office in El Poblado for the cleaning and the 2 sessions, all in one day.</li></ol>
<p>The office is at {ADDRESS}, open Monday to Friday from 7:00 to 21:00, Saturday from 7:00 to 17:30 and Sunday from 7:00 to 14:00.</p></section>
<section><h2>Why do teeth whitening prices vary so much between clinics?</h2>
<p>Prices vary because each clinic includes different things. When you compare, check whether the price includes the cleaning, how many sessions it covers, whether the assessment is charged separately and whether the whitening is done at the office under supervision or at home.</p>
<ul><li><strong>Cleaning:</strong> some clinics charge it separately; here it is included.</li>
<li><strong>Sessions:</strong> a price for one session is not comparable with one that includes two.</li>
<li><strong>Assessment:</strong> here the first review with photos is free.</li>
<li><strong>Visible restorations:</strong> whitening does not lighten crowns, veneers or fillings, so it is worth checking them at the assessment.</li></ul></section>
<section><h2>How does in-office teeth whitening work?</h2>
<p>Whitening breaks the stains in the tooth into smaller fragments, so the color looks lighter. Dr. Catalina first confirms you are a candidate, then does a dental cleaning and the 2 whitening sessions, using desensitizing products before, during and after the treatment.</p>
<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/bUBDaLC4lJk?rel=0" title="In-office teeth whitening with Dr. Catalina Beltrán" width="560" height="315" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe></div></section>
<section><h2>How many shades whiter will my teeth get?</h2>
<p>It depends on the base color of your teeth. Yellow teeth are very likely to get an excellent result; brown teeth change a little less, by one to one and a half shades; and gray teeth rarely improve. The doctor tells you what to expect after seeing your photos.</p>
<table><thead><tr><th>Base color</th><th>What to expect</th></tr></thead><tbody>
<tr><td>Yellow</td><td>An excellent result is very likely</td></tr>
<tr><td>Brown</td><td>A smaller change: one to one and a half shades</td></tr>
<tr><td>Gray</td><td>Improvement is very rare</td></tr>
<tr><td>Genetic or medication stains</td><td>Whitening has no effect</td></tr>
</tbody></table></section>
<section><h2>How long does teeth whitening last?</h2>
<p>The result of teeth whitening lasts between 1 and 3 years on average. It is not a permanent treatment: how long it holds depends on your habits, especially how often you have dark drinks. Following the aftercare indications below, and avoiding whitening on your own, helps the result last longer.</p></section>
<section><h2>Does teeth whitening cause sensitivity?</h2>
<p>It can. Used the wrong way, the product can cause sensitivity and damage the enamel, which is why desensitizing products are used before, during and after the treatment. In some cases sensitivity means the whitening has to be stopped, although in certain situations it can be treated.</p></section>
<section><h2>Who can get teeth whitening?</h2>
<p>Not everyone is a candidate, so there is always an assessment first. Whitening only works on natural teeth with no other materials on them: it does not change the color of crowns, veneers or other restorations, and it has no effect on genetic or medication stains.</p></section>
<section><h2>What should I avoid after teeth whitening?</h2>
<p>After whitening, avoid dark drinks and any food that causes you sensitivity, and keep using the desensitizer the doctor recommends. The result lasts 1 to 3 years on average and depends on your habits, so these are the indications Dr. Catalina gives her patients after the treatment:</p>
<ul><li>No dark drinks.</li>
<li>Avoid food that causes sensitivity right after the procedure.</li>
<li>Keep using the desensitizer the doctor recommends.</li>
<li>Do not whiten on your own without professional supervision.</li></ul></section>
<section><h2>Teeth whitening or veneers?</h2>
<p>Whitening lightens the color but does not change the shape or size of your teeth. If you also want to change the shape, a smile design with <a href="{E_COMP}">composite veneers</a> or <a href="{E_VEN}">E-max porcelain veneers</a> is the better fit, and if you are getting veneers, it helps to whiten first so you can choose the final shade.</p>
<p>Dr. Catalina places veneers <a href="{E_NP}">with no tooth reduction</a>. See the <a href="{E_COST}">cost of veneers in Colombia</a> to compare.</p></section>
<section><h2>Who does the whitening?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, licensed in Colombia since 2011, does the whitening herself at her office in El Poblado, Medellín. She reviews your photos personally, treats patients in English and Spanish, and tells you what result to expect before you book.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST), ("Español", "/blanqueamiento-dental-medellin/")]))

# ---------------- BEFORE AND AFTER ----------------
BA_FAQS = [
    ("Are these real patients?", "Yes. Every case on this page is a real patient of Dr. Catalina Beltrán in Medellín, published with the patient's permission."),
    ("How long do the results last?", "E-max porcelain veneers last 10 to 20 years, or more with proper care, and keep their color. Composite veneers last 5 to 7 years on average and up to 10 with care."),
    ("Does Dr. Catalina speak English?", "Yes. Dr. Catalina and her team treat patients in English and Spanish, on WhatsApp and at the office in El Poblado."),
]
PAGES.append(dict(path=E_BA, lang="en", alt="/antes-y-despues/", crumb="Veneers before and after", updated="2026-12-29", schema_type="MedicalWebPage",
    title="Veneers Before and After in Colombia: 4 Real Cases",
    desc="Real before and after photos of veneers in Medellín, Colombia: no-prep E-max porcelain and composite, with the number of teeth and price of each case.",
    h1="Veneers before and after in Colombia",
    lead=("These are real, unretouched before and after results of veneers by Dr. Catalina Beltrán at her office in El Poblado, Medellín, published with each patient's permission. "
          "For each case you see the treatment and, where it applies, the material, the number of teeth and what a treatment like it costs at current prices, so you can compare with your own smile."),
    wa=wa_en("before and after"), faqs=BA_FAQS, image="/img/20-e-max-veneers-after-full-smile-case-5.webp",
    body=f"""<section><h2>What do veneers look like before and after?</h2>
<p>Veneers change the shape, size and color of the teeth you show when you smile, designed around your face. The four cases below are real patients of Dr. Catalina in Medellín: one smile design, one with 6 E-max porcelain veneers, one full smile of 20 E-max porcelain veneers and one with composite.</p>
<table><thead><tr><th>Case</th><th>Treatment</th><th>Material</th><th>Patient from</th></tr></thead><tbody>
<tr><td>Case 2</td><td>6 upper veneers, no tooth reduction</td><td><a href="{E_EMAX}">E-max porcelain</a></td><td>France</td></tr>
<tr><td>Case 3</td><td>Full smile: 20 veneers, upper and lower</td><td>E-max Press porcelain</td><td>—</td></tr>
<tr><td>Case 4</td><td>12 teeth, 6 upper and 6 lower</td><td><a href="{E_COMP}">Composite</a></td><td>United States</td></tr></tbody></table></section>
<section><h2>Are these before and after photos retouched?</h2>
<p>No. Every before and after photo on this page is real and unretouched: it shows each patient's teeth as they are, with no editing, in cases by Dr. Catalina Beltrán in Medellín. The photos are published with each patient's permission, so you can compare your own smile with real cases. Results vary from case to case.</p></section>
<section><h2>Case 1: smile design in Medellín</h2>
<p>A real smile design by Dr. Catalina Beltrán in Medellín: the shape, size and color of the teeth change in proportion to the patient's face, so the new smile looks like their own and not like a set of identical teeth.</p>
{ba("caso1", False)}</section>
<section><h2>Case 2: 6 no-prep E-max porcelain veneers</h2>
<p>This patient traveled from France for 6 upper E-max porcelain veneers placed with no tooth reduction. The side view shows how the porcelain follows the natural line of the teeth. At December 2026 prices, 6 E-max veneers cost USD 2,280.</p>
{ba("caso2b", False)}</section>
<section><h2>Case 3: full smile with 20 E-max porcelain veneers</h2>
<p>A full smile of 20 E-max Press porcelain veneers covers the teeth you show when you smile, upper and lower, which changes the smile in proportion to the whole face. With Dr. Catalina, a full smile of 20 porcelain veneers costs USD 5,900, about USD 295 per tooth.</p>
{ba("caso5", False)}</section>
<section><h2>Case 4: composite veneers on 12 teeth</h2>
<p>This patient traveled from the United States for a composite smile design on 12 teeth, 6 upper and 6 lower. Composite is the lower-investment option: at USD 145 per tooth, 12 composite veneers cost USD 1,740 at December 2026 prices.</p>
{ba("caso3", False)}</section>
<section><h2>Are teeth shaved down before veneers?</h2>
<p>With Dr. Catalina, no. She places both E-max porcelain and composite veneers with no tooth reduction, so your natural teeth are not shaved down and stay underneath. That is why there is no drilling or anesthesia in the cases above. <a href="{E_NP}">Read how no-prep veneers work</a>.</p></section>
<section><h2>What would a treatment like these cost today?</h2>
<p>At December 2026 prices, a treatment like each case costs between USD 1,740 and USD 5,900, depending on the material and the number of teeth. E-max porcelain is USD 380 per tooth and composite USD 145 per tooth; a full smile of 20 porcelain veneers has a special price of USD 5,900.</p>
<table><thead><tr><th>Treatment like</th><th>Material</th><th>Price</th></tr></thead><tbody>
<tr><td>Case 2: 6 upper veneers</td><td>E-max porcelain</td><td>USD 2,280</td></tr>
<tr><td>Case 3: 20 veneers</td><td>E-max porcelain</td><td>USD 5,900</td></tr>
<tr><td>Case 4: 12 veneers</td><td>Composite</td><td>USD 1,740</td></tr></tbody></table>
<p class="muted">Calculated at the per-tooth prices as of December 2026; they are not what each patient paid. Flights and hotel are not included. See the full <a href="{E_COST}">cost of veneers in Colombia</a>.</p></section>
<section><h2>What is it like to see your new smile for the first time?</h2>
<p>This patient traveled from the United States to Medellín for his smile design with Dr. Catalina. The video shows him at the office in El Poblado, at the end of his treatment, when he sees his new smile for the first time, which no photo can fully capture.</p>
{VIDEO_EN}</section>
<section><h2>How do I find out what my result could be?</h2>
<p>You start with a free assessment on WhatsApp, without traveling. You send 3 photos of your smile, the doctor tells you which option suits you, how many teeth to treat and your price, and designs your smile digitally before you book a trip of at least 4 days to Medellín.</p>
<ol><li>Send 3 photos of your smile on WhatsApp.</li>
<li>Get your recommendation and your fixed price.</li>
<li>Travel to Medellín for at least 4 days; your first follow-up after you fly home is by video call.</li></ol>
<p class="note">Results vary from case to case. The doctor tells you what is possible in yours after seeing your photos.</p></section>
<section><h2>Who did these cases?</h2>
<p><a href="{E_DRA}">Dr. Catalina Beltrán</a>, a cosmetic dentist with 15 years of experience, licensed in Colombia since 2011, did every case on this page herself at her office in El Poblado, Medellín. She reviews each patient's photos herself and treats patients in English and Spanish.</p>
{DOCTOR_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST), ("Español", "/antes-y-despues/")]))

COST_FAQS = [
    ("How much is 20 veneers in Colombia?", "With Dr. Catalina Beltrán in Medellín, a full smile of 20 E-max porcelain veneers is USD 5,900, about USD 295 per tooth. Bought one by one, 20 veneers would be USD 7,600."),
    ("Is it cheaper to get veneers in Colombia?", "Yes. Published US ranges are USD 925–2,500 per porcelain veneer (MedicineNet); in Medellín with Dr. Catalina, E-max porcelain veneers are USD 380 each."),
    ("Can I get veneers for $5,000?", "Yes. 10 E-max porcelain veneers for the upper smile are USD 3,800. A full smile of 20 porcelain veneers is USD 5,900."),
    ("What is included in the price?", "Assessment and digital design, veneers with no tooth reduction, a cleaning beforehand and video follow-up once you are home. Flights and hotel are not included."),
    ("Why do veneer prices vary so much between clinics?", "Material (composite or porcelain), porcelain brand, number of teeth, any treatment needed beforehand, and whether design and follow-up are included. Always ask what the price includes and whether it is fixed."),
]
PAGES.append(dict(path=E_COST, lang="en", alt="/precio-diseno-de-sonrisa-colombia/", crumb="Cost of veneers in Colombia",
    title="Cost of Veneers in Colombia (2026): Real Prices in Medellín",
    desc="Cost of veneers in Colombia: E-max porcelain USD 380 per tooth, composite USD 145, 20 veneers USD 5,900. What is included and how it compares with the US.",
    h1="Cost of veneers in Colombia",
    lead=("In Medellín, with Dr. Catalina Beltrán, a full smile of 20 E-max porcelain veneers costs USD 5,900, about USD 295 per tooth. "
          "A single porcelain veneer is USD 380 and a composite veneer USD 145, with a fixed price before you travel."),
    wa=wa_en("prices"), faqs=COST_FAQS,
    body=f"""<section><h2>2026 reference prices</h2><p>In 2026, with Dr. Catalina Beltrán in Medellín, an E-max porcelain veneer costs USD 380 per tooth, a composite veneer USD 145 and a full smile of 20 porcelain veneers USD 5,900.</p>{PRICE_TABLE_EN}<p>See what an E-max smile looks like and how long it lasts in <a href="{E_EMAX}">E-max veneers in Colombia</a>.</p><p class="muted">Prices as of December 2026. Your exact price depends on how many teeth you need; the doctor confirms it for free on WhatsApp.</p></section>
<section><h2>How do prices in Colombia compare with the US?</h2>
<p>A porcelain veneer costs USD 380 with Dr. Catalina in Medellín, compared with USD 925–2,500 in the US according to MedicineNet. A composite veneer costs USD 145, compared with USD 250–1,500.</p>
<table><thead><tr><th>Treatment</th><th>US (published range)</th><th>Dr. Catalina, Medellín</th></tr></thead><tbody>
<tr><td>Porcelain veneer</td><td>USD 925–2,500</td><td>USD 380</td></tr><tr><td>Composite veneer</td><td>USD 250–1,500</td><td>USD 145</td></tr></tbody></table>
<p class="muted">US ranges: <a href="https://www.medicinenet.com/how_much_do_teeth_veneers_cost/article.htm" rel="noopener">MedicineNet, “How Much Do Teeth Veneers Cost?”</a>, accessed {fecha_en(UPDATED)}.</p></section>
<section><h2>What's included?</h2><p>To see what these prices buy, look at real <a href="{E_BA}">veneers before and after</a> cases. The price includes assessment and digital design, <a href="{E_NP}">veneers with no tooth reduction</a>, a cleaning beforehand and video follow-up. Flights and hotel are not included.</p>{INCLUDES_EN}<p>We recommend the Ibis Medellín, 300 m from the office. Read the full <a href="{E_TRIP}">guide to dental tourism in Medellín</a>.</p><p>Teeth whitening costs COP 650,000: <a href="{E_WHITE}">see teeth whitening in Medellín</a>.</p></section>
<section><h2>How long does the trip take?</h2><p>One trip of at least 4 days. <a href="{E_TRIP}">See how to plan your dental trip</a>, or see the full price table for <a href="{E_COMP}">composite veneers in Colombia</a>.</p><p>Only want a lighter color? <a href="{E_WHITE}">Teeth whitening in Medellín</a> costs COP 650,000 with a cleaning included and takes one visit.</p></section>""",
    related=[("Veneers in Medellín", E_VEN), ("About Dr. Catalina", E_DRA), ("Español", "/precio-diseno-de-sonrisa-colombia/")]))

PAGES.append(dict(path=E_DRA, lang="en", alt="/dra-catalina-beltran/", crumb="Dr. Catalina Beltrán", schema_type="ProfilePage", byline=False,
    title="Dr. Catalina Beltrán | Cosmetic Dentist, Medellín, Colombia",
    desc="Dr. Catalina Beltrán: cosmetic dentist with 15 years of experience, licensed in Colombia since 2011. Office in El Poblado, Medellín. English spoken.",
    h1="Dr. Catalina Beltrán",
    lead="Dr. Catalina Beltrán is a dentist with 15 years of experience, licensed in Colombia's national health registry (RETHUS) since 2011 and a specialist in Cosmetic Dentistry. She treats every patient personally at her office in El Poblado, Medellín.",
    wa=wa_en("Dr. profile"), image="/img/dr-catalina-beltran-cosmetic-dentist-medellin.webp",
    body=f"""<img src="/img/dr-catalina-beltran-cosmetic-dentist-medellin.webp" width="900" height="1200" alt="Dr. Catalina Beltrán, cosmetic dentist" style="max-width:360px;border-radius:16px;margin:18px 0">
<section><h2>Training</h2><p>Dr. Catalina Beltrán is a dentist with an emphasis in surgical sciences, a specialist in Cosmetic Dentistry and licensed in Colombia's RETHUS since 2011.</p><table><tbody>
<tr><td>Dentist with an emphasis in surgical sciences</td><td>Colegio Odontológico Colombiano</td></tr>
<tr><td>Specialist in Cosmetic Dentistry</td><td>Federación Odontológica Colombiana</td></tr>
<tr><td>Postgraduate degree in Healthcare Auditing and Quality Assurance</td><td>Universidad EAN</td></tr>
<tr><td>License</td><td>RETHUS (Colombia), since 2011</td></tr></tbody></table></section>
<section><h2>How she works</h2><p>She reviews each patient's photos herself, designs the smile around the face, skin tone and bite, and gives a fixed price before any work starts. She places <a href="/en/no-prep-veneers/">veneers with no tooth reduction</a> and speaks English and Spanish.</p></section>
<section><h2>Patients</h2><p>Patients from the United States, Italy and other parts of Colombia have had their smile design with Dr. Catalina Beltrán in Medellín.</p>{PATIENTS_EN}</section>""",
    related=[("Veneers in Medellín", E_VEN), ("Cost of veneers in Colombia", E_COST)]))

# Image for sharing (og:image) and main image of each page (build.py turns it into an ImageObject)
OG_EN = {
    E_VEN: dict(updated="2026-12-31", og="/img/og-veneers-medellin.jpg", image="/img/veneers-medellin-after-case-1.webp",
                og_alt="Before and after veneers with Dr. Catalina Beltrán in Medellín, Colombia"),
    E_COST: dict(updated="2026-11-16", og="/img/og-cost-of-veneers-colombia.jpg",
                 og_alt="Before and after E-max porcelain veneers and the price per tooth in Medellín, Colombia",
                 image_caption="The same smile after smile design with Dr. Catalina Beltrán in Medellín"),
    E_DRA: dict(og="/img/og-dr-catalina-beltran.jpg", og_alt="Dr. Catalina Beltrán, cosmetic dentist in Medellín, Colombia"),
}
for _p in PAGES:
    _p.update(OG_EN.get(_p["path"], {}))

for _p in PAGES:
    if _p["path"] == E_DRA:
        _p["updated"] = "2026-11-16"
