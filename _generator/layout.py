from core import *
FONTS='https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..800;1,6..96,400..700&family=Jost:wght@300..600&family=La+Belle+Aurore&family=Pinyon+Script&display=swap'
def head(fn,title,desc,ld=(),og='hero-floor'):
    url=BASE+('' if fn=='index.html' else fn)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/og.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}img/og.jpg">
<meta name="theme-color" content="#0E1330"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="brand/favicon-32.png"><link rel="apple-touch-icon" href="brand/favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="styles.css">{''.join(jsonld(o) for o in ld)}</head>'''
NAVP=[('ballroom.html','The Ballroom'),('EVENTS','Events'),('pricing.html','Pricing'),('gallery.html','Gallery'),('reviews.html','Reviews'),('contact.html','Contact')]
EVP=[('weddings.html','Weddings','Ceremonies, receptions & vow renewals'),('celebrations.html','Celebrations & Events','Birthdays, quinceañeras, showers, banquets'),('party-resources.html','Party Resources','Décor, catering, DJs, dance hosts'),('faq.html','FAQ','Policies, fees & planning')]
def nav(cur):
    items=''
    for u,n in NAVP:
        if u=='EVENTS':
            act=' aria-current="page"' if cur in [e[0] for e in EVP] else ''
            sub=''.join(f'<a href="{a}"{" aria-current=page" if a==cur else ""}><b>{b}</b><span>{c}</span></a>' for a,b,c in EVP)
            items+=f'<li class="dd"><button class="dd-btn" aria-expanded="false" aria-controls="dd-ev"{act}>Events <svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1l5 5 5-5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button><div class="dd-panel" id="dd-ev">{sub}</div></li>'
        else:
            items+=f'<li><a href="{u}"{" aria-current=page" if u==cur else ""}>{n}</a></li>'
    mob=''.join(f'<a href="{u}"{" aria-current=page" if u==cur else ""}>{n}</a>' for u,n in PAGES)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><div class="meter-fill"></div><span class="meter-feet">{foot_svg("l")}{foot_svg("r")}</span></div>
<header class="nav" id="top"><div class="nav-in"><a class="brand" href="index.html" aria-label="{E(NAME)} home"><img src="brand/logo-h-dark.svg" alt="{E(NAME)}" width="232" height="50"></a>
<nav aria-label="Main"><ul class="nav-links">{items}</ul></nav>
<div class="nav-cta"><a class="btn ghost sm" href="tel:{TEL}">{icon("phone")}<span>{PHONE}</span></a><a class="btn gold sm" href="contact.html#tour">Book a tour</a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div></div>
<div class="mnav" id="mnav" hidden><nav aria-label="Mobile">{mob}</nav><div class="mnav-cta"><a class="btn gold" href="contact.html#tour">Book a tour</a><a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a></div></div></header>'''
def footer():
    links=''.join(f'<li><a href="{u}">{n}</a></li>' for u,n in PAGES)
    soc=''.join(f'<li><a href="{u}" rel="noopener" target="_blank">{icon("fb" if n=="Facebook" else ("star" if n=="Google" else "ext"))}{n}</a></li>' for n,u in SOCIAL)
    return f'''<footer class="foot"><div class="foot-floor" aria-hidden="true"></div><div class="wrap foot-in">
<div class="fcol fbrand"><img src="brand/logo-stacked.svg" alt="{E(NAME)}" width="220" height="250" loading="lazy"><p class="fcount">Count us in: <span>5 · 6 · 7 · 8</span></p></div>
<div class="fcol"><h3>Visit</h3><p>{STREET}<br>{CITY}, {REGION} {ZIP}</p><p class="small">Deerwood Village · Publix / Rowe's plaza · inside the Kaluby's Dance Club building</p><p><a href="{DIR}" rel="noopener" target="_blank">Get directions</a></p></div>
<div class="fcol"><h3>Call or email</h3><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p><h3>Hours</h3><p>{HOURS}<br>Tours by appointment</p></div>
<div class="fcol"><h3>Pages</h3><ul class="flinks">{links}</ul></div>
<div class="fcol"><h3>Follow</h3><ul class="fsoc">{soc}</ul></div></div>
<div class="wrap fbase"><p>© <span data-year>2026</span> {E(NAME)} · Jacksonville, Florida</p><p>Design preview by <b>RGWebD</b></p></div></footer>
<div class="mbar"><a href="tel:{TEL}" class="mb-call">{icon("phone")}Call</a><a href="contact.html#tour" class="mb-tour">Book a tour</a></div>
<aside class="demo" aria-label="Design preview notice"><span>Design preview by <b>RGWebD</b></span><button aria-label="Dismiss preview notice">×</button></aside>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" hidden><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next photo">›</button></div>
<script src="script.js" defer></script></body></html>'''
def page(fn,title,desc,body,ld=(),cls=''):
    return head(fn,title,desc,ld)+f'<body class="{cls}">'+nav(fn)+f'<main id="main">{body}</main>'+footer()
def phero(no,label,kicker,title,lead,k,alt,extra=''):
    return f'''<section class="phero"><div class="phero-lasers"><canvas class="lasers" aria-hidden="true"></canvas></div><div class="wrap phero-in">
<div class="phero-tx" data-r><p class="kick">{kicker}</p><h1>{title}</h1><p class="lead">{lead}</p>{extra}</div>
<figure class="spot" data-r><div class="spot-frame">{img(k,alt,eager=True,sizes="(max-width:900px) 100vw, 55vw")}</div><figcaption class="tag"><span class="tag-no">No. {no}</span><span class="tag-l">{label}</span></figcaption></figure></div></section>'''
def cta_band(title,sub,k=None,alt=''):
    bg=f'<div class="cta-bg">{img(k,alt,sizes="100vw")}</div>' if k else '<div class="cta-bg cta-graphic"><span aria-hidden="true">Dance</span></div>'
    return f'''<section class="cta-band">{bg}<canvas class="lasers" aria-hidden="true"></canvas><div class="wrap cta-in" data-r>
<p class="count-in" aria-hidden="true"><span class="ci">5</span><span class="ci">6</span><span class="ci">7</span><span class="ci">8</span><span class="ci go">Dance!</span></p>
<h2>{title}</h2><p class="lead">{sub}</p><div class="ctas"><a class="btn gold xl" href="contact.html#tour">Book a tour</a><a class="btn ghost xl" href="tel:{TEL}">{icon("phone")}Call {PHONE}</a></div></div></section>'''
def note_card(r,i=0,short=False):
    n,s,age,t,tag=r
    body=E(t)
    if short and len(t)>260:
        cut=t[:260].rsplit(' ',1)[0]; body=E(cut)+'…'
    return f'''<figure class="note" style="--rot:{[-1.6,1.1,-.6,1.8,-1.2,.7][i%6]}deg"><span class="note-pin" aria-hidden="true"></span><div class="note-h">{stars(s)}<span class="note-g">Google review · {age}</span></div>
<blockquote class="rq"><p>{body}</p></blockquote><figcaption class="note-sig">{E(n)}</figcaption></figure>'''
