"""Build METALON's portable, dependency-free presentation site."""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parent
DIST = ROOT / 'dist'
PHOTOS = json.loads((ROOT / 'docs/photos.json').read_text())
EMAIL = 'boban.petrovic@bulevar-company.rs'
PHONE = '+381 64 82 60 465'
MAP = 'https://www.google.com/maps/search/?api=1&query=Privrednikova+1%2C+Novi+Sad%2C+Srbija'
P = {x['filename']: x for x in PHOTOS}
CONTENT = json.loads((ROOT/'docs/content-v2.json').read_text())
HERO_IMAGES = json.loads((ROOT/'docs/hero-images.json').read_text())
CONFIG = json.loads((ROOT/'site-config.json').read_text())
SITE_URL = CONFIG['site_url'].rstrip('/')
MAP = CONFIG['map_url']

ICONS = {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6 19.8 19.8 0 0 1-3.1-8.7A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.8 2.1Z"/>',
 'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
 'pin': '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
 'cut': '<path d="M10 2h4v7l-2 3-2-3zM12 12v5M5 21h14M3 17h5m8 0h5M7 12l-2-2m12 2 2-2"/>',
 'plate': '<path d="m4 8 12-4 5 4v11L8 22l-4-4V8Zm0 0 4 4 13-4M8 12v10"/><circle cx="8" cy="7" r=".7"/><circle cx="16" cy="6" r=".7"/>',
 'flange': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="5" r=".6"/><circle cx="12" cy="19" r=".6"/><circle cx="5" cy="12" r=".6"/><circle cx="19" cy="12" r=".6"/>',
 'layers': '<path d="m3 8 9-5 9 5-9 5-9-5Zm0 5 9 5 9-5M3 18l9 5 9-5"/>',
 'sign': '<path d="M5 3h14v16H5zM8 22h8M12 19v3M8 8l2-2 2 4 2-4 2 2M8 14h8"/>',
 'repeat': '<path d="M20 7a9 9 0 0 0-15-1L3 8m0-5v5h5M4 17a9 9 0 0 0 15 1l2-2m0 5v-5h-5"/>',
 'file': '<path d="M14 2H5v20h14V7l-5-5Zm0 0v5h5M8 12h8M8 16h5"/>',
 'check': '<path d="m5 12 4 4L19 6"/>',
 'plus': '<path d="M12 5v14M5 12h14"/>',
 'close': '<path d="m6 6 12 12M6 18 18 6"/>',
 'copy': '<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M16 8V3H3v13h5"/>',
}

def icon(name, cls=''):
    return f'<svg class="icon {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def image(name, cls='', loading='lazy', alt=None, sizes='(max-width: 700px) 100vw, 50vw'):
    p=P[name]
    alt=alt or p['alt']
    return f'<img class="{cls}" src="assets/images/{p["thumbnail"]}" srcset="assets/images/{p["thumbnail"]} {p["thumbnailWidth"]}w, assets/images/{p["medium"]} 1024w, assets/images/{name} {p["width"]}w" sizes="{sizes}" width="{p["width"]}" height="{p["height"]}" loading="{loading}" decoding="async" alt="{escape(alt)}">'

def generated(name='laser-details', cls='', loading='lazy'):
    return f'<img class="{cls}" src="assets/images/{name}-1672.webp" srcset="assets/images/{name}-960.webp 960w, assets/images/{name}-1672.webp 1672w, assets/images/{name}-3840.webp 3840w" sizes="(max-width: 700px) 100vw, 60vw" width="1672" height="941" loading="{loading}" decoding="async" alt="Laserska glava i sečenje metalnog lima.">'

def cover_image(name):
    p = HERO_IMAGES[name]
    return f'<img src="assets/images/{name}-1920.webp" srcset="assets/images/{name}-960.webp 960w, assets/images/{name}-1920.webp 1920w, assets/images/{name}-3840.webp 3840w" sizes="(max-width:760px) 100vw, 50vw" width="{p["width"]}" height="{p["height"]}" fetchpriority="high" decoding="async" alt="">'

NAV = [('usluge.html','Usluge'), ('tehnologija.html','Materijali i laser'), ('galerija.html','Naši radovi'), ('nas-pogon.html','Naš pogon'), ('o-nama.html','O nama')]

def header(active):
    links=''.join(f'<a class="nav-link" href="{href}"{(" aria-current=\"page\"" if href==active else "")}>{label}</a>' for href,label in NAV)
    return f'''<a class="skip-link" href="#sadrzaj">Pređi na sadržaj</a>
    <header class="site-header"><div class="container header-inner">
      <a class="brand" href="index.html" aria-label="Metalon — početna"><img class="brand-logo" src="assets/brand/metalon-logo-light.svg" width="230" height="37" alt="METALON"><span class="brand-tagline">LASERSKO SEČENJE METALA</span></a>
      <nav id="site-nav" aria-label="Glavna navigacija">{links}<a class="nav-link nav-contact" href="kontakt.html"{(' aria-current="page"' if active=='kontakt.html' else '')}>Kontakt</a></nav>
      <a class="button button-primary header-cta" href="kontakt.html">Zatražite ponudu</a>
      <button class="menu-toggle" data-menu-toggle aria-label="Otvori meni" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
    </div></header>'''

def footer():
    return f'''<footer class="site-footer"><div class="container footer-grid">
      <div class="footer-brand"><a class="brand" href="index.html"><img class="brand-logo" src="assets/brand/metalon-logo-light.svg" width="230" height="37" alt="METALON"><span class="brand-tagline">LASERSKO SEČENJE METALA</span></a><p>Preciznost koja vašem<br>projektu daje oblik.</p><a class="parent-company" href="https://bulevar-company.rs/" target="_blank" rel="noopener">Mašinski sektor <strong>Bulevar Company</strong></a></div>
      <div><h2 class="footer-heading">Istražite</h2><ul class="footer-links"><li><a href="usluge.html">Naše usluge</a></li><li><a href="tehnologija.html">Materijali i kapaciteti</a></li><li><a href="galerija.html">Naši radovi</a></li><li><a href="nas-pogon.html">Naš pogon</a></li><li><a href="o-nama.html">O nama</a></li></ul></div>
      <div><h2 class="footer-heading">Razgovarajmo</h2><ul class="footer-links"><li><a href="tel:+381648260465">{PHONE}</a></li><li><a class="email-link" href="mailto:{EMAIL}">{EMAIL}</a></li><li>Kontakt osoba: Boban Petrović</li></ul></div>
      <div><h2 class="footer-heading">Naš pogon</h2><p>Privrednikova 1<br>Industrijska zona<br>Novi Sad, Srbija</p><a class="text-link" href="{MAP}" target="_blank" rel="noopener">Pronađite nas na mapi</a></div>
    </div><div class="container footer-bottom"><span>© 2026 METALON · Bulevar Company</span><span>Fiber laser. Metal. Preciznost.</span></div></footer>
    <div class="mobile-contact"><a href="tel:+381648260465">{icon('phone')} Pozovite</a><a href="kontakt.html">{icon('mail')} Zatražite ponudu</a></div>'''

def lightbox():
    return f'''<dialog id="lightbox" aria-labelledby="lightbox-title"><div class="lightbox-top"><span id="lightbox-count"></span><button class="icon-button" data-lightbox-close aria-label="Zatvori fotografiju">{icon('close')}</button></div><div class="lightbox-image-wrap"><img id="lightbox-image" src="assets/brand/metalon-mark.svg" alt=""></div><div class="lightbox-bottom"><div><h2 id="lightbox-title"></h2><p id="lightbox-caption"></p></div><div class="lightbox-controls"><button class="button button-outline button-small" data-lightbox-prev>Prethodna</button><button class="button button-outline button-small" data-lightbox-next>Sledeća</button></div></div></dialog>'''


def page(file, title, desc, body, dialog=False):
    meta = CONTENT['pages'].get(file, {})
    title, desc = meta.get('title', title), meta.get('description', desc)
    url = SITE_URL + ('/' if file == 'index.html' else '/' + file)
    active = 'galerija.html' if file == 'piccante.html' else file
    og_file = {'galerija.html':'piccante-panel-01.webp','piccante.html':'piccante-panel-01.webp','o-nama.html':'about-metal-1920.webp','kontakt.html':'contact-project-1920.webp'}.get(file,'laser-hero-1672.webp')
    og_image = SITE_URL + '/assets/images/' + og_file
    business_id = SITE_URL + '/#metalon'
    business = {'@type':'LocalBusiness','@id':business_id,'name':'METALON','url':SITE_URL+'/',
        'description':CONTENT['pages']['o-nama.html']['intro'],'telephone':'+381648260465','email':EMAIL,
        'logo':SITE_URL+'/assets/brand/metalon-logo-dark.svg','image':SITE_URL+'/assets/images/pogon-laser-01.webp',
        'address':{'@type':'PostalAddress','streetAddress':'Privrednikova 1','addressLocality':'Novi Sad','addressCountry':'RS'},
        'parentOrganization':{'@type':'Organization','name':'Bulevar Company d.o.o. Novi Sad','url':'https://bulevar-company.rs/'},
        'hasMap':MAP,
        'hasOfferCatalog':{'@type':'OfferCatalog','name':'Lasersko sečenje metala','itemListElement':[
            {'@type':'Offer','itemOffered':{'@type':'Service','name':s[2],'url':SITE_URL+'/usluge.html#'+s[0]}} for s in SERVICES]}}
    page_type = {'o-nama.html':'AboutPage','kontakt.html':'ContactPage','galerija.html':'CollectionPage'}.get(file,'WebPage')
    webpage = {'@type':page_type,'@id':url+'#page','url':url,'name':title+' | METALON','description':desc,
        'inLanguage':'sr-Latn-RS','isPartOf':{'@id':SITE_URL+'/#website'},'about':{'@id':business_id}}
    graph = [business, {'@type':'WebSite','@id':SITE_URL+'/#website','url':SITE_URL+'/', 'name':'METALON','inLanguage':'sr-Latn-RS','publisher':{'@id':business_id}}, webpage]
    labels = {'usluge.html':'Usluge','tehnologija.html':'Materijali i laser','galerija.html':'Naši radovi','nas-pogon.html':'Naš pogon','o-nama.html':'O nama','kontakt.html':'Kontakt','piccante.html':'Piccante'}
    if file in labels:
        crumbs = [{'@type':'ListItem','position':1,'name':'Početna','item':SITE_URL+'/'}]
        if file == 'piccante.html':
            crumbs.append({'@type':'ListItem','position':2,'name':'Naši radovi','item':SITE_URL+'/galerija.html'})
        crumbs.append({'@type':'ListItem','position':len(crumbs)+1,'name':labels[file],'item':url})
        graph.append({'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':crumbs})
        webpage['breadcrumb'] = {'@id':url+'#breadcrumb'}
    schema = json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False).replace('</',r'<\/')
    preload = '<link rel="preload" as="image" href="assets/images/laser-hero-1672.webp" imagesrcset="assets/images/laser-hero-960.webp 960w, assets/images/laser-hero-1672.webp 1672w, assets/images/laser-hero-2560.webp 2560w, assets/images/laser-hero-3840.webp 3840w" imagesizes="100vw">' if file == 'index.html' else ''
    robots = 'noindex, follow' if file == '404.html' else 'index, follow, max-image-preview:large'
    html = f'''<!doctype html>
<html lang="sr-Latn-RS"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#111719">
<title>{escape(title)} | METALON</title><meta name="description" content="{escape(desc)}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:locale" content="sr_RS"><meta property="og:site_name" content="METALON"><meta property="og:title" content="{escape(title)} | METALON"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{og_image}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="assets/brand/favicon.svg"><link rel="stylesheet" href="assets/site.css?v=2"><link rel="preload" href="assets/fonts/space-grotesk-bold.woff" as="font" type="font/woff" crossorigin>{preload}<script>document.documentElement.classList.add('js');</script><script src="assets/site.js?v=2" defer></script><script type="application/ld+json">{schema}</script></head>
<body class="page-{file.replace('.html','')}">{header(active)}<main id="sadrzaj">{body}</main>{footer()}{lightbox() if dialog else ''}</body></html>'''
    (DIST/file).write_text(html,encoding='utf-8')

SERVICES=[
 ('secenje','cut','Lasersko sečenje limova','Precizne konture i otvori u crnom limu, inoxu i aluminijumu. Delovi izrađeni prema vašem tehničkom crtežu.','Crni lim · Inox · Aluminijum'),
 ('nosaci','plate','Nosači i anker ploče','Ravni nosači, anker ploče i spojni elementi za konstrukcije i montažu, sa rasporedom otvora po projektu.','Konstrukcije · Montaža'),
 ('prirubnice','flange','Prirubnice i mašinski delovi','Prirubnice, poklopci, podložne ploče i drugi ravni metalni elementi za pojedinačnu ili serijsku izradu.','Delovi po crtežu'),
 ('prefabrikacija','layers','Elementi za prefabrikaciju','Sečenje i priprema kompleta limenih elemenata za naredne faze izrade i uklapanje u vaš proizvodni proces.','Priprema · Kompleti delova'),
 ('reklame','sign','Natpisi i dekorativni paneli','Logotipi, metalni natpisi i paneli za reklamne toteme, enterijer i eksterijer. Ideja pretočena u metal.','Totemi · Logotipi · Dekor'),
 ('serije','repeat','Prototipi i ponovljene serije','Od probnog komada do ponovljene serije. Materijal, geometriju i količinu usaglašavamo prema nameni.','Pojedinačni komadi · Serije')
]

def service_cards():
    return '<div class="service-grid">'+''.join(f'''<a class="service-card" href="usluge.html#{s[0]}"><div class="service-icon">{icon(s[1])}</div><h3>{s[2]}</h3><p>{s[3]}</p><div class="service-card-footer"><span>{s[4]}</span>{icon('plus')}</div></a>''' for s in SERVICES)+'</div>'

def cta(title='Imate crtež. Mi imamo precizan rez.', text='Pošaljite materijal, debljinu i količinu. Zajedno ćemo definisati sledeći korak.'):
    return f'''<section class="cta-band"><div class="container cta-inner"><div><p class="eyebrow">VAŠ SLEDEĆI PROJEKAT</p><h2>{title}</h2><p>{text}</p></div><a class="button button-light" href="kontakt.html">Zatražite ponudu</a></div></section>'''

def heading(kicker,title,summary,light=False):
    covers = {
      'Usluge':('usluge.html','metal-parts','72% 50%'),
      'Materijali i laser':('tehnologija.html','laser-details','65% 50%'),
      'Naši radovi':('galerija.html','piccante-panel-01.webp','50% 72%'),
      'Piccante':('piccante.html','piccante-panel-03.webp','50% 68%'),
      'Naš pogon':('nas-pogon.html','pogon-laser-01.webp','50% 58%'),
      'O nama':('o-nama.html','about-metal','65% 55%'),
      'Kontakt':('kontakt.html','contact-project','64% 65%')}
    file, name, position = covers.get(kicker, ('404.html','metal-parts','72% 50%'))
    meta = CONTENT['pages'].get(file,{})
    title, summary = meta.get('h1',title), meta.get('intro',summary)
    if name in HERO_IMAGES:
        art = cover_image(name)
    elif name == 'metal-parts':
        art = '<img src="assets/images/metal-parts-1822.webp" srcset="assets/images/metal-parts-960.webp 960w, assets/images/metal-parts-1822.webp 1822w, assets/images/metal-parts-3840.webp 3840w" sizes="(max-width:760px) 100vw, 50vw" width="1822" height="863" fetchpriority="high" alt="">'
    elif name.endswith('.webp'):
        art = image(name,loading='eager',sizes='(max-width:760px) 100vw, 50vw')
    else:
        art = generated(name,loading='eager')
    art = re.sub(r'alt="[^"]*"', 'alt=""', art)
    mobile_position = HERO_IMAGES.get(name,{}).get('mobile_position',position)
    parent = '<a href="galerija.html">Naši radovi</a><span aria-hidden="true">/</span>' if kicker == 'Piccante' else ''
    eyebrow = 'LASERSKO SEČENJE METALA · USLUGE' if kicker == 'Usluge' else kicker.upper()
    return f'''<section class="page-hero page-hero-cover"><div class="page-hero-media" style="--hero-position:{position};--hero-position-mobile:{mobile_position}" aria-hidden="true">{art}</div><div class="container"><div class="page-hero-copy"><nav class="breadcrumb" aria-label="Putanja stranice"><a href="index.html">Početna</a><span aria-hidden="true">/</span>{parent}<span aria-current="page">{kicker}</span></nav><p class="eyebrow">{eyebrow}</p><h1 class="page-title">{title}</h1><p class="page-summary">{summary}</p></div></div></section>'''

def process():
    return f'''<section class="section paper-section"><div class="container"><div class="section-head"><div><p class="eyebrow">JASAN DOGOVOR. DOBAR REZULTAT.</p><h2>Od crteža do<br>gotovog elementa.</h2></div><p class="section-intro">Svaki projekat počinje razumevanjem onoga što vam je potrebno.</p></div><div class="process-grid"><article class="process-item">{icon('file')}<h3>Pošaljite zahtev</h3><p>Crtež ili skica, vrsta materijala, debljina i potrebna količina.</p></article><article class="process-item">{icon('layers')}<h3>Usaglašavamo izradu</h3><p>Proveravamo geometriju i mogućnosti sečenja, pa dogovaramo ponudu i rok.</p></article><article class="process-item">{icon('cut')}<h3>Sečemo po meri</h3><p>Pripremamo program i izrađujemo dogovorene elemente na CNC fiber laseru.</p></article><article class="process-item">{icon('check')}<h3>Preuzimate delove</h3><p>Dogovaramo preuzimanje izrađenih elemenata i naredne korake za vaš projekat.</p></article></div></div></section>'''

def plate_svg(kind):
    if kind=='steel':
        shape='<path d="M60 80 250 40 330 105 140 150Z"/><path d="M60 80v22l80 72 190-45v-24M140 150v24"/><ellipse cx="130" cy="84" rx="10" ry="5"/><ellipse cx="236" cy="66" rx="10" ry="5"/><ellipse cx="171" cy="122" rx="10" ry="5"/><ellipse cx="279" cy="97" rx="10" ry="5"/>'
    elif kind=='inox':
        shape='<ellipse cx="192" cy="105" rx="112" ry="67"/><ellipse cx="192" cy="105" rx="58" ry="34"/><path d="M80 105v15c0 37 50 67 112 67s112-30 112-67v-15"/><ellipse cx="192" cy="55" rx="8" ry="5"/><ellipse cx="108" cy="104" rx="8" ry="5"/><ellipse cx="276" cy="104" rx="8" ry="5"/><ellipse cx="192" cy="155" rx="8" ry="5"/>'
    else:
        shape='<path d="m60 100 165-62 100 48-165 63ZM60 100v15l100 49 165-62V86M160 149v15M100 102l128-48M131 118l128-48M163 134l128-48"/>'
    return f'<svg viewBox="0 0 390 210" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true">{shape}</svg>'

MATERIALS=[
 ('steel','Crni lim','16','Ugljenični čelik','Pouzdana osnova za konstrukcione, spojne i mašinske elemente.','Anker ploče · Nosači · Prirubnice'),
 ('inox','Inox','12','Nerđajući čelik','Za elemente kod kojih su važni namena materijala, uredne konture i izgled.','Oprema · Natpisi · Dekorativni paneli'),
 ('aluminium','Aluminijum','10','Aluminijumske legure','Laki metalni elementi i precizno oblikovani delovi prema dokumentaciji.','Paneli · Poklopci · Delovi po meri')
]

def materials():
    tabs=''.join(f'<button class="material-tab{(" is-active" if i==0 else "")}" role="tab" id="tab-{m[0]}" aria-controls="panel-{m[0]}" aria-selected="{str(i==0).lower()}" tabindex="{0 if i==0 else -1}" data-material-tab="{m[0]}">{m[1]}</button>' for i,m in enumerate(MATERIALS))
    panels=''.join(f'''<div class="material-panel" role="tabpanel" id="panel-{m[0]}" aria-labelledby="tab-{m[0]}" data-material-panel="{m[0]}"{(' hidden' if i else '')}><div><p class="material-label">{m[3]}</p><div class="material-number"><span>do</span> {m[2]} <span>mm</span></div><p>{m[4]}</p><p class="material-apps">{m[5]}</p><a class="text-link" href="kontakt.html?material={m[0]}">Pošaljite upit za ovaj materijal</a></div><div class="material-visual">{plate_svg(m[0])}</div></div>''' for i,m in enumerate(MATERIALS))
    return f'''<section class="section light-section" id="materijali"><div class="container"><div class="section-head"><div><p class="eyebrow">MATERIJALI I MOGUĆNOSTI</p><h2>Pravi materijal.<br>Precizan oblik.</h2></div><p class="section-intro">Lasersko sečenje crnog lima, inoxa i aluminijuma za elemente koji odgovaraju nameni vašeg projekta.</p></div><div class="material-layout"><div class="material-tabs" role="tablist" aria-label="Izaberite materijal">{tabs}</div>{panels}</div></div></section>'''

def home():
    body=f'''<section class="hero"><img class="hero-image" src="assets/images/laser-hero-1672.webp" srcset="assets/images/laser-hero-960.webp 960w, assets/images/laser-hero-1672.webp 1672w, assets/images/laser-hero-2560.webp 2560w, assets/images/laser-hero-3840.webp 3840w" sizes="100vw" width="1672" height="941" fetchpriority="high" alt="Laserska glava pri sečenju metalnog lima."><div class="hero-shade"></div><div class="container hero-content"><div class="hero-copy"><p class="eyebrow">FIBER LASER · NOVI SAD</p><h1>Metal dobija<br><span class="accent">pravi oblik.</span></h1><p>Lasersko sečenje limova i izrada metalnih elemenata po vašem crtežu. U našem pogonu u Novom Sadu oblikujemo crni lim, inox i aluminijum za konstrukcije, proizvodnju i metalne natpise.</p><div class="hero-actions"><a class="button button-primary" href="kontakt.html">Zatražite ponudu</a><a class="button button-secondary" href="usluge.html">Istražite usluge</a></div><div class="hero-meta"><span>Crni lim</span><span>Inox</span><span>Aluminijum</span></div></div></div><div class="container hero-bottom"><div class="hero-specs"><div class="hero-spec"><strong>6 <span>kW</span></strong><span>SNAGA FIBER LASERA</span></div><div class="hero-spec"><strong>3.000 × 1.500 <span>mm</span></strong><span>RADNI FORMAT</span></div></div></div></section>
    <div class="trust-strip"><div class="container trust-inner"><span class="trust-item">{icon('file')} Izrada po crtežu</span><span class="trust-item">{icon('repeat')} Komadi i serije</span><span class="trust-item">{icon('pin')} Proizvodnja u Novom Sadu</span><span class="trust-item trust-company">Deo kompanije <strong>Bulevar Company</strong></span></div></div>
    <section class="section light-section" id="usluge"><div class="container"><div class="section-head"><div><p class="eyebrow">ŠTA MOŽEMO ZA VAŠ PROJEKAT</p><h2>Vaša ideja.<br>Naš sledeći rez.</h2></div><p class="section-intro">Od anker ploče do prepoznatljivog metalnog natpisa — pripremamo i sečemo elemente koji imaju tačnu namenu.</p></div>{service_cards()}</div></section>
    <section class="section dark-section"><div class="container feature-grid"><figure class="feature-image">{generated()}</figure><div class="feature-copy"><p class="eyebrow">TEHNOLOGIJA IZA SVAKOG REZA</p><h2>Snaga lasera.<br>Kontrola detalja.</h2><p>CHI-TECH CT3015D sa Maxphotonics izvorom od 6 kW i automatskim fokusiranjem namenjen je sečenju metalnih limova, od jednostavnih kontura do složenih detalja.</p><div class="feature-stats"><div class="feature-stat"><strong>6 kW</strong><span>Maxphotonics izvor</span></div><div class="feature-stat"><strong>3.000 × 1.500</strong><span>radni format u milimetrima</span></div></div><a class="button button-outline" href="tehnologija.html">Upoznajte naš laser</a> <a class="text-link" href="nas-pogon.html">Pogledajte naš pogon</a></div></div></section>
    {materials()}
    <section class="section paper-section"><div class="container project-grid"><div class="project-copy"><p class="eyebrow">IZ NAŠEG POGONA</p><h2>Piccante.<br>Identitet u metalu.</h2><p class="lead">Od digitalnog crteža do isečenog panela za reklamni totem.</p><p>Logotip i natpis restorana Piccante pretočeni su u metalni panel. Pogledajte stvarne fotografije pripreme i izrađenog elementa u našem pogonu.</p><div class="project-meta"><span>Metalna signalizacija</span><span>Lasersko sečenje</span></div><a class="button button-primary" href="piccante.html">Pogledajte projekat</a></div><div class="project-visual"><div class="project-main">{image('piccante-panel-01.webp')}</div><div class="project-small">{image('piccante-priprema-02.webp')}</div><span class="project-label">PICCANTE / PANEL ZA TOTEM</span></div></div></section>
    {process()}
    <section class="about-band"><div class="container about-band-inner"><div><p class="eyebrow">METALON × BULEVAR COMPANY</p><h2>Bulevar Company.<br>Posvećeni obradi metala.</h2></div><div><p>METALON je ogranak mašinskog sektora kompanije Bulevar Company. U pogonu u Novom Sadu laserski sečemo limove i pripremamo metalne elemente za konstrukcije, proizvodnju, natpise i dekorativne primene.</p><a class="text-link" href="o-nama.html">Više o nama</a></div></div></section>{cta()}'''
    page('index.html','Lasersko sečenje metala u Novom Sadu', 'METALON, mašinski sektor Bulevar Company. Fiber laser 6 kW, sečenje crnog lima, inoxa i aluminijuma. Privrednikova 1, Novi Sad.', body)

DETAILS={
 'secenje':('Precizna osnova za vaš sledeći proizvod.','Spoljašnje konture, unutrašnji otvori, prorezi i složeniji oblici seku se prema usaglašenom crtežu. Radni format od 3.000 × 1.500 mm omogućava pripremu pojedinačnih pozicija i rasporeda više delova na tabli.',['Sečenje ravnih metalnih limova','Konture, otvori i prorezi po crtežu','Crni lim, inox i aluminijumske legure']),
 'nosaci':('Detalji na kojima konstrukcija počiva.','Izrađujemo ravne nosače, anker ploče i spojne pločice prema dimenzijama i rasporedu otvora iz vaše dokumentacije. Ovakvi elementi namenjeni su daljoj montaži i uklapanju u konstrukciju.',['Anker i podložne ploče','Ravni nosači i spojne pločice','Položaji i oblici otvora prema projektu']),
 'prirubnice':('Geometrija usklađena sa namenom.','Laserski sečemo prirubnice, poklopce, prstenove i druge ravne mašinske elemente. Pre izrade usaglašavamo materijal, debljinu i potrebnu količinu.',['Prirubnice i prstenovi','Poklopci i podložne ploče','Pojedinačne pozicije i ponovljene serije']),
 'prefabrikacija':('Pripremljeno za sledeću fazu.','Sečemo limene pozicije i komplete delova koji se dalje ugrađuju ili obrađuju u vašem proizvodnom procesu. Na osnovu dokumentacije definišemo raspored elemenata i obim izrade.',['Sečenje elemenata za prefabrikaciju','Kompleti limenih pozicija','Priprema delova za dalju izradu']),
 'reklame':('Metal koji prenosi prepoznatljivost.','Natpisi, logotipi i dekorativne perforacije pretvaraju metalni panel u prepoznatljiv deo prostora. Konture i detalje prilagođavamo načinu sečenja i nameni panela.',['Paneli za reklamne toteme','Metalni logotipi i natpisi','Dekorativni elementi za enterijer i eksterijer']),
 'serije':('Od prvog komada do sledeće serije.','Kada razvijate novi deo ili ponavljate postojeću poziciju, polazimo od istih podataka: crteža, materijala, debljine i količine. Mogućnost izrade, cenu i rok potvrđujemo za svaki upit.',['Probni i pojedinačni komadi','Male i ponovljene serije','Izrada prema usaglašenoj dokumentaciji'])
}

def services_page():
    detail=''
    for i,s in enumerate(SERVICES):
        d=DETAILS[s[0]]
        art=('<figure class="service-detail-art">'+image('piccante-panel-02.webp')+'</figure>') if s[0]=='reklame' else f'<div class="service-detail-art technical-art"><div class="technical-icon">{icon(s[1])}</div><span>{s[4]}</span></div>'
        detail+=f'''<article class="service-detail" id="{s[0]}"><div class="service-detail-copy"><p class="eyebrow">{s[4]}</p><h2>{s[2]}</h2><h3>{d[0]}</h3><p>{d[1]}</p><ul class="check-list">{''.join(f'<li>{icon("check")}{x}</li>' for x in d[2])}</ul><a class="button button-primary" href="kontakt.html?service={s[0]}">Upit za ovu uslugu</a></div>{art}</article>'''
    body=heading('Usluge','Precizno sečenje.<br>Široka primena.','Metalni elementi za konstrukcije, proizvodnju, signalizaciju i prostor. Izrada prema vašem crtežu i konkretnom zadatku.')+f'''<div class="service-jump"><div class="container">{''.join(f'<a href="#{s[0]}">{s[2]}</a>' for s in SERVICES)}</div></div><section class="section light-section"><div class="container services-detail-list">{detail}</div></section>'''+process()+cta()
    page('usluge.html','Usluge laserskog sečenja i prefabrikacije limova','Sečenje limova, nosači, prirubnice, anker ploče, metalni natpisi i paneli. METALON — izrada po crtežu u Novom Sadu.',body)

def technology_page():
    data=CONTENT['materials_section']
    body=heading('Materijali i laser','','')
    body+=f'''<section class="section light-section"><div class="container split-grid"><figure class="editorial-image">{image('pogon-laser-01.webp')}<figcaption>CHI-TECH CT3015D u pogonu Metalon, Novi Sad.</figcaption></figure><div class="text-stack"><p class="eyebrow">FIBER LASER ZA SEČENJE LIMOVA</p><h2>CHI-TECH<br><span class="accent">CT3015D.</span></h2><p class="lead">Maxphotonics izvor. Automatski fokus. CNC upravljanje.</p><p>Osnova naše proizvodnje je fiber laser snage 6 kW, namenjen sečenju ravnih limova. Spoljašnje konture, otvori i prorezi izrađuju se prema tehničkom crtežu, bilo da je reč o jednom elementu ili kompletu delova za dalju izradu.</p><p>Radni format 3.000 × 1.500 mm povezuje mogućnost obrade većih panela sa rasporedom više manjih pozicija na jednoj tabli. Zaštitna kabina, izmenjivi stolovi i segmentni odsis čine deo opreme našeg pogona.</p><div class="feature-stats"><div class="feature-stat"><strong>6 kW</strong><span>snaga laserskog izvora</span></div><div class="feature-stat"><strong>3 × 1,5 m</strong><span>radni format</span></div></div><a class="text-link" href="nas-pogon.html">Pogledajte opremu i naš pogon</a></div></div></section>'''
    body+=materials()
    table_rows=''.join('<tr><th scope="row">'+r[0]+'</th><td>'+r[1]+'</td><td>'+r[2]+'</td></tr>' for r in data['rows'])
    body+=f'''<section class="section paper-section" id="kapaciteti"><div class="container"><div class="section-head"><div><p class="eyebrow">MATERIJALI ZA VAŠ PROJEKAT</p><h2>Od izbora lima<br>do gotovog elementa.</h2></div><p class="section-intro">{data['intro']}</p></div><div class="table-wrap"><table class="spec-table"><caption>Materijali i debljine sečenja</caption><thead><tr><th scope="col">Materijal</th><th scope="col">Debljina lima</th><th scope="col">Primena</th></tr></thead><tbody>{table_rows}</tbody></table></div></div></section>'''
    specs=''.join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a,b in data['machine_facts'])
    body+=f'''<section class="section light-section"><div class="container"><div class="section-head"><div><p class="eyebrow">NAŠA OPREMA</p><h2>Tehnologija iza<br>svakog reza.</h2></div><p class="section-intro">Laserska glava Raytools sa automatskim fokusiranjem i sistem CypCut povezuju pripremu programa sa CNC sečenjem.</p></div><div class="table-wrap"><table class="spec-table spec-table-compact"><caption>CHI-TECH CT3015D — osnovni podaci</caption><tbody>{specs}</tbody></table></div></div></section>'''+cta('Izaberimo materijal za vaš projekat.','Pošaljite crtež, dimenzije i količinu. Dogovorićemo detalje izrade i pripremiti ponudu.')
    page('tehnologija.html','','',body)

def gallery_page():
    c=CONTENT['project_card']
    body=heading('Naši radovi','','')
    body+=f'''<section class="section light-section"><div class="container"><article class="project-feature"><a class="project-feature-image" href="piccante.html" aria-label="Pogledajte projekat Piccante — metalni panel za totem">{image(c['image'],alt=c['image_alt'])}<span class="gallery-zoom">{icon('plus')}</span></a><div class="project-feature-copy"><p class="eyebrow">METALNA SIGNALIZACIJA</p><h2>Piccante.<br>Panel za reklamni totem.</h2><p>Prepoznatljiv logotip i naziv restorana preneli smo u metalni panel. Od pripreme crteža do izrezanih kontura, projekat pokazuje kako lasersko sečenje povezuje vizuelni identitet i funkciju metalnog elementa.</p><dl class="project-facts"><div><dt>Klijent</dt><dd>Restoran Piccante</dd></div><div><dt>Radovi</dt><dd>Lasersko sečenje panela</dd></div><div><dt>Namena</dt><dd>Reklamni totem</dd></div><div><dt>Izrada</dt><dd>Metalon, Novi Sad</dd></div></dl><a class="button button-primary" href="piccante.html">Pogledajte projekat</a></div></article></div></section>'''
    body+=cta('Vaš projekat je sledeći.','Od tehničkog elementa do prepoznatljivog metalnog natpisa — pošaljite nam šta želite da izradite.')
    page('galerija.html','','',body)

def story_gallery(items):
    return '<div class="photo-story-grid">'+''.join(f'''<figure class="photo-story-item"><a class="photo-story-link" href="assets/images/{p['image']}" data-lightbox data-title="{escape(p['title'])}" aria-label="Uvećaj: {escape(p['title'])}">{image(p['image'],alt=p['alt'],sizes='(max-width:640px) 100vw, (max-width:1120px) 50vw, 420px')}<span class="gallery-zoom">{icon('plus')}</span></a></figure>''' for p in items)+'</div>'

def piccante_page():
    c=CONTENT['piccante']
    by_name={x['image']:x for x in CONTENT['piccante_gallery']}
    ordered=[by_name[n] for n in ['piccante-priprema-02.webp','piccante-priprema-01.webp','piccante-priprema-03.webp','piccante-panel-01.webp','piccante-panel-02.webp','piccante-panel-03.webp']]
    body=heading('Piccante','','')
    body+=f'''<section class="section light-section"><div class="container"><div class="case-layout"><div class="case-body"><p class="eyebrow">PANEL ZA REKLAMNI TOTEM</p><h2>{c['heading']}</h2><p class="lead">{c['lead']}</p>{''.join('<p>'+p+'</p>' for p in c['paragraphs'])}</div><aside class="case-facts"><h2>O projektu</h2><dl><div><dt>Klijent</dt><dd>Restoran Piccante</dd></div><div><dt>Izrađeni element</dt><dd>Metalni panel za totem</dd></div><div><dt>Obuhvat radova</dt><dd>Priprema crteža i lasersko sečenje logotipa i natpisa</dd></div><div><dt>Mesto izrade</dt><dd>Metalon, Novi Sad</dd></div></dl><a class="text-link" href="usluge.html#reklame">Metalni natpisi i paneli</a></aside></div><div class="project-stages"><article><p class="eyebrow">01 / PRIPREMA</p><h3>Od motiva do crteža</h3><p>Konture logotipa i natpisa pripremaju se kao deo kompozicije metalnog panela.</p></article><article><p class="eyebrow">02 / SEČENJE</p><h3>Izrez koji oblikuje detalj</h3><p>Program vodi lasersku glavu duž pripremljenih kontura i unutrašnjih otvora.</p></article><article><p class="eyebrow">03 / REZULTAT</p><h3>Prepoznatljiv panel</h3><p>Natpis i grafički motiv restorana izvedeni su izrezima u ravnom limu.</p></article></div></div></section><section class="section paper-section"><div class="container"><div class="section-head"><div><p class="eyebrow">GALERIJA PROJEKTA</p><h2>Od pripreme<br>do izrađenog panela.</h2></div><a class="text-link" href="galerija.html">Svi projekti</a></div>{story_gallery(ordered)}</div></section>'''+cta('Vaš identitet, oblikovan u metalu.','Pošaljite logotip, crtež ili ideju za metalni natpis, panel ili element reklamnog totema.')
    page('piccante.html','','',body,dialog=True)

def workshop_page():
    c=CONTENT['workshop']
    by_name={x['image']:x for x in CONTENT['workshop_gallery']}
    ordered=[by_name[n] for n in ['pogon-laser-01.webp','pogon-laser-02.webp','pogon-laser-03.webp','priprema-upravljacki-panel.webp','pogon-radni-sto.webp','pogon-kabina.webp']]
    body=heading('Naš pogon','','')
    body+=f'''<section class="section light-section"><div class="container workshop-intro"><div class="text-stack"><p class="eyebrow">LASERSKO SEČENJE U NOVOM SADU</p><h2>{c['heading']}</h2><p class="lead">{c['lead']}</p>{''.join('<p>'+p+'</p>' for p in c['paragraphs'][:3])}<a class="text-link" href="tehnologija.html">Materijali i kapaciteti našeg lasera</a></div><aside class="workshop-location"><h2>Posetite naš pogon</h2><address>Privrednikova 1<br>Industrijska zona<br>Novi Sad, Srbija</address><p>Dolazak i preuzimanje izrađenih elemenata dogovaramo direktno sa vama.</p><p><a href="tel:+381648260465">{PHONE}</a><br>Boban Petrović</p><a class="button button-primary" href="{MAP}" target="_blank" rel="noopener">Otvorite lokaciju</a></aside></div></section><section class="section paper-section"><div class="container"><div class="section-head"><div><p class="eyebrow">OPREMA I RADNI PROSTOR</p><h2>Pogled iz našeg pogona.</h2></div><p class="section-intro">Fiber laser, priprema programa i radni prostor u kome nastaju metalni elementi po vašem crtežu.</p></div>{story_gallery(ordered)}</div></section>'''+cta()
    page('nas-pogon.html','','',body,dialog=True)

def about_page():
    c=CONTENT['about']
    body=heading('O nama','','')
    body+=f'''<section class="section light-section"><div class="container split-grid"><div class="text-stack"><p class="eyebrow">METALON I BULEVAR COMPANY</p><h2>{c['heading']}</h2><p class="lead">Metalon je ogranak mašinskog sektora kompanije Bulevar Company d.o.o. Novi Sad, koji čine ljudi, oprema i procesi usmereni na lasersko sečenje i pripremu metalnih elemenata.</p><p>{c['paragraphs'][0]}</p><p>{c['paragraphs'][1]}</p><a class="button button-primary" href="usluge.html">Upoznajte naše usluge</a></div><figure class="editorial-image about-portrait">{image('pogon-laser-02.webp')}<figcaption>Metalon — pogon za lasersko sečenje u Novom Sadu.</figcaption></figure></div></section>
    <section class="section paper-section"><div class="container"><div class="section-head"><div><p class="eyebrow">NAŠ FOKUS</p><h2>Metalni elementi<br>sa konkretnom namenom.</h2></div><p class="section-intro">Povezujemo pripremu dokumentacije, izbor materijala i sečenje. Svaki deo posmatramo kroz ono što treba da postane u vašem projektu.</p></div><div class="value-grid"><article class="value-card">{icon('plate')}<h3>Konstrukcije i proizvodnja</h3><p>Ravni nosači, anker ploče, prirubnice, poklopci i spojni elementi prema tehničkom crtežu. Pojedinačne pozicije i kompleti za dalju izradu.</p></article><article class="value-card">{icon('sign')}<h3>Natpisi i metalni paneli</h3><p>Logotipi, slova i dekorativne konture za signalizaciju, reklamne toteme, enterijer i eksterijer. Vizuelni identitet prenesen u metal.</p></article><article class="value-card">{icon('repeat')}<h3>Komadi i serije</h3><p>Od prvog probnog komada do ponovljene serije. Vrstu materijala, količinu, obim izrade i rok usaglašavamo sa potrebama projekta.</p></article></div></div></section>
    <section class="section light-section"><div class="container workshop-intro"><div class="text-stack"><p class="eyebrow">SARADNJA SA METALONOM</p><h2>Jasan zahtev.<br>Pažljivo pripremljena izrada.</h2><p>{c['paragraphs'][2]}</p><p>{c['paragraphs'][3]}</p><a class="text-link" href="nas-pogon.html">Upoznajte naš pogon</a></div><div class="text-stack"><p class="lead">Deo Bulevar Company, na adresi vašeg sledećeg projekta.</p><p>{c['paragraphs'][4]}</p><a class="button button-primary" href="kontakt.html">Razgovarajmo o projektu</a></div></div></section>'''+cta()
    page('o-nama.html','','',body)

FAQ=[(x['question'],x['answer']) for x in CONTENT['contact_faq']]

def contact_page():
    opts=''.join(f'<option value="{s[0]}">{s[2]}</option>' for s in SERVICES)
    body=heading('Kontakt','Dobar projekat<br>počinje razgovorom.','Pozovite nas ili pripremite upit. Crtež, materijal i količina daju nam dobru osnovu za konkretnu ponudu.')
    body+=f'''<section class="section light-section"><div class="container contact-layout"><div class="contact-info"><p class="eyebrow">DIREKTNO DO NAS</p><h2>Recite nam<br>šta vam treba.</h2><div class="contact-item"><div class="contact-icon">{icon('phone')}</div><div><span class="contact-small">TELEFON</span><a class="contact-value" href="tel:+381648260465">{PHONE}</a><span>Boban Petrović</span></div><button class="icon-button" data-copy-phone aria-label="Kopiraj broj telefona">{icon('copy')}</button></div><div class="contact-item"><div class="contact-icon">{icon('mail')}</div><div><span class="contact-small">E-MAIL</span><a class="contact-value email-link" href="mailto:{EMAIL}">{EMAIL}</a></div><button class="icon-button" data-copy-email aria-label="Kopiraj e-mail adresu">{icon('copy')}</button></div><div class="contact-item"><div class="contact-icon">{icon('pin')}</div><div><span class="contact-small">POGON</span><p class="contact-value">Privrednikova 1</p><span>Industrijska zona, Novi Sad</span><a class="text-link" href="{MAP}" target="_blank" rel="noopener">Otvorite mapu</a></div></div><p class="copy-status" id="copy-status" role="status" aria-live="polite"></p><div class="contact-tip"><h3>Imate tehnički crtež?</h3><p>Priložite ga u svojoj e-mail aplikaciji, zajedno sa materijalom, debljinom i količinom. Za brzi dogovor možete nas i pozvati.</p></div></div>
    <div class="contact-form-card"><p class="eyebrow">UPIT ZA PONUDU</p><h2>Vaš projekat,<br>na jednom mestu.</h2><p class="form-help">Unesite osnovne podatke o projektu i pripremite upit za naš tim.</p><form id="inquiry-form"><div class="form-grid"><div class="form-field"><label for="name">Ime i prezime <span>*</span></label><input id="name" name="name" autocomplete="name" maxlength="100" required></div><div class="form-field"><label for="company">Naziv firme</label><input id="company" name="company" autocomplete="organization" maxlength="120"></div><div class="form-field"><label for="email">Vaš e-mail <span>*</span></label><input id="email" name="email" type="email" autocomplete="email" maxlength="150" required></div><div class="form-field"><label for="phone">Vaš telefon</label><input id="phone" name="phone" type="tel" autocomplete="tel" maxlength="40"></div><div class="form-field field-full"><label for="service">Šta želite da izradite?</label><select id="service" name="service"><option value="">Izaberite uslugu</option>{opts}<option value="drugo">Drugi zahtev / potreban savet</option></select></div><div class="form-field"><label for="material">Materijal</label><select id="material" name="material"><option value="">Izaberite materijal</option><option value="steel">Crni lim / ugljenični čelik</option><option value="inox">Inox</option><option value="aluminium">Aluminijum / aluminijumska legura</option><option value="other">Drugi materijal</option><option value="advice">Potreban mi je savet</option></select></div><div class="form-field"><label for="thickness">Debljina lima (mm)</label><input id="thickness" name="thickness" type="number" min="0.1" max="100" step="0.1" inputmode="decimal" placeholder="npr. 4"></div><div class="form-field field-full"><label for="quantity">Potrebna količina</label><input id="quantity" name="quantity" maxlength="80" placeholder="npr. 20 komada ili više različitih pozicija"></div><div class="form-field field-full"><label for="message">Opišite projekat <span>*</span></label><textarea id="message" name="message" rows="5" maxlength="2000" required placeholder="Dimenzije, namena, željeni rok i sve što je važno za izradu."></textarea></div></div><div class="form-actions"><button class="button button-primary" type="submit">Pripremi upit</button><span>Polja označena zvezdicom su obavezna.</span></div></form><noscript><p>Pišite nam na <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></noscript><section class="inquiry-preview" id="inquiry-preview" hidden aria-labelledby="preview-title"><h3 id="preview-title">Vaš upit je pripremljen</h3><pre class="inquiry-text" id="inquiry-text"></pre><div class="form-actions"><a class="button button-primary" id="inquiry-mailto" href="mailto:{EMAIL}">Nastavi na e-mail</a><button class="button button-secondary" type="button" data-copy-inquiry>Kopiraj tekst upita</button></div><p class="form-help">Uz poruku priložite crtež ili skicu.</p></section><p class="copy-status" id="inquiry-status" role="status" aria-live="polite"></p></div></div></section>
    <section class="section paper-section faq-section"><div class="container faq-layout"><div><p class="eyebrow">KORISNO PRE UPITA</p><h2>Česta pitanja.<br>Jasni odgovori.</h2></div><div class="faq-list">{''.join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q,a in FAQ)}</div></div></section>'''
    page('kontakt.html','Kontakt i upit za lasersko sečenje — Novi Sad','Kontakt METALON / Bulevar Company: +381 64 82 60 465, boban.petrovic@bulevar-company.rs. Privrednikova 1, Industrijska zona, Novi Sad.',body)

for fn in (home, services_page, technology_page, gallery_page, piccante_page, workshop_page, about_page, contact_page):
    fn()
(DIST/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+SITE_URL+'/sitemap.xml\n',encoding='utf-8')
urls = [SITE_URL+('/' if f=='index.html' else '/'+f) for f in CONTENT['pages']]
(DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+escape(url)+'</loc></url>' for url in urls)+'</urlset>',encoding='utf-8')
page('404.html','Stranica nije pronađena','Vratite se na početnu stranicu METALON sajta.',heading('Stranica nije pronađena','Ovaj put ne vodi<br>do tražene stranice.','Vratite se na početnu stranicu ili nam pošaljite upit.')+'<section class="section light-section"><div class="container"><a class="button button-primary" href="index.html">Povratak na početnu</a></div></section>')
notfound = DIST/'404.html'
notfound.write_text(notfound.read_text().replace('name="robots" content="index, follow"','name="robots" content="noindex, follow"'),encoding='utf-8')
print('Built eight METALON pages, project and workshop galleries, and SEO metadata.')
