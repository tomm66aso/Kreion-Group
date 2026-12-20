#!/usr/bin/env python3
"""Genera le pagine statiche del sito Kreion Group.
Uso: python3 tools/build.py  (dalla cartella del repo)"""
import os, json, hashlib, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = 'https://kreiongroup.it/wp-content/uploads/'
LOGO = U + '2025/06/1.png'
WA = 'https://wa.me/393939340749?text='
SITE = 'https://kreiongroup.it/'

def v(path):
    with open(os.path.join(ROOT, path), 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()[:8]

def wa(t):
    from urllib.parse import quote
    return WA + quote('Ciao Kreion Group, ' + t)

PAGES = [  # slug, menu label, subtitle, image
    ('', 'Home', 'Il vetro resta, cambia il resto', U + '2026/04/banner-home-scaled-1-1024x683.jpg'),
    ('pellicole-per-vetri', 'Pellicole per vetri', 'Luce, privacy, sicurezza', U + '2025/03/pellicole-vetri-riflettenti.jpg'),
    ('stampa-digitale', 'Stampa digitale', 'Segni che si fanno notare', U + '2026/04/3-1024x737.jpg'),
    ('allestimento-eventi', 'Allestimenti eventi', 'Spazi da vivere insieme', U + '2025/03/IMG_5548-scaled-1-1024x768.jpg'),
    ('riqualificazione-interni', 'Riqualificazione interni', 'Nuova vita alle superfici', U + '2026/04/riqualificazione-interni.png'),
    ('azienda', 'Azienda', 'Persone, esperienza, metodo', U + '2025/03/vetrate-risparmio-energetico-1024x683.jpg'),
    ('contatti', 'Contatti', 'Parliamo del tuo spazio', U + '2025/03/pellicole-oscurate-banner-1024x683.png'),
]

def etch(n, sub='VETRO TRATTATO', cls='etch'):
    return f'<span class="{cls}" aria-hidden="true">KREION · ROMA · K-{n:02d}<br><small>{sub}</small></span>'

def head(title, desc, slug, pre, img):
    canon = SITE + (slug + '/' if slug else '')
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "Kreion Group", "url": SITE,
          "image": U + '2026/04/banner-home-scaled-1-1024x683.jpg', "logo": LOGO, "telephone": "+39 393 934 0749",
          "email": "info@kreiongroup.it",
          "address": {"@type": "PostalAddress", "streetAddress": "Via Morsasco 52", "postalCode": "00166",
                      "addressLocality": "Roma", "addressRegion": "RM", "addressCountry": "IT"},
          "areaServed": "Roma", "sameAs": ["https://www.instagram.com/kreion_group"]}
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0d1412">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<link rel="icon" href="{LOGO}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://kreiongroup.it">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/style.css?v={v('assets/style.css')}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>try{{if(sessionStorage.getItem('kIntro'))document.documentElement.classList.add('no-intro')}}catch(e){{}}</script>
</head>
<body class="p-{slug or 'home'}">
'''

def intro():
    return f'''
<div class="intro" aria-hidden="true">
  <svg class="intro-grid" viewBox="0 0 300 200" preserveAspectRatio="none"><path d="M1 1H299V199H1Z M100 1V199 M200 1V199 M1 100H299"/></svg>
  <div class="intro-film"></div>
  <div class="intro-mark"><img class="intro-logo" src="{LOGO}" alt="" width="84" height="84"><b>KREION GROUP</b></div>
</div>
'''

def header(slug, pre):
    short = {'pellicole-per-vetri': 'Pellicole', 'stampa-digitale': 'Stampa', 'allestimento-eventi': 'Eventi', 'riqualificazione-interni': 'Interni', 'azienda': 'Azienda'}
    nav = ''
    for s, lab, _, _ in PAGES[1:6]:
        cur = ' class="current"' if s == slug else ''
        nav += f'<a href="{pre}{s}/"{cur}>{short[s]}</a>'
    items = ''
    for i, (s, lab, sub, img) in enumerate(PAGES, 1):
        href = pre + (s + '/' if s else '')
        cur = ' class="current" aria-current="page"' if s == slug else ''
        items += f'<a href="{href}" data-img="{img}"{cur} style="--i:{i}"><small>0{i}</small><span class="mn-t">{lab}</span><span class="mn-s">{sub}</span></a>\n      '
    blinds = ''.join(f'<i style="--b:{i}"></i>' for i in range(8))
    return f'''
<header class="hdr" id="hdr">
  <a class="brand" href="{pre or './'}" aria-label="Kreion Group, home">
    <img class="brand-logo" src="{LOGO}" alt="" width="34" height="34">
    <span>KREION <i>GROUP</i></span>
  </a>
  <nav class="nav" aria-label="Principale">{nav}</nav>
  <a class="hdr-cta" href="{pre}contatti/">Parliamone</a>
  <button class="burger" aria-label="Apri il menu" aria-expanded="false"><b>Menu</b><span></span><span></span></button>
</header>

<div class="menu" aria-hidden="true">
  <div class="menu-bg"></div>
  <div class="blinds" aria-hidden="true">{blinds}</div>
  <div class="menu-inner">
    <p class="menu-kicker">Kreion Group · Roma</p>
    <nav class="menu-nav" aria-label="Menu">
      {items}</nav>
    <div class="menu-foot">
      <a href="tel:+393939340749">+39 393 934 0749</a>
      <span class="sep"></span>
      <a href="{wa('vorrei un confronto su un progetto.')}" target="_blank" rel="noopener">WhatsApp</a>
      <span class="sep"></span>
      <span>Via Morsasco 52, Roma</span>
    </div>
  </div>
</div>
'''

def footer(pre):
    svc = ''.join(f'<a href="{pre}{s}/">{lab}</a>' for s, lab, _, _ in PAGES[1:5])
    return f'''
<footer class="ftr">
  <div class="ftr-top">
    <div class="ftr-brand">
      <img class="ftr-logo" src="{LOGO}" alt="Kreion Group" width="64" height="64">
      <p>Pellicole per vetri, stampa digitale, allestimenti e interni a Roma.</p>
    </div>
    <div><b>Servizi</b>{svc}</div>
    <div>
      <b>Kreion</b>
      <a href="{pre}azienda/">Azienda</a>
      <a href="{pre}contatti/">Contatti</a>
      <a href="tel:+393939340749">+39 393 934 0749</a>
      <a href="mailto:info@kreiongroup.it">info@kreiongroup.it</a>
      <span>Via Morsasco 52<br>00166 Roma</span>
      <a href="https://www.instagram.com/kreion_group" target="_blank" rel="noopener">Instagram</a>
    </div>
  </div>
  <div class="ftr-bot">
    <span>© 2026 Kreion Group</span>
    <span>Progettiamo · Produciamo · Installiamo</span>
  </div>
</footer>

<a class="wa" href="{wa('vorrei un confronto su un progetto.')}" target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">
  <svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3.2A12.7 12.7 0 0 0 5.1 22.4L3.4 28.6l6.4-1.7A12.7 12.7 0 1 0 16 3.2Zm0 23.2c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-3.8 1 1-3.7-.3-.4A10.5 10.5 0 1 1 16 26.4Zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7.1a8.6 8.6 0 0 1-4.3-3.7c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.9 1 3.9.8a3.3 3.3 0 0 0 2.2-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4Z"/></svg>
  <span>Scrivici</span>
</a>
<nav class="mbar" aria-label="Contatti rapidi">
  <a href="tel:+393939340749">Chiama</a>
  <a href="{pre}contatti/">Preventivo</a>
</nav>

<script src="{pre}assets/app.js?v={v('assets/app.js')}"></script>
</body>
</html>
'''

def cta(pre, topic='del mio spazio', title=('Hai uno spazio', 'da ripensare?')):
    return f'''
<section class="cta" aria-label="Contatti">
  <div class="cta-bg"></div>
  <div class="cta-inner">
    <p class="label">La prima conversazione è semplice</p>
    <h2 class="lns frost"><span>{title[0]}</span><span>{title[1]}</span></h2>
    <p class="reveal">Scrivici cosa vuoi migliorare: tipo di spazio, zona di Roma, cosa vorresti cambiare. Ti rispondiamo con le domande giuste.</p>
    <div class="cta-actions reveal">
      <a class="btn btn-light" href="{wa('vorrei parlare ' + topic + '.')}" target="_blank" rel="noopener">Scrivici su WhatsApp</a>
      <a class="btn btn-ghost-light" href="tel:+393939340749">+39 393 934 0749</a>
    </div>
  </div>
</section>
'''

def inner_hero(pre, name, eyebrow, title, lead, img, n, topic, crumb=None):
    t1, t2 = title
    return f'''
<section class="ihero" aria-label="{name}">
  <div class="ihero-img" style="--img:url('{img}')"></div>
  {etch(n)}
  <div class="ihero-copy">
    <nav class="crumbs" aria-label="Percorso"><a href="{pre or './'}">Home</a><span>/</span>{crumb or name}</nav>
    <h1><span class="eyebrow">{eyebrow}</span><span class="h1-big lns"><span>{t1}</span><span><em>{t2}</em></span></span></h1>
    <p class="hero-sub reveal">{lead}</p>
    <div class="hero-actions reveal">
      <a class="btn" href="{wa('vorrei un confronto su ' + topic + '.')}" target="_blank" rel="noopener">Chiedi un confronto</a>
      <a class="btn btn-ghost" href="tel:+393939340749">Chiama</a>
    </div>
  </div>
</section>
'''

SERVICES = {
 'pellicole-per-vetri': dict(
   name='Pellicole per vetri', n=1, eyebrow='Pellicole per vetri · Roma', title=('Il vetro resta.', 'Cambia tutto il resto.'),
   seo_title='Pellicole per vetri a Roma: antisolari, privacy e sicurezza | Kreion Group',
   desc='Pellicole per vetri a Roma con posa professionale: antisolari e selettive, isolamento termico, sicurezza e antisfondamento, privacy e antigraffiti. Prezzi indicativi e sopralluogo.',
   lead='Più controllo sul sole, più privacy, maggiore sicurezza. Sul vetro che hai già, senza sostituire gli infissi.',
   img=U + '2026/04/banner-home-scaled-1-1024x683.jpg', img2=U + '2025/03/pellicole-vetri-riflettenti.jpg', topic='pellicole per vetri',
   intro='Una vetrata porta luce, ma anche calore, abbagliamento e poca riservatezza. Le pellicole permettono di intervenire sul vetro che hai già, senza sostituire gli infissi e senza cantieri.',
   cards=[('Controllo solare','Riduci calore e abbagliamento mantenendo la luce naturale.','Soluzioni riflettenti e selettive'),('Sicurezza','Trattiene i frammenti in caso di rottura e protegge le superfici.','Sicurezza e antisfondamento'),('Privacy','Filtra gli sguardi senza rinunciare alla luminosità.','Satinate, decorative, oscuranti'),('Protezione superfici','Un livello di protezione da graffi, graffiti e usura quotidiana.','Antigraffiti e antibatteriche')],
   items=['Pellicole riflettenti e selettive','Isolamento termico','Pellicole di sicurezza e antisfondamento','Privacy per uffici e abitazioni','Antigraffiti e protezione superfici','Pellicole antibatteriche'],
   faq=[('Quanto costano le pellicole per vetri a Roma?','Con posa professionale, indicativamente da 35 a oltre 150 € al metro quadro in base al tipo di pellicola, al vetro e alla complessità della posa. Sono fasce di mercato, non un listino.'),('Si possono applicare sui vetri esistenti?','Sì. La pellicola si applica al vetro già installato, dopo aver verificato tipologia e condizioni della superficie.'),('Quale pellicola è adatta alle mie finestre?','Dipende da esposizione, tipo di vetro e obiettivo: calore, privacy o sicurezza. Partiamo da un confronto e, quando serve, da un sopralluogo.'),('La pellicola toglie luminosità?','Esistono soluzioni con diversi livelli di trasmissione luminosa. La scelta si fa in base all’ambiente e al risultato desiderato.'),('Vanno bene sui doppi vetri?','Sì, dopo aver verificato la compatibilità della pellicola con la composizione della vetrata.')]),
 'stampa-digitale': dict(
   name='Stampa digitale', n=2, eyebrow='Stampa digitale · Roma', title=('Un’idea prende forma.', 'Si vede da lontano.'),
   seo_title='Stampa digitale a Roma: PVC, forex, tessuto, insegne e totem | Kreion Group',
   desc='Stampa digitale e comunicazione visiva a Roma: stampa su PVC, forex e pannelli rigidi, tessuto, taglio laser, totem e insegne. Dalla scelta del supporto alla posa.',
   lead='Stampa e comunicazione visiva su misura: dalla scelta del supporto alla realizzazione e alla posa.',
   img=U + '2026/04/3-1024x737.jpg', img2=U + '2026/04/3-1024x737.jpg', topic='stampa digitale',
   intro='Una grafica funziona quando è pensata per il posto in cui vive. Selezioniamo materiali, formati e finiture per portare il tuo messaggio su vetrine, pareti, stand e spazi commerciali.',
   cards=[('PVC e adesivi','Grafiche per vetrine, superfici e campagne promozionali.','Stampa su PVC e materiali adesivi'),('Pannelli rigidi','Supporti leggeri o strutturati per interni, retail ed eventi.','Forex, pannelli piuma, rigidi'),('Tessuto','Un supporto versatile per fondali, allestimenti e comunicazione.','Stampa tessile personalizzata'),('Taglio e finitura','Dettagli precisi per dare al progetto la forma giusta.','Taglio laser, lavorazioni su misura')],
   items=['Stampa digitale su PVC','Stampa su forex e pannelli piuma','Stampa su pannelli rigidi','Stampa digitale su tessuto','Taglio laser','Totem e sistemi pubblicitari','Insegne luminose e non'],
   faq=[('Quali materiali posso stampare?','PVC, forex, pannelli piuma, materiali rigidi e tessuti. Il supporto dipende da uso, formato e luogo di installazione.'),('Realizzate anche insegne e totem?','Sì: totem personalizzati, insegne e strutture promozionali per eventi e negozi.'),('Devo avere già un file pronto?','Puoi partire da un file oppure raccontarci il progetto. Verifichiamo insieme formato, supporto e preparazione grafica.')]),
 'allestimento-eventi': dict(
   name='Allestimenti eventi', n=3, eyebrow='Allestimento eventi · Roma', title=('Prima che inizi,', 'l’evento si sente.'),
   seo_title='Allestimento eventi a Roma: fiere, eventi aziendali, scenografie | Kreion Group',
   desc='Allestimenti per eventi a Roma: fiere e padiglioni, eventi aziendali, lanci prodotto, scenografie e set. Produzione, montaggio e smontaggio con un unico referente.',
   lead='Diamo forma all’esperienza con allestimenti, stampa e coordinamento pratico, costruiti intorno al tuo evento.',
   img=U + '2025/03/IMG_5548-scaled-1-1024x768.jpg', img2=U + '2025/03/IMG_5548-scaled-1-1024x768.jpg', topic='un allestimento',
   intro='Un evento comincia dallo spazio. Progettiamo ambienti coerenti con il pubblico e con quello che vuoi comunicare, seguendo produzione, installazione e logistica.',
   cards=[('Corporate e meeting','Un ambiente chiaro, riconoscibile e pronto ad accogliere.','Conferenze, meeting, incontri'),('Retail e promozione','Allestimenti che fanno emergere un prodotto e invitano a partecipare.','Lanci, attivazioni, showroom'),('Scenografie su misura','Elementi visivi e fondali che danno carattere alla location.','Set, installazioni, fondali'),('Coordinamento operativo','Un referente segue il progetto dalla preparazione alla chiusura.','Produzione, montaggio, smontaggio')],
   items=['Fiere e padiglioni','Hotel e location eventi','Eventi aziendali e meeting','Lanci prodotto e attività retail','Fondali e set fotografici','Eventi privati e cerimonie'],
   faq=[('Seguite anche montaggio e smontaggio?','Sì. Possiamo seguire produzione dei materiali, montaggio e smontaggio secondo le necessità dell’evento.'),('Lavorate fuori Roma?','La sede è a Roma. Raccontaci location e date: verifichiamo insieme la disponibilità.'),('Potete produrre anche la grafica dell’allestimento?','Sì. Stampa digitale e produzione di elementi personalizzati fanno parte del lavoro di Kreion.')]),
 'riqualificazione-interni': dict(
   name='Riqualificazione interni', n=4, eyebrow='Riqualificazione interni · Roma', title=('Dai una nuova idea', 'agli spazi che hai.'),
   seo_title='Riqualificazione interni a Roma: uffici, negozi, hotel | Kreion Group',
   desc='Riqualificazione di interni a Roma con interventi mirati su superfici, finiture e comunicazione visiva: uffici, negozi e showroom, studi, hotel e spazi pubblici.',
   lead='Materiali, superfici e dettagli per rinnovare gli ambienti con interventi mirati e poco invasivi.',
   img=U + '2026/04/riqualificazione-interni.png', img2=U + '2026/04/riqualificazione-interni.png', topic='riqualificazione interni',
   intro='Un ambiente datato o poco funzionale si può ripensare senza trasformare ogni progetto in una ristrutturazione. Interveniamo su superfici e immagine, rispettando tempi e attività.',
   cards=[('Restyling professionale','Reception, sale riunioni e uffici più coerenti con il tuo modo di lavorare.','Uffici e studi'),('Spazi retail','Aggiorna l’esperienza in negozio e rendi più chiara l’identità del brand.','Negozi e showroom'),('Superfici e branding','Grafiche e finiture personalizzate per ambienti riconoscibili.','Pareti, vetri, superfici'),('Comfort e privacy','Migliora la vivibilità quotidiana con interventi mirati.','Luce, riservatezza, funzionalità')],
   items=['Uffici e coworking','Negozi e showroom','Studi professionali','Hotel e hospitality','Scuole e spazi pubblici','Decorazione e branding interni'],
   faq=[('Serve una ristrutturazione completa?','No. La riqualificazione può concentrarsi su superfici, finiture e comunicazione visiva, con interventi mirati.'),('Lavorate mentre l’attività è aperta?','Pianifichiamo il lavoro in base a spazi ed esigenze operative, riducendo al minimo le interruzioni.'),('Si possono usare le pellicole anche negli interni?','Sì. Le pellicole per vetri aiutano privacy e comfort; valutiamo la soluzione insieme al progetto.')]),
}

def faq_html(faq):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>\n      ' for q, a in faq)

def service_page(slug, d):
    pre = '../'
    others = ''.join(f'<a class="next-card" href="{pre}{s}/" style="--img:url(\'{img}\')"><small>0{i}</small><span>{lab}</span></a>'
                     for i, (s, lab, _, img) in enumerate(PAGES[1:5], 1) if s != slug)
    cards = ''.join(f'<article class="bcard reveal"><span>{i:02d}</span><h3>{t}</h3><p>{p}</p><small>{m}</small></article>' for i, (t, p, m) in enumerate(d['cards'], 1))
    items = ''.join(f'<li>{x}</li>' for x in d['items'])
    extra = ''
    if slug == 'pellicole-per-vetri':
        lab = open(os.path.join(ROOT, 'parts/lab.html')).read()
        extra = lab + '''
<section class="prices" aria-label="Prezzi indicativi">
  <div class="pr-head">
    <p class="label">Prezzi indicativi</p>
    <h2 class="lns"><span>Quanto costa</span><span>al <em>metro quadro?</em></span></h2>
  </div>
  <div class="pr-table reveal">
    <div class="pr-row pr-th"><span>Tipo di pellicola</span><span>Fascia indicativa</span><span>Vantaggio principale</span></div>
    <div class="pr-row"><span>Privacy e decorative</span><b>35–50 €/m²</b><span>Riservatezza degli ambienti</span></div>
    <div class="pr-row"><span>Antisolari professionali</span><b>60–110 €/m²</b><span>Meno calore solare</span></div>
    <div class="pr-row"><span>Sicurezza e antisfondamento</span><b>80–150 €/m² e oltre</b><span>Protezione delle vetrate</span></div>
    <div class="pr-row"><span>Termoisolanti basso emissive</span><b>Su preventivo</b><span>Prestazioni termiche</span></div>
  </div>
  <p class="pr-note reveal">Fornitura e posa incluse. Sono riferimenti orientativi di mercato, non un listino: il costo reale dipende da tipo di vetro, metri quadri, posa interna o esterna e accessibilità.</p>
</section>
'''
    body = inner_hero(pre, d['name'], d['eyebrow'], d['title'], d['lead'], d['img'], d['n'], d['topic']) + f'''
<section class="sintro" aria-label="In breve">
  <p class="label">Una risposta concreta</p>
  <p class="sintro-text reveal">{d['intro']}</p>
</section>

<section class="benefits" aria-label="Cosa possiamo fare">
  <div class="bn-head">
    <p class="label">In cosa possiamo aiutarti</p>
    <h2 class="lns"><span>Partiamo dal</span><span><em>risultato.</em></span></h2>
  </div>
  <div class="bn-grid">{cards}</div>
</section>
{extra}
<section class="works" aria-label="Lavorazioni">
  <div class="wk-img" style="--img:url('{d['img2']}')">{etch(d['n'] + 10, 'LAVORAZIONI')}</div>
  <div class="wk-body">
    <p class="label">Le lavorazioni</p>
    <h2 class="lns"><span>Dentro il</span><span><em>progetto.</em></span></h2>
    <ul class="wk-list reveal">{items}</ul>
    <a class="btn" href="{wa('vorrei una valutazione per ' + d['topic'] + '.')}" target="_blank" rel="noopener">Chiedi una valutazione</a>
  </div>
</section>

<section class="faq" aria-label="Domande frequenti">
  <div class="faq-head">
    <p class="label">Prima di iniziare</p>
    <h2 class="lns"><span>Domande</span><span><em>frequenti.</em></span></h2>
  </div>
  <div class="faq-list">
      {faq_html(d['faq'])}</div>
</section>

<section class="next" aria-label="Altri servizi">
  <p class="label">Altri servizi</p>
  <div class="next-grid">{others}</div>
</section>
''' + cta(pre, d['topic'])
    return head(d['seo_title'], d['desc'], slug, pre, d['img']) + header(slug, pre) + '\n<main>\n' + body + '</main>\n' + footer(pre)

def azienda():
    pre = '../'
    body = inner_hero(pre, 'Azienda', 'Persone · materiali · attenzione', ('La cura si vede', 'nei dettagli.'),
        'Kreion Group nasce dall’unione di professionisti con oltre 20 anni di esperienza e un obiettivo condiviso: dare forma a soluzioni utili, curate e su misura.',
        U + '2025/03/vetrate-risparmio-energetico-1024x683.jpg', 6, 'un progetto') + '''
<section class="sintro" aria-label="Chi siamo">
  <p class="label">Come lavoriamo</p>
  <p class="sintro-text reveal">Affianchiamo aziende, enti pubblici e privati. Uniamo competenza tecnica, materiali scelti con attenzione e capacità di adattarci a contesti diversi: dalle pellicole per vetri alla comunicazione visiva, dagli allestimenti agli interni.</p>
  <div class="stats">
    <div><strong data-count="20">0</strong><sup>+</sup><span>anni di esperienza <br>tra progetto e posa</span></div>
    <div><strong data-count="4">0</strong><span>aree di competenza <br>sotto lo stesso tetto</span></div>
    <div><strong data-count="1">0</strong><span>referente dal primo <br>sopralluogo alla fine</span></div>
  </div>
</section>
''' + open(os.path.join(ROOT, 'parts/method.html')).read() + cta(pre, 'un progetto')
    return head('Chi siamo | Kreion Group, Roma', 'Kreion Group, Roma: professionisti con oltre 20 anni di esperienza in pellicole per vetri, stampa digitale, allestimenti e interni. Un unico referente dal progetto alla posa.', 'azienda', pre, U + '2025/03/vetrate-risparmio-energetico-1024x683.jpg') + header('azienda', pre) + '\n<main>\n' + body + '</main>\n' + footer(pre)

def contatti():
    pre = '../'
    body = f'''
<section class="chero" aria-label="Contatti">
  <nav class="crumbs" aria-label="Percorso"><a href="../">Home</a><span>/</span>Contatti</nav>
  <h1><span class="eyebrow">Il prossimo passo è una conversazione</span><span class="h1-big lns"><span>Raccontaci</span><span>cosa <em>immagini.</em></span></span></h1>
  <p class="hero-sub reveal">Che sia una vetrata, un allestimento o uno spazio da rinnovare, partiamo da quello che vuoi ottenere.</p>
  <div class="c-grid">
    <a class="c-opt reveal" href="{wa('vorrei parlare del mio progetto.')}" target="_blank" rel="noopener"><small>01 / WhatsApp</small><h2>Scrivici due righe</h2><p>Dicci di cosa hai bisogno: ti rispondiamo per capire il progetto.</p><b>Apri WhatsApp</b></a>
    <a class="c-opt reveal" href="tel:+393939340749"><small>02 / Telefono</small><h2>Preferisci chiamare?</h2><p>Parli direttamente con Kreion Group.</p><b>+39 393 934 0749</b></a>
    <a class="c-opt reveal" href="mailto:info@kreiongroup.it"><small>03 / Email</small><h2>Scrivici un’email</h2><p>Per condividere dettagli, misure e foto con calma.</p><b>info@kreiongroup.it</b></a>
  </div>
</section>

<section class="where" aria-label="Dove siamo">
  <div class="wh-img" style="--img:url('{U}2025/03/pellicole-oscurate-banner-1024x683.png')">{etch(7, 'SEDE')}</div>
  <div class="wh-body">
    <p class="label">Ci trovi a Roma</p>
    <h2>Via Morsasco, 52<br><em>00166 Roma</em></h2>
    <p>Per un preventivo più preciso indica tipo di spazio, zona di Roma, misure indicative delle superfici e cosa vorresti cambiare. Se puoi, aggiungi qualche foto.</p>
    <a class="btn" href="https://maps.google.com/?q=Via+Morsasco+52,+00166+Roma" target="_blank" rel="noopener">Apri su Google Maps</a>
  </div>
</section>
'''
    return head('Contatti e preventivi | Kreion Group, Roma', 'Contatta Kreion Group a Roma, Via Morsasco 52: WhatsApp, telefono +39 393 934 0749 o email info@kreiongroup.it per un preventivo su pellicole per vetri, stampa, allestimenti e interni.', 'contatti', pre, U + '2025/03/pellicole-oscurate-banner-1024x683.png') + header('contatti', pre) + '\n<main>\n' + body + '</main>\n' + footer(pre)

def home():
    body = open(os.path.join(ROOT, 'parts/home.html')).read()
    links = ['pellicole-per-vetri/', 'stampa-digitale/', 'allestimento-eventi/', 'riqualificazione-interni/']
    parts = body.split('class="sv-link" href="')
    out = parts[0]
    for i, p in enumerate(parts[1:]):
        rest = p[p.index('"'):]
        rest = re.sub(r'^"( target="_blank" rel="noopener")?>[^<]*', '">Scopri il servizio', rest, count=1)
        out += 'class="sv-link" href="' + links[i] + rest
    body = out.replace('href="#contatti"', 'href="contatti/"')
    return (head('Pellicole per vetri a Roma, stampa digitale e allestimenti | Kreion Group',
                 'Kreion Group, Roma: pellicole per vetri antisolari, privacy e di sicurezza, stampa digitale, allestimenti eventi e riqualificazione interni. Oltre 20 anni di esperienza, dalla progettazione alla posa.',
                 '', '', U + '2026/04/banner-home-scaled-1-1024x683.jpg')
            + intro() + header('', '') + '\n<main id="top">\n' + body + '</main>\n' + footer(''))

def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(html)

if __name__ == '__main__':
    write('index.html', home())
    for slug, d in SERVICES.items():
        write(f'{slug}/index.html', service_page(slug, d))
    write('azienda/index.html', azienda())
    write('contatti/index.html', contatti())
    write('404.html', head('Pagina non trovata | Kreion Group', 'Pagina non trovata.', '', '/Kreion-Group/', U + '2025/06/1.png')
          + header('', '/Kreion-Group/') + '''
<main><section class="chero nf"><h1><span class="eyebrow">Errore 404</span><span class="h1-big lns"><span>Questo vetro</span><span><em>non c’è.</em></span></span></h1>
<p class="hero-sub reveal">La pagina che cerchi è stata spostata o non esiste più.</p><div class="hero-actions reveal"><a class="btn" href="/Kreion-Group/">Torna alla home</a></div></section></main>
''' + footer('/Kreion-Group/'))
    print('ok')
