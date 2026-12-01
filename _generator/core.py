import json, html, os
from data import *
E=html.escape
PAGES=[('index.html','Home'),('ballroom.html','The Ballroom'),('weddings.html','Weddings'),('celebrations.html','Celebrations & Events'),
 ('party-resources.html','Party Resources'),('pricing.html','Rental & Pricing'),('gallery.html','Gallery'),('reviews.html','Reviews'),('faq.html','FAQ'),('contact.html','Contact')]
IC={ # simple line icons (stroke currentColor)
 'floor':'<path d="M3 17l4-3 4 3 4-3 4 3 2-1.5M3 12l4-3 4 3 4-3 4 3 2-1.5M3 7l4-3 4 3 4-3 4 3 2-1.5"/>',
 'tables':'<ellipse cx="12" cy="9" rx="8" ry="3"/><path d="M12 12v8M8 20h8"/>',
 'laser':'<path d="M12 3v3M4 21L11 7M20 21L13 7M12 21V8"/><circle cx="12" cy="6.5" r="1.6"/>',
 'bar':'<path d="M7 3h10l-5 7zM12 10v9M8 21h8"/>',
 'plan':'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
 'vendors':'<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>',
 'phone':'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
 'pin':'<path d="M12 21s-6-5.5-6-11a6 6 0 0 1 12 0c0 5.5-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'guests':'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6M15 14.5c3 0 6 2 6 5.5"/>',
 'star':'<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
 'note':'<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
 'camera':'<rect x="3" y="7" width="18" height="13" rx="2"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l2-3h4l2 3"/>',
 'fork':'<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v8M15 3c-1.7 1.5-2 4-2 7h2v11"/>',
 'drape':'<path d="M3 4h18M4 4c0 6 3 9 8 9s8-3 8-9M12 13v8"/>',
 'dance':'<circle cx="9" cy="4.5" r="1.8"/><circle cx="16" cy="5.5" r="1.6"/><path d="M9 7l-1 6 3 3 1 5M8 13l-3 7M16 8l1 5-3 2M17 13l2 7"/>',
 'fb':'<path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/>',
 'ext':'<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
}
def icon(k,cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'
def img(k,alt,cls='',eager=False,sizes='(max-width:800px) 100vw, 50vw',w=1800,h=1200):
    return (f'<img class="{cls}" src="img/{k}-s.webp" srcset="img/{k}-s.webp 820w, img/{k}.webp 1800w" sizes="{sizes}" alt="{E(alt)}" '
            f'{"fetchpriority=high" if eager else "loading=lazy"} decoding="async">')
def stars(r,cls='stars'):
    pct=r/5*100
    return f'<span class="{cls}" role="img" aria-label="{r} out of 5 stars"><span class="st-bg">★★★★★</span><span class="st-fg" style="width:{pct:.0f}%">★★★★★</span></span>'
def foot_svg(cls=''):  # a single dance-shoe footprint
    return f'<svg class="fp {cls}" viewBox="0 0 40 90" aria-hidden="true"><ellipse cx="20" cy="26" rx="14" ry="22"/><ellipse cx="20" cy="72" rx="10" ry="13"/></svg>'
def sec_h(kicker,title,lead='',cls=''):
    return f'<header class="sec-h {cls}" data-r><p class="kick">{kicker}</p><h2>{title}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</header>'
def jsonld(o): return f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False)}</script>'
def biz():
    return {"@context":"https://schema.org","@type":["EventVenue","LocalBusiness"],"@id":BASE+"#venue","name":NAME,
     "url":BASE,"telephone":TEL,"email":EMAIL,"image":BASE+"img/hero-floor.webp","logo":BASE+"brand/favicon-512.png",
     "description":"Ballroom event venue on Jacksonville's Southside with 2,500 sq ft of hardwood floors, nightclub laser lights and a mahogany bar, for weddings, birthdays, quinceañeras, showers, banquets and holiday parties of up to 150 guests.",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":MAPS,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"12:00","closes":"20:00"}],
     "maximumAttendeeCapacity":150,"paymentAccepted":"Credit card, Debit card",
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["2,500 sq ft hardwood dance floor","Nightclub laser lights","Mahogany bar","Kitchenette","On-site parking","Wheelchair accessible entrance","Wheelchair accessible restroom"]],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":5},
     "sameAs":[u for _,u in SOCIAL]}
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
from urllib.parse import quote
def mailto(subject,body=''):
    return f'mailto:{EMAIL}?subject={quote(subject)}&amp;body={quote(body)}'
