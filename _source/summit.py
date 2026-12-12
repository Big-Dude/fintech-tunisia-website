"""Fintech Tunisia Summit 2027 page (EN/FR/AR): save the date, programme themes, sponsorship tiers, interest form."""
import html
E = html.escape

DATE_ISO = "2027-09-23"
BOOK = "https://calendar.app.google/ZV2EjQq7Xezqn1Nw7"
TIERS = [("title", 60000, 18000, 1), ("platinum", 35000, 10500, 2), ("gold", 20000, 6000, 4), ("silver", 10000, 3000, 6), ("startup", 2500, 750, 10)]

T = {
 "en": {
  "nav": "Summit", "title": "Fintech Tunisia Summit 2027 | 23 September, Tunis",
  "desc": "Fintech Tunisia Summit 2027: one day for banks, payment institutions, neobanks, remittance players, insurtechs, startups and regulators. Thursday 23 September 2027, Tunis.",
  "eyebrow": "Save the date · First edition", "h1": "Fintech Tunisia Summit 2027",
  "when": "Thursday 23 September 2027", "where": "Tunis, Les Berges du Lac (venue to be announced)",
  "lead": "The first event dedicated to everyone who moves money in Tunisia: banks, payment institutions, neobanks, wallets, remittance companies, insurers, fintech startups, investors and regulators. One day, one room.",
  "cta1": "Become a sponsor", "cta2": "Register your interest", "book": "Book a 20-min call",
  "facts": [("1 day", "keynotes, panels, pitches and awards"), ("400", "decision makers expected"), ("40+", "speakers"), ("3 languages", "French, Arabic and English")],
  "who_h": "Who should attend", "who": ["Banks and digital banking teams", "Payment institutions and e-wallets", "Neobanks and fintech startups", "Money transfer and remittance companies", "Insurers and insurtechs", "Telecom operators", "Investors and VCs", "Regulators and public bodies", "Tunisians abroad working in finance"],
  "themes_h": "Programme themes", "themes_lead": "The draft programme, to be confirmed with speakers.",
  "themes": [("From cash to wallets", "Mobile payments, interoperability and the TunPay label."), ("Banks and neobanks", "Digital accounts, cards and the next digital customer."), ("Diaspora remittances", "Cost, speed and trust for money sent home."), ("Regulation", "Circular 2026-10, the exchange code reform and open finance."), ("Insurtech, credit and AI", "Scoring, embedded insurance and AI in financial services."), ("Startups and investment", "A pitch competition and the Fintech Tunisia Awards.")],
  "formats_h": "On the day", "formats": [("Main stage", "Keynotes, panels and fireside chats, livestreamed."), ("B2B meetings", "Pre-booked one-to-one meetings."), ("Demo area", "Sponsor stands and a startup alley."), ("Awards", "The first Fintech Tunisia Awards and evening reception.")],
  "sp_h": "Sponsorship", "sp_lead": "Limited packages for companies that want to meet the Tunisian fintech ecosystem. Prices exclude VAT.",
  "tiers": {"title": "Title partner", "platinum": "Platinum", "gold": "Gold", "silver": "Silver", "startup": "Startup booth"}, "avail": "available",
  "sp_more": "Request the full sponsorship deck with benefits, à la carte options and the venue plan.",
  "venue_h": "Venue", "venue": "The summit will take place in Les Berges du Lac, Tunis' business district, close to most bank head offices. The venue will be announced once confirmed.",
  "form_h": "Register your interest", "form_lead": "Sponsors, speakers, startups, media and attendees: leave your details and we will contact you first.",
  "name": "Full name", "email": "Email", "company": "Company", "role": "I am interested in", "choose": "Choose…",
  "roles": [("sponsor", "Sponsoring"), ("speaker", "Speaking"), ("startup", "Startup pitch or booth"), ("attend", "Attending"), ("media", "Media partnership"), ("other", "Something else")],
  "message": "Message (optional)", "verify": "Quick check: what is", "verify_ph": "Your answer", "verify_err": "That answer is not right, please try again.",
  "send": "Send", "ok": "Thank you, we have received your details and will get back to you. Want to talk sooner? Book a 20-minute call below.", "err": "Something went wrong, please try again.",
  "faq_h": "Questions", "faq": [("When is the Fintech Tunisia Summit 2027?", "Thursday 23 September 2027, in Tunis (Les Berges du Lac). The exact venue will be announced on this page."), ("Who organises it?", "Fintech Tunisia, the independent trilingual media covering fintech, payments and banking in Tunisia."), ("How can my company sponsor?", "Fill in the form above and choose Sponsoring, or write to hello@fintechtunisia.com. We will send the sponsorship deck."), ("Will tickets be sold?", "Yes. Ticket sales will open in spring 2027, with early-bird prices and free passes for regulators, press and selected guests.")],
 },
 "fr": {
  "nav": "Summit", "title": "Fintech Tunisia Summit 2027 | 23 septembre, Tunis",
  "desc": "Fintech Tunisia Summit 2027 : une journée pour les banques, établissements de paiement, néobanques, acteurs du transfert d'argent, insurtechs, startups et régulateurs. Jeudi 23 septembre 2027, Tunis.",
  "eyebrow": "Save the date · Première édition", "h1": "Fintech Tunisia Summit 2027",
  "when": "Jeudi 23 septembre 2027", "where": "Tunis, Les Berges du Lac (lieu à confirmer)",
  "lead": "Le premier événement dédié à tous ceux qui font circuler l'argent en Tunisie : banques, établissements de paiement, néobanques, portefeuilles mobiles, sociétés de transfert, assureurs, startups fintech, investisseurs et régulateurs. Une journée, une salle.",
  "cta1": "Devenir sponsor", "cta2": "Manifester votre intérêt", "book": "Réserver un appel de 20 min",
  "facts": [("1 journée", "keynotes, panels, pitchs et awards"), ("400", "décideurs attendus"), ("40+", "intervenants"), ("3 langues", "français, arabe et anglais")],
  "who_h": "Pour qui", "who": ["Banques et équipes digitales", "Établissements de paiement et wallets", "Néobanques et startups fintech", "Sociétés de transfert d'argent", "Assureurs et insurtechs", "Opérateurs télécoms", "Investisseurs et fonds", "Régulateurs et institutions publiques", "Tunisiens de l'étranger dans la finance"],
  "themes_h": "Thèmes du programme", "themes_lead": "Programme provisoire, à confirmer avec les intervenants.",
  "themes": [("Du cash au wallet", "Paiement mobile, interopérabilité et label TunPay."), ("Banques et néobanques", "Comptes digitaux, cartes et le client digital de demain."), ("Transferts de la diaspora", "Coût, rapidité et confiance des envois d'argent."), ("Réglementation", "Circulaire 2026-10, réforme du code des changes et open finance."), ("Insurtech, crédit et IA", "Scoring, assurance intégrée et IA dans les services financiers."), ("Startups et investissement", "Un concours de pitchs et les Fintech Tunisia Awards.")],
  "formats_h": "Le jour J", "formats": [("Scène principale", "Keynotes, panels et fireside chats, diffusés en direct."), ("Rendez-vous B2B", "Rencontres individuelles réservées à l'avance."), ("Espace démo", "Stands des sponsors et allée des startups."), ("Awards", "Les premiers Fintech Tunisia Awards et cocktail du soir.")],
  "sp_h": "Sponsoring", "sp_lead": "Des packages en nombre limité pour les entreprises qui veulent rencontrer l'écosystème fintech tunisien. Prix hors TVA.",
  "tiers": {"title": "Partenaire titre", "platinum": "Platinum", "gold": "Gold", "silver": "Silver", "startup": "Stand startup"}, "avail": "disponible(s)",
  "sp_more": "Demandez le dossier de sponsoring complet : avantages, options à la carte et plan du lieu.",
  "venue_h": "Lieu", "venue": "Le summit aura lieu aux Berges du Lac, le quartier d'affaires de Tunis, à proximité de la plupart des sièges bancaires. Le lieu sera annoncé dès sa confirmation.",
  "form_h": "Manifester votre intérêt", "form_lead": "Sponsors, intervenants, startups, médias et participants : laissez vos coordonnées, nous vous contacterons en priorité.",
  "name": "Nom complet", "email": "E-mail", "company": "Entreprise", "role": "Je suis intéressé(e) par", "choose": "Choisir…",
  "roles": [("sponsor", "Le sponsoring"), ("speaker", "Une intervention"), ("startup", "Un pitch ou un stand startup"), ("attend", "La participation"), ("media", "Un partenariat média"), ("other", "Autre chose")],
  "message": "Message (facultatif)", "verify": "Vérification : combien font", "verify_ph": "Votre réponse", "verify_err": "Réponse incorrecte, merci de réessayer.",
  "send": "Envoyer", "ok": "Merci, nous avons bien reçu vos coordonnées et reviendrons vers vous. Envie d'en parler plus tôt ? Réservez un appel de 20 minutes ci-dessous.", "err": "Une erreur est survenue, merci de réessayer.",
  "faq_h": "Questions", "faq": [("Quand a lieu le Fintech Tunisia Summit 2027 ?", "Le jeudi 23 septembre 2027 à Tunis (Les Berges du Lac). Le lieu exact sera annoncé sur cette page."), ("Qui l'organise ?", "Fintech Tunisia, le média indépendant et trilingue consacré à la fintech, aux paiements et à la banque en Tunisie."), ("Comment sponsoriser l'événement ?", "Remplissez le formulaire ci-dessus en choisissant « Le sponsoring » ou écrivez à hello@fintechtunisia.com. Nous vous enverrons le dossier de sponsoring."), ("Y aura-t-il une billetterie ?", "Oui. La billetterie ouvrira au printemps 2027, avec des tarifs early bird et des invitations pour les régulateurs, la presse et des invités.")],
 },
 "ar": {
  "nav": "القمة", "title": "قمة Fintech Tunisia 2027 | 23 سبتمبر، تونس",
  "desc": "قمة Fintech Tunisia 2027: يوم واحد للبنوك ومؤسسات الدفع والبنوك الرقمية وشركات تحويل الأموال وشركات التأمين الرقمي والمؤسسات الناشئة والجهات التنظيمية. الخميس 23 سبتمبر 2027، تونس.",
  "eyebrow": "احجز الموعد · الدورة الأولى", "h1": "قمة Fintech Tunisia 2027",
  "when": "الخميس 23 سبتمبر 2027", "where": "تونس، ضفاف البحيرة (يُعلن عن المكان لاحقًا)",
  "lead": "أول حدث مخصص لكل من يحرّك المال في تونس: البنوك، ومؤسسات الدفع، والبنوك الرقمية، والمحافظ الإلكترونية، وشركات تحويل الأموال، وشركات التأمين، والمؤسسات الناشئة في التكنولوجيا المالية، والمستثمرين والجهات التنظيمية. يوم واحد، في قاعة واحدة.",
  "cta1": "كن راعيًا", "cta2": "سجّل اهتمامك", "book": "احجز مكالمة لمدة 20 دقيقة",
  "facts": [("يوم واحد", "كلمات رئيسية وجلسات حوارية وعروض وجوائز"), ("400", "صانع قرار متوقع"), ("+40", "متحدثًا"), ("3 لغات", "العربية والفرنسية والإنجليزية")],
  "who_h": "لمن هذه القمة", "who": ["البنوك وفرقها الرقمية", "مؤسسات الدفع والمحافظ الإلكترونية", "البنوك الرقمية والمؤسسات الناشئة", "شركات تحويل الأموال", "شركات التأمين والتأمين الرقمي", "مشغلو الاتصالات", "المستثمرون وصناديق رأس المال المخاطر", "الجهات التنظيمية والهيئات العمومية", "التونسيون بالخارج العاملون في المالية"],
  "themes_h": "محاور البرنامج", "themes_lead": "برنامج أولي، يُؤكَّد مع المتحدثين.",
  "themes": [("من النقد إلى المحفظة", "الدفع عبر الهاتف، والترابط، وعلامة TunPay."), ("البنوك والبنوك الرقمية", "الحسابات الرقمية والبطاقات وحريف المستقبل الرقمي."), ("تحويلات الجالية", "كلفة وسرعة وموثوقية الأموال المرسلة إلى تونس."), ("التشريعات", "المنشور 2026-10، وإصلاح مجلة الصرف، والمالية المفتوحة."), ("التأمين الرقمي والقروض والذكاء الاصطناعي", "التصنيف الائتماني، والتأمين المدمج، والذكاء الاصطناعي في الخدمات المالية."), ("المؤسسات الناشئة والاستثمار", "مسابقة عروض وجوائز Fintech Tunisia.")],
  "formats_h": "يوم القمة", "formats": [("المنصة الرئيسية", "كلمات رئيسية وجلسات حوارية، تُبث مباشرة."), ("لقاءات الأعمال", "لقاءات ثنائية تُحجز مسبقًا."), ("فضاء العروض", "أجنحة الرعاة وممر المؤسسات الناشئة."), ("الجوائز", "أول جوائز Fintech Tunisia وحفل استقبال مسائي.")],
  "sp_h": "الرعاية", "sp_lead": "باقات محدودة للشركات الراغبة في لقاء منظومة التكنولوجيا المالية التونسية. الأسعار دون احتساب الأداء على القيمة المضافة.",
  "tiers": {"title": "الشريك الرئيسي", "platinum": "بلاتيني", "gold": "ذهبي", "silver": "فضي", "startup": "جناح مؤسسة ناشئة"}, "avail": "متاح",
  "sp_more": "اطلب ملف الرعاية الكامل: المزايا، والخيارات الإضافية، ومخطط المكان.",
  "venue_h": "المكان", "venue": "تنعقد القمة في ضفاف البحيرة، الحي التجاري في تونس العاصمة، قرب أغلب المقرات البنكية. يُعلن عن المكان فور تأكيده.",
  "form_h": "سجّل اهتمامك", "form_lead": "رعاة ومتحدثون ومؤسسات ناشئة ووسائل إعلام ومشاركون: اتركوا بياناتكم وسنتواصل معكم أولًا.",
  "name": "الاسم الكامل", "email": "البريد الإلكتروني", "company": "الشركة", "role": "أنا مهتم بـ", "choose": "اختر…",
  "roles": [("sponsor", "الرعاية"), ("speaker", "المشاركة كمتحدث"), ("startup", "عرض أو جناح مؤسسة ناشئة"), ("attend", "الحضور"), ("media", "شراكة إعلامية"), ("other", "أمر آخر")],
  "message": "رسالة (اختياري)", "verify": "تحقق سريع: كم يساوي", "verify_ph": "إجابتك", "verify_err": "الإجابة غير صحيحة، يُرجى المحاولة مجددًا.",
  "send": "إرسال", "ok": "شكرًا، تلقّينا بياناتك وسنعود إليك قريبًا. هل تريد التحدث أسرع؟ احجز مكالمة لمدة 20 دقيقة أدناه.", "err": "حدث خطأ، يُرجى المحاولة مجددًا.",
  "faq_h": "أسئلة", "faq": [("متى تنعقد قمة Fintech Tunisia 2027؟", "يوم الخميس 23 سبتمبر 2027 في تونس (ضفاف البحيرة). يُعلن عن المكان بالتحديد في هذه الصفحة."), ("من ينظّم القمة؟", "Fintech Tunisia، الوسيلة الإعلامية المستقلة والثلاثية اللغة المتخصصة في التكنولوجيا المالية والدفع والبنوك في تونس."), ("كيف ترعى شركتي القمة؟", "املأ الاستمارة أعلاه واختر «الرعاية»، أو راسلنا على hello@fintechtunisia.com، وسنرسل إليك ملف الرعاية."), ("هل ستُباع تذاكر؟", "نعم. تُفتح التذاكر في ربيع 2027، بأسعار تفضيلية مبكرة ودعوات مجانية للجهات التنظيمية والصحافة وضيوف مختارين.")],
 },
}


def fmt(n, L):
    s = f"{n:,}"
    return s if L == "en" else s.replace(",", " ")


def build(B):
    for L in B.LANGS:
        _page(B, L)


def _page(B, L):
    t = T[L]; path = B.path_of(L, "summit"); page = B.Page(path)
    alt = {l: B.path_of(l, "summit") for l in B.LANGS}
    crumbs = [(B.T[L]["home"], B.path_of(L, "home")), (t["nav"], path)]
    ev = {"@context": "https://schema.org", "@type": "Event", "name": "Fintech Tunisia Summit 2027", "description": t["desc"],
          "startDate": DATE_ISO + "T08:30:00+01:00", "endDate": DATE_ISO + "T19:00:00+01:00",
          "eventStatus": "https://schema.org/EventScheduled", "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
          "location": {"@type": "Place", "name": "Les Berges du Lac, Tunis", "address": {"@type": "PostalAddress", "addressLocality": "Tunis", "addressRegion": "Les Berges du Lac", "addressCountry": "TN"}},
          "organizer": {"@type": "Organization", "name": B.SITE_NAME, "url": B.SITE + "/"}, "image": [f"{B.SITE}/{B.og_rel('summit', L)}"],
          "url": B.absu(path), "inLanguage": L}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    h = B.head(page, L, t["title"], t["desc"], path, alt, B.og_rel("summit", L), ld=[ev, B.crumbs_ld(crumbs), faq_ld])
    h += B.header(page, L, "summit", alt)
    facts = "".join(f'<div class="sm-fact"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in t["facts"])
    who = "".join(f'<span class="chip">{E(w)}</span>' for w in t["who"])
    themes = "".join(f'<div class="sm-card"><span class="sm-num">{i:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(t["themes"], 1))
    formats = "".join(f'<div class="sm-card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in t["formats"])
    tiers = "".join(f'<div class="sm-tier{" sm-top" if k == "title" else ""}"><span class="sm-av">{n} {t["avail"]}</span><h3>{E(t["tiers"][k])}</h3>'
                    f'<p class="sm-price"><bdi dir="ltr">{fmt(tnd, L)} TND</bdi></p><p class="sm-eur"><bdi dir="ltr">≈ €{fmt(eur, L)}</bdi></p></div>' for k, tnd, eur, n in TIERS)
    roles = "".join(f'<option value="{v}">{E(lbl)}</option>' for v, lbl in t["roles"])
    faqs = "".join(f'<details class="faq-item"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in t["faq"])
    h += f"""
<section class="sm-hero"><div class="wrap">
  {B.crumbs_html(page, crumbs)}
  <span class="sm-eyebrow">{E(t['eyebrow'])}</span>
  <h1>{E(t['h1'])}</h1>
  <p class="sm-when"><b>{E(t['when'])}</b><span>{E(t['where'])}</span></p>
  <p class="sm-lead">{E(t['lead'])}</p>
  <div class="sm-ctas"><a class="btn btn-primary" href="#interest" data-role="sponsor">{E(t['cta1'])}</a><a class="btn sm-ghost" href="{BOOK}" target="_blank" rel="noopener" data-goatcounter-click="book-call-hero">{E(t['book'])}</a></div>
  <div class="sm-facts">{facts}</div>
  <div class="sm-video"><video src="{page.rel(f'assets/video/summit-2027-{L}.mp4')}" poster="{page.rel(f'assets/video/summit-2027-{L}.jpg')}" autoplay muted loop playsinline preload="metadata" aria-label="{E(t['h1'])}, {E(t['when'])}" width="1280" height="720"></video></div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>{E(t['who_h'])}</h2><div class="chips sm-chips">{who}</div>
  <h2 class="sm-h2">{E(t['themes_h'])}</h2><p class="lead">{E(t['themes_lead'])}</p>
  <div class="sm-grid3">{themes}</div>
  <h2 class="sm-h2">{E(t['formats_h'])}</h2>
  <div class="sm-grid4">{formats}</div>
</div></section>
<section class="sec sm-sp" id="sponsor"><div class="wrap">
  <h2>{E(t['sp_h'])}</h2><p class="lead">{E(t['sp_lead'])}</p>
  <div class="sm-tiers">{tiers}</div>
  <p class="sm-more">{E(t['sp_more'])} <a href="#interest">{E(t['cta1'])} →</a></p>
  <p><a class="btn btn-primary" href="{BOOK}" target="_blank" rel="noopener" data-goatcounter-click="book-call-sponsor">{E(t['book'])}</a></p>
</div></section>
<section class="sec"><div class="wrap sm-two">
  <div><h2>{E(t['venue_h'])}</h2><p class="sm-p">{E(t['venue'])}</p>
    <h2 class="sm-h2">{E(t['faq_h'])}</h2><div class="faq">{faqs}</div></div>
  <div id="interest">
  <form class="contact-form" id="contact-form" action="{B.FORMSPREE}" method="POST" data-err="{E(t['err'])}">
    <h2>{E(t['form_h'])}</h2><p class="sm-p">{E(t['form_lead'])}</p>
    <input type="hidden" name="_subject" value="Summit 2027 interest ({L.upper()}) — Fintech Tunisia">
    <input type="hidden" name="source" value="summit-2027">
    <input type="text" name="_gotcha" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="row2">
      <div class="field"><label for="cf-name">{E(t['name'])}</label><input id="cf-name" type="text" name="name" required autocomplete="name"></div>
      <div class="field"><label for="cf-email">{E(t['email'])}</label><input id="cf-email" type="email" name="email" required autocomplete="email"></div>
    </div>
    <div class="row2">
      <div class="field"><label for="cf-company">{E(t['company'])}</label><input id="cf-company" type="text" name="company" autocomplete="organization"></div>
      <div class="field"><label for="cf-subject">{E(t['role'])}</label><select id="cf-subject" name="interest" required><option value="" disabled selected>{E(t['choose'])}</option>{roles}</select></div>
    </div>
    <div class="field"><label for="cf-message">{E(t['message'])}</label><textarea id="cf-message" name="message" rows="4"></textarea></div>
    <div class="field"><label for="cf-captcha">{E(t['verify'])} <span id="captcha-q">3 + 4</span> ?</label><input id="cf-captcha" type="text" inputmode="numeric" autocomplete="off" placeholder="{E(t['verify_ph'])}" required></div>
    <p class="form-err" id="captcha-error" hidden>{E(t['verify_err'])}</p>
    <button type="submit" class="btn btn-primary btn-block">{E(t['send'])}</button>
    <p class="form-ok" role="status">{E(t['ok'])}<br><a class="btn btn-primary" style="margin-top:12px" href="{BOOK}" target="_blank" rel="noopener" data-goatcounter-click="book-call-form">{E(t['book'])}</a></p>
  </form></div>
</div></section>
<script>(function(){{var v=document.querySelector('.sm-video video');if(v&&window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches){{v.removeAttribute('autoplay');v.pause();v.controls=true;}}}})();document.querySelectorAll('[data-role]').forEach(function(a){{a.addEventListener('click',function(){{var s=document.getElementById('cf-subject');if(s)s.value=a.getAttribute('data-role');}});}});</script>"""
    h += B.footer(page, L)
    B.write(path, h)
