import os, re, shutil, sys
from PIL import Image
from pages_home import home
from pages_inner import ballroom, weddings, celebrations, resources
from pages_inner2 import pricing, gallery, reviews, faq, contact, notfound
from data import *
OUT='site'; REPO='/kalubysbanquetballroom/'
os.makedirs(OUT,exist_ok=True)
pages={'index.html':home(),'ballroom.html':ballroom(),'weddings.html':weddings(),'celebrations.html':celebrations(),'party-resources.html':resources(),
 'pricing.html':pricing(),'gallery.html':gallery(),'reviews.html':reviews(),'faq.html':faq(),'contact.html':contact()}
nf=notfound()
nf=re.sub(r'(href|src|srcset)="(?!https?:|mailto:|tel:|#|data:)([^"]+)"',lambda m:f'{m.group(1)}="{REPO}{m.group(2)}"',nf)
nf=nf.replace('<meta name="viewport"','<meta name="robots" content="noindex"><meta name="viewport"')
pages['404.html']=nf
for fn,h in pages.items(): open(f'{OUT}/{fn}','w').write(h)
shutil.copy('src/styles.css',f'{OUT}/styles.css'); shutil.copy('src/script.js',f'{OUT}/script.js')
open(f'{OUT}/.nojekyll','w').write('')
# OG image
if not os.path.exists(f'{OUT}/img/og.jpg'):
    im=Image.open('/workspace/lead10/gphotos/g39.jpg').convert('RGB'); W,H=im.size; im=im.resize((1200,int(H*1200/W))); im=im.crop((0,(im.height-630)//2,1200,(im.height-630)//2+630))
    import cairosvg, io
    lg=Image.open(io.BytesIO(cairosvg.svg2png(url='site/brand/logo-h-dark.svg',output_width=620))).convert('RGBA')
    ov=Image.new('RGBA',(1200,630),(14,19,48,0)); band=Image.new('RGBA',(1200,190),(14,19,48,215)); ov.paste(band,(0,440))
    im=Image.alpha_composite(im.convert('RGBA'),ov); im.paste(lg,(290,440+(190-lg.height)//2),lg); im.convert('RGB').save(f'{OUT}/img/og.jpg',quality=85)
urls=[k for k in pages if k!='404.html']
open(f'{OUT}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc></url>' for u in urls)+'</urlset>')
open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
inc='\n'.join(f'- {t}: {d}' for k,t,d in INCLUDED)
res='\n'.join(f'- {n}: {d}' for g,it in RESOURCES for n,d,k in it)
faqs='\n'.join(f'Q: {q}\nA: {a}' for q,a,_ in FAQ)
open(f'{OUT}/llms.txt','w').write(f"""# {NAME}

> Ballroom event venue in Jacksonville, Florida (Deerwood Village, Southside) for weddings, receptions, vow renewals, birthdays, sweet 16s, quinceañeras, showers, christenings, anniversaries, reunions, banquets, luncheons, fund raisers and holiday parties. Up to 150 guests.

- Address: {ADDR} (Publix / Rowe's plaza, inside the Kaluby's Dance Club building)
- Phone: {PHONE}
- Email: {EMAIL}
- Hours: {HOURS}; tours by appointment
- Google rating: {RATING}/5 from {COUNT} reviews
- Rental: ${RATE} per hour, 6-hour minimum (time includes setup and breakdown); 7.5% sales tax, $200 cleaning fee and $200 attendant fee per event; 18% service fee on full-service catering; $199/hour late-night fee after midnight in addition to the hourly rate; latest end time 2:00 AM; deposit of 6 hours rental (non-refundable) with signed agreement; final balance due 8 days before the event; peak-period minimums may apply.
- Payments: credit and debit cards. Wheelchair accessible entrance, parking lot and restroom. On-site parking.
- Facebook: {SOCIAL[0][1]}

## Included with every rental
{inc}

## Party resources (arranged on request, not included in the rental fee)
{res}

## Pages
""" + '\n'.join(f'- [{n}]({BASE}{"" if u=="index.html" else u})' for u,n in __import__('layout').PAGES) + f"""

## FAQ
{faqs}
""")
# ---- checks: hedges, old domain, placeholders, service coverage
bad=re.compile(r"per their|from their site|their website|according to|please confirm|as listed|as published|call to confirm|unconfirmed|kalubysbanquetballroom\.com(?!@)|kalubys\.com|\{[A-Z_]+\}|508-3045|8221 Southside|Hyskell|Atlantic Ballroom",re.I)
fails=[]
for fn in list(pages)+['llms.txt']:
    t=open(f'{OUT}/{fn}').read().replace('kalubysbanquetballroom@gmail.com','')
    for m in bad.finditer(t): fails.append((fn,m.group(0)))
alltext=' '.join(open(f'{OUT}/{f}').read() for f in pages)
for g,it in RESOURCES:
    for n,d,k in it:
        if E_(n) not in alltext if (E_:=__import__('html').escape) else 0: fails.append(('service-missing',n))
for e in EVENTS:
    if __import__('html').escape(e[1]) not in alltext: fails.append(('event-missing',e[1]))
if fails:
    print('BUILD FAIL',fails[:20]); sys.exit(1)
print('built',len(pages),'pages')
