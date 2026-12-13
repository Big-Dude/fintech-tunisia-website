"""UI strings and static page copy, English + French."""

SITE = "https://fintechtunisia.com"
SITE_NAME = "Fintech Tunisia"
FORMSPREE = "https://formspree.io/f/mgawnpjn"
# Cloudflare Turnstile site key (public). Empty = widget off; math check + honeypot still apply.
TURNSTILE_SITEKEY = ""


def turnstile(L):
    if not TURNSTILE_SITEKEY:
        return ""
    return (f'<div class="cf-turnstile" data-sitekey="{TURNSTILE_SITEKEY}" data-language="{L}" '
            f'data-appearance="interaction-only" data-size="flexible"></div>')
EMAIL = "hello@fintechtunisia.com"
LINKEDIN = "https://www.linkedin.com/company/fintechtunisia/"
FACEBOOK = "https://www.facebook.com/FintechTunisia/"

CATS = ["ecosystem", "regulation", "payments", "banking", "inclusion", "funding", "startups", "africa"]

CAT = {
    "en": {"ecosystem": "Ecosystem", "regulation": "Regulation", "payments": "Payments", "banking": "Banking",
           "inclusion": "Financial inclusion", "funding": "Funding", "startups": "Startups", "africa": "Africa"},
    "fr": {"ecosystem": "Écosystème", "regulation": "Réglementation", "payments": "Paiements", "banking": "Banque",
           "inclusion": "Inclusion financière", "funding": "Financement", "startups": "Startups", "africa": "Afrique"},
}

CAT_DESC = {
    "en": {
        "ecosystem": "The big picture of fintech in Tunisia: who the players are, the key numbers, the Startup Act, talent and how Tunisia compares with its neighbours.",
        "regulation": "How fintech is regulated in Tunisia: the Central Bank (BCT) sandbox, payment institution licences, foreign exchange rules, crypto, crowdfunding, data protection and KYC.",
        "payments": "Mobile wallets, e-commerce, national switching and instant payments: how money moves in Tunisia and where it is going.",
        "banking": "Digital transformation in Tunisian banks, neobanks, open banking, Islamic finance, AI, cybersecurity and insurtech.",
        "inclusion": "Who has access to financial services in Tunisia and who doesn't: Findex data, microfinance, women, the diaspora and the cash economy.",
        "funding": "Venture capital, the ANAVA fund of funds, exits and practical fundraising advice for Tunisian fintech founders.",
        "startups": "Profiles of Tunisian fintech startups: what they build, how they make money and the challenges they face.",
        "africa": "Fintech across Africa — M-Pesa, Flutterwave, Wave, Egypt, Morocco, PAPSS, stablecoins — and what it means for Tunisia.",
    },
    "fr": {
        "ecosystem": "La vue d'ensemble de la fintech en Tunisie : les acteurs, les chiffres clés, le Startup Act, les talents et la comparaison avec nos voisins.",
        "regulation": "Comment la fintech est encadrée en Tunisie : bac à sable de la BCT, établissements de paiement, change, crypto, crowdfunding, données personnelles et KYC.",
        "payments": "Portefeuilles mobiles, e-commerce, monétique et paiements instantanés : comment l'argent circule en Tunisie et où il va.",
        "banking": "Transformation digitale des banques tunisiennes, néobanques, open banking, finance islamique, IA, cybersécurité et insurtech.",
        "inclusion": "Qui a accès aux services financiers en Tunisie, et qui en est exclu : données Findex, microfinance, femmes, diaspora et économie du cash.",
        "funding": "Capital-risque, fonds de fonds ANAVA, sorties et conseils concrets de levée de fonds pour les fondateurs fintech tunisiens.",
        "startups": "Portraits de startups fintech tunisiennes : ce qu'elles construisent, leur modèle économique et leurs défis.",
        "africa": "La fintech en Afrique — M-Pesa, Flutterwave, Wave, Égypte, Maroc, PAPSS, stablecoins — et ce que cela signifie pour la Tunisie.",
    },
}

T = {
    "en": {
        "locale": "en_US", "home": "Home", "articles": "Articles", "programs": "Programs", "contact": "Contact",
        "topics": "Topics", "switch": "Français", "switch_short": "FR",
        "tagline": "Independent, sourced reporting on fintech in Tunisia and across Africa.",
        "read_more": "Read article", "min_read": "min read", "updated": "Updated", "published": "Published",
        "key_takeaways": "Key takeaways", "in_numbers": "In numbers", "faq": "Frequently asked questions",
        "sources": "Sources", "related": "Keep reading", "on_this_page": "On this page", "share": "Share",
        "source": "Source", "view_data": "View the data", "all_articles": "All articles",
        "search_ph": "Search articles…", "no_results": "No article matches your search.",
        "byline": "Fintech Tunisia Editorial", "breadcrumb_blog": "Articles",
        "disclaimer": "This article is for information only and is not legal, financial or investment advice. Figures are dated and sourced; check the latest official publications before making decisions.",
        "nl_title": "Get the Tunisian fintech briefing", "nl_text": "New articles and analysis on payments, regulation and funding in English, French or Arabic. No spam.",
        "nl_ph": "you@email.com", "nl_btn": "Subscribe", "nl_ok": "Thanks — you're on the list!",
        "footer_note": "Independent publication. Content is for information only and is not financial or legal advice.",
        "rights": "All rights reserved.", "explore": "Explore", "about": "About", "language": "Language",
        "label": "Label", "value": "Value", "articles_count": "articles", "latest": "Latest articles",
        "see_all": "See all articles", "browse_topics": "Browse by topic", "start_here": "Start here",
        "start_here_sub": "New to the Tunisian fintech ecosystem? These four guides give you the essentials.",
        "africa_title": "Across Africa", "africa_sub": "What Tunisia can learn from the continent's fintech leaders.",
        "not_found": "Page not found", "not_found_text": "This page doesn't exist or has moved. Try the articles index.",
        "lang_name": "English", "featured": "Featured",
    },
    "fr": {
        "locale": "fr_FR", "home": "Accueil", "articles": "Articles", "programs": "Programmes", "contact": "Contact",
        "topics": "Thèmes", "switch": "English", "switch_short": "EN",
        "tagline": "Un média indépendant et sourcé sur la fintech en Tunisie et en Afrique.",
        "read_more": "Lire l'article", "min_read": "min de lecture", "updated": "Mis à jour", "published": "Publié le",
        "key_takeaways": "À retenir", "in_numbers": "En chiffres", "faq": "Questions fréquentes",
        "sources": "Sources", "related": "À lire aussi", "on_this_page": "Sommaire", "share": "Partager",
        "source": "Source", "view_data": "Voir les données", "all_articles": "Tous les articles",
        "search_ph": "Rechercher un article…", "no_results": "Aucun article ne correspond à votre recherche.",
        "byline": "La rédaction de Fintech Tunisia", "breadcrumb_blog": "Articles",
        "disclaimer": "Cet article est fourni à titre d'information et ne constitue pas un conseil juridique, financier ou en investissement. Les chiffres sont datés et sourcés ; vérifiez les dernières publications officielles avant toute décision.",
        "nl_title": "Recevez le briefing fintech tunisien", "nl_text": "Nouveaux articles et analyses sur les paiements, la réglementation et le financement en français, en anglais ou en arabe. Pas de spam.",
        "nl_ph": "vous@email.com", "nl_btn": "S'abonner", "nl_ok": "Merci, vous êtes inscrit·e !",
        "footer_note": "Média indépendant. Les contenus sont fournis à titre d'information et ne constituent pas un conseil financier ou juridique.",
        "rights": "Tous droits réservés.", "explore": "Explorer", "about": "À propos", "language": "Langue",
        "label": "Libellé", "value": "Valeur", "articles_count": "articles", "latest": "Derniers articles",
        "see_all": "Voir tous les articles", "browse_topics": "Explorer par thème", "start_here": "Pour commencer",
        "start_here_sub": "Vous découvrez l'écosystème fintech tunisien ? Ces quatre guides vous donnent l'essentiel.",
        "africa_title": "En Afrique", "africa_sub": "Ce que la Tunisie peut apprendre des leaders fintech du continent.",
        "not_found": "Page introuvable", "not_found_text": "Cette page n'existe pas ou a été déplacée. Consultez l'index des articles.",
        "lang_name": "Français", "featured": "À la une",
    },
}

HOME = {
    "en": {
        "title": "Fintech Tunisia — Fintech in Tunisia & Africa, explained",
        "desc": "Independent, trilingual reporting on fintech in Tunisia and Africa: startups, BCT regulation, mobile payments, funding and financial inclusion, with sources.",
        "eyebrow": "Independent fintech publication · Tunis",
        "h1a": "Tunisia's fintech ecosystem,", "h1b": "decoded.",
        "lead": "Sourced, trilingual reporting on the startups, regulation, payments and money flows shaping fintech in Tunisia and across Africa.",
        "cta1": "Read the latest", "cta2": "Our programs",
        "numbers_title": "Tunisian fintech in four numbers",
        "prog_title": "Learn and build with us",
        "prog_text": "Beyond reporting, Fintech Tunisia runs cohort-based training built on real operational cases, and an incubation track for early-stage fintech ideas.",
        "prog_edu": "Education", "prog_edu_t": "Payments, RegTech, digital banking and founder courses built on Tunisian case studies.",
        "prog_inc": "Incubation", "prog_inc_t": "From first prototype to first pilot, with help navigating the BCT sandbox.",
        "prog_cta": "Discover the programs",
    },
    "fr": {
        "title": "Fintech Tunisia — La fintech en Tunisie et en Afrique, décryptée",
        "desc": "Média indépendant et trilingue sur la fintech en Tunisie et en Afrique : startups, réglementation BCT, paiement mobile, financement et inclusion financière.",
        "eyebrow": "Média fintech indépendant · Tunis",
        "h1a": "L'écosystème fintech tunisien,", "h1b": "décrypté.",
        "lead": "Des articles sourcés et trilingues sur les startups, la réglementation, les paiements et les flux financiers qui façonnent la fintech en Tunisie et en Afrique.",
        "cta1": "Lire les derniers articles", "cta2": "Nos programmes",
        "numbers_title": "La fintech tunisienne en quatre chiffres",
        "prog_title": "Apprendre et construire avec nous",
        "prog_text": "Au-delà de l'information, Fintech Tunisia propose des formations en cohorte bâties sur des cas opérationnels réels, et un parcours d'incubation pour les projets fintech en amorçage.",
        "prog_edu": "Formation", "prog_edu_t": "Paiements, RegTech, banque digitale et parcours fondateurs, à partir de cas tunisiens.",
        "prog_inc": "Incubation", "prog_inc_t": "Du premier prototype au premier pilote, avec un accompagnement sur le bac à sable de la BCT.",
        "prog_cta": "Découvrir les programmes",
    },
}

# Home "in numbers": (article slug, stat index)
HOME_STATS = [("financial-inclusion-tunisia", 0), ("mobile-payments-tunisia", 0),
              ("startup-act-tunisia-explained", 0), ("tunisia-startup-funding-trends", 0)]
START_HERE = ["tunisia-fintech-ecosystem-map", "tunisia-fintech-key-numbers",
              "startup-act-tunisia-explained", "how-to-raise-funding-tunisian-fintech"]

PROGRAMS = {
    "en": {
        "title": "Fintech Programs in Tunisia: Education & Incubation | Fintech Tunisia",
        "desc": "Cohort-based fintech training and an incubation track for early-stage fintech ideas in Tunisia, built around real cases and the BCT regulatory sandbox.",
        "eyebrow": "Our programs", "h1": "Education & incubation for Tunisian fintech",
        "lead": "Two tracks, one goal: building real fintech capability in Tunisia. Training built on operational examples, and hands-on support for early-stage ideas.",
        "edu_h": "Education programs", "edu_p": "Courses built on real, operational fintech examples, for individuals and teams who want to move from theory to practice.",
        "courses": [("Digital payments fundamentals", "How mobile wallets, QR payments and payment rails work, and how to build on top of them in Tunisia."),
                    ("RegTech & compliance", "KYC, AML and regulatory reporting essentials for teams working with the BCT framework."),
                    ("Digital banking foundations", "Core banking modernisation, digital onboarding and the move away from legacy infrastructure."),
                    ("Fintech for founders", "A practical crash course on building and funding a fintech startup in the Tunisian regulatory context.")],
        "how_h": "Practical, cohort-based learning",
        "how_p": "Each program runs in small cohorts so participants get real feedback, not just lectures. Sessions mix short instruction with case studies drawn from Tunisian and regional fintech companies. Programs are open to individuals and company teams.",
        "facts": [("Format", "Cohort-based: small groups, real case studies, direct feedback."), ("Who it's for", "From first-time founders to compliance teams at established banks."), ("Next step", "Contact us to check upcoming session dates.")],
        "inc_h": "Incubation", "inc_p": "Our incubation track is built around Tunisia's real regulatory environment rather than a generic startup playbook.",
        "inits": [("Incubation program", "Hands-on support for early-stage fintech ideas, from first prototype to a first pilot with a financial institution."),
                  ("Regulatory sandbox liaison", "Help preparing for the Central Bank of Tunisia's fintech sandbox and finding the right contacts."),
                  ("Community events", "Meetups, demo days and panels that bring founders, banks and investors into the same room.")],
        "steps_h": "From idea to pilot", "steps": [("Apply", "Tell us about your idea or early product via the contact form."), ("Review", "We assess fit, regulatory readiness and potential partners."), ("Incubate", "Mentoring, sandbox support and introductions through to a pilot.")],
        "focus": "We prioritise ideas that address the country's biggest gaps: financial inclusion, payments infrastructure and credit for the underserved.",
        "cta_h": "Interested in a program?", "cta_p": "Tell us which track you're interested in and we'll get back to you.", "cta": "Contact us",
        "read_h": "Background reading",
    },
    "fr": {
        "title": "Programmes fintech en Tunisie : formation et incubation | Fintech Tunisia",
        "desc": "Formations fintech en cohorte et parcours d'incubation pour les projets fintech en amorçage en Tunisie, autour de cas réels et du bac à sable de la BCT.",
        "eyebrow": "Nos programmes", "h1": "Formation et incubation pour la fintech tunisienne",
        "lead": "Deux parcours, un objectif : développer de vraies compétences fintech en Tunisie. Des formations bâties sur des cas opérationnels, et un accompagnement concret des projets en amorçage.",
        "edu_h": "Formations", "edu_p": "Des formations construites sur des exemples fintech réels et opérationnels, pour les particuliers et les équipes qui veulent passer de la théorie à la pratique.",
        "courses": [("Fondamentaux du paiement digital", "Comment fonctionnent portefeuilles mobiles, paiements QR et infrastructures de paiement, et comment bâtir dessus en Tunisie."),
                    ("RegTech et conformité", "L'essentiel du KYC, de la LBC/FT et du reporting réglementaire pour les équipes qui travaillent avec le cadre de la BCT."),
                    ("Fondamentaux de la banque digitale", "Modernisation du core banking, entrée en relation digitale et sortie des systèmes historiques."),
                    ("Fintech pour fondateurs", "Un parcours intensif et concret pour construire et financer une startup fintech dans le contexte réglementaire tunisien.")],
        "how_h": "Un apprentissage pratique, en cohorte",
        "how_p": "Chaque programme se déroule en petits groupes pour des retours concrets, pas seulement des cours magistraux. Les séances alternent apports courts et études de cas tirées d'entreprises fintech tunisiennes et régionales. Ouvert aux particuliers comme aux équipes d'entreprise.",
        "facts": [("Format", "En cohorte : petits groupes, cas réels, retours directs."), ("Pour qui", "Des primo-fondateurs aux équipes conformité des banques établies."), ("Prochaine étape", "Contactez-nous pour connaître les prochaines sessions.")],
        "inc_h": "Incubation", "inc_p": "Notre parcours d'incubation est construit autour de l'environnement réglementaire tunisien réel, pas d'un modèle générique.",
        "inits": [("Programme d'incubation", "Un accompagnement concret des projets fintech en amorçage, du premier prototype à un premier pilote avec une institution financière."),
                  ("Liaison bac à sable réglementaire", "Une aide pour préparer le bac à sable fintech de la Banque centrale de Tunisie et trouver les bons interlocuteurs."),
                  ("Événements communautaires", "Meetups, demo days et tables rondes qui réunissent fondateurs, banques et investisseurs.")],
        "steps_h": "De l'idée au pilote", "steps": [("Candidater", "Présentez votre idée ou votre produit via le formulaire de contact."), ("Évaluation", "Nous évaluons l'adéquation, la maturité réglementaire et les partenaires possibles."), ("Incubation", "Mentorat, appui sur le bac à sable et mises en relation jusqu'au pilote.")],
        "focus": "Nous privilégions les projets qui répondent aux plus grands manques du pays : inclusion financière, infrastructures de paiement et crédit pour les exclus.",
        "cta_h": "Un programme vous intéresse ?", "cta_p": "Dites-nous quel parcours vous intéresse et nous reviendrons vers vous.", "cta": "Nous contacter",
        "read_h": "Pour aller plus loin",
    },
}

CONTACT = {
    "en": {
        "title": "Contact Fintech Tunisia | Programs, Press & Partnerships",
        "desc": "Get in touch with Fintech Tunisia about our education and incubation programs, press enquiries or story tips. Based in Tunis, Tunisia.",
        "eyebrow": "Contact", "h1": "Get in touch", "lead": "Questions about our programs, a story tip or a press enquiry? Send us a message and we'll get back to you.",
        "details": "Contact details", "address": "Address", "address_v": "Tunis, Tunisia", "email": "Email", "hours": "Hours", "hours_v": "Mon–Fri, 9:00–18:00",
        "name": "Name", "name_ph": "Your full name", "mail_ph": "you@email.com", "subject": "Subject", "choose": "Choose a topic",
        "subjects": [("Education", "Education / Training"), ("Incubation", "Incubation"), ("Press / Media", "Press / Media"), ("Story tip", "Story tip / correction"), ("Other", "Other")],
        "message": "Message", "msg_ph": "How can we help?", "verify": "Verification — what is", "verify_ph": "Type the answer",
        "verify_err": "That's not quite right — please try the sum again.", "send": "Send message",
        "ok": "Thanks for reaching out — we'll get back to you shortly!", "err": "Something went wrong — please try again.",
    },
    "fr": {
        "title": "Contacter Fintech Tunisia | Programmes, presse et partenariats",
        "desc": "Contactez Fintech Tunisia pour nos programmes de formation et d'incubation, une demande presse ou une information. Basés à Tunis, Tunisie.",
        "eyebrow": "Contact", "h1": "Nous contacter", "lead": "Une question sur nos programmes, une information à partager ou une demande presse ? Écrivez-nous, nous vous répondrons rapidement.",
        "details": "Coordonnées", "address": "Adresse", "address_v": "Tunis, Tunisie", "email": "E-mail", "hours": "Horaires", "hours_v": "Lun–ven, 9 h–18 h",
        "name": "Nom", "name_ph": "Votre nom complet", "mail_ph": "vous@email.com", "subject": "Sujet", "choose": "Choisissez un sujet",
        "subjects": [("Education", "Formation"), ("Incubation", "Incubation"), ("Press / Media", "Presse / médias"), ("Story tip", "Information / correction"), ("Other", "Autre")],
        "message": "Message", "msg_ph": "Comment pouvons-nous vous aider ?", "verify": "Vérification — combien font", "verify_ph": "Votre réponse",
        "verify_err": "Ce n'est pas tout à fait ça — réessayez le calcul.", "send": "Envoyer le message",
        "ok": "Merci pour votre message, nous vous répondrons rapidement !", "err": "Une erreur est survenue, merci de réessayer.",
    },
}
