from layout import *
def home():
    lines=''
    panels=''
    for i,(slug,name,short,k,copy,href) in enumerate(EVENTS):
        sel='true' if i==0 else 'false'
        lines+=f'''<button class="dc-line" role="tab" id="dct-{slug}" aria-selected="{sel}" aria-controls="dcp-{slug}" tabindex="{0 if i==0 else -1}"><span class="dc-no">{i+1}.</span><span class="dc-ev">{E(name)}</span><span class="dc-sig" aria-hidden="true"><span class="dc-ink">{E(short)}</span></span></button>'''
        panels+=f'''<div class="dc-panel" role="tabpanel" id="dcp-{slug}" aria-labelledby="dct-{slug}" {"" if i==0 else "hidden"}><figure class="dc-photo">{img(k,name+" at Kaluby's Banquet Ballroom",sizes="(max-width:900px) 100vw, 40vw")}</figure>
<div class="dc-copy"><h3>{E(name)}</h3><p>{E(copy)}</p><div class="dc-act"><a class="btn gold sm" href="{href}">See how it works</a><a class="btn ink sm" href="{mailto(short.replace(' · ',' / ')+" at Kaluby's","Hi! We're planning: "+name+". We'd like to schedule a tour.\nEvent date: \nGuest count: ")}">Ask about your date</a></div></div></div>'''
    marquee=' ✦ '.join(['Weddings','Vow renewals','Quinceañeras','Sweet 16s','Milestone birthdays','Baby showers','Bridal showers','Christenings','Bar mitzvahs','Graduations','Anniversaries','Reunions','Banquets','Club luncheons','Fund raisers','Holiday parties'])
    why=''.join(f'<li class="fn" data-r>{icon(k,"ic big")}<h3>{t}</h3><p>{d}</p></li>' for k,t,d in INCLUDED)
    bibs=[('150','150','guests','Up to 150 for seated dining, dancing and mingling'),('2500','2,500','sq ft','Of hardwood floor, so there is no dance floor to rent'),('46','4.6','rating','From 37 Google reviews'),('2','2','AM','The last dance can run until 2:00 AM')]
    bibh=''.join(f'''<li class="bib" data-r><span class="pin a" aria-hidden="true"></span><span class="pin b" aria-hidden="true"></span><span class="bib-top">Kaluby's</span><span class="odo" data-v="{d}" aria-hidden="true">{"".join(f'<span class="od"><span class="od-col" data-d="{c}">0123456789</span></span>' if c.isdigit() else f'<span class="od-fix">{c}</span>' for c in d)}</span><span class="sr">{d} {u}</span><span class="bib-u">{u}</span><span class="bib-d">{t}</span></li>''' for v,d,u,t in bibs)
    notes=''.join(note_card(REVIEWS[i],j,short=True) for j,i in enumerate([2,1,6]))
    teas=[('ballroom.html','ballroom-teal','The Ballroom','Chandeliers, draped ceilings and 2,500 sq ft of hardwood'),('weddings.html','aisle','Weddings','Ceremony seating, sweetheart tables, your first dance'),
          ('celebrations.html','dance-floor','Celebrations','Birthdays, quinceañeras, showers, banquets'),('pricing.html','sweetheart','Rental & Pricing','$199 an hour, and what every rental includes')]
    tease=''.join(f'<a class="prog" href="{u}" data-r><span class="prog-no">Dance {i+1}</span><figure>{img(k,t,sizes="(max-width:800px) 100vw, 25vw")}</figure><h3>{t}</h3><p>{d}</p><span class="prog-go">Take this dance →</span></a>' for i,(u,k,t,d) in enumerate(teas))
    body=f'''<div class="intro" hidden aria-hidden="true"><div class="intro-spot"></div><div class="intro-in"><img src="brand/emblem.svg" alt="" width="120" height="120"><p>May I have this dance?</p></div></div>
<section class="hero"><div class="hero-bg">{img("hero-floor","The Kaluby's ballroom with draped ceilings, chandeliers and an open hardwood dance floor",eager=True,sizes="100vw")}</div><canvas class="lasers" aria-hidden="true"></canvas>
<div class="wrap hero-in"><div class="hero-tx"><p class="kick" data-h>Jacksonville's party &amp; event ballroom</p>
<h1><span class="sr">Kaluby's Banquet Ballroom, a wedding and event venue with a 2,500 sq ft hardwood dance floor in Jacksonville, FL</span><span aria-hidden="true" class="h1-a" data-h>The floor</span><span aria-hidden="true" class="h1-b" data-h>is <em>yours.</em></span></h1>
<p class="lead" data-h>Sparkling chandeliers, 2,500 square feet of hardwood and nightclub laser lights for weddings, birthdays, quinceañeras and every celebration in between. Up to 150 guests, on Old Baymeadows Road.</p>
<div class="ctas" data-h><a class="btn gold xl" href="contact.html#tour">Book a tour</a><a class="btn ghost xl" href="tel:{TEL}">{icon("phone")}Call {PHONE}</a></div></div>
<aside class="score" data-h aria-label="Rating and hours"><p class="score-h">Judges' card</p><p class="score-v"><b>{RATING}</b>{stars(RATING)}</p><p class="score-c">{COUNT} Google reviews</p><p class="status" data-status><span class="dot"></span><span class="st-t">{HOURS}</span></p></aside></div>
<a class="hero-down" href="#card" aria-label="Scroll to the dance card"><span></span></a></section>
<div class="marq" aria-label="Events we host"><div class="marq-t"><span>{marquee} ✦ </span><span aria-hidden="true">{marquee} ✦ </span></div></div>
<section class="sec card-sec" id="card"><div class="wrap">{sec_h("Your dance card","What are you celebrating?","Pick a line on the card. Every kind of event gets the same floor, the same lights and the same attention to detail.")}
<div class="dcard" data-r><div class="dc-left"><div class="dc-cover"><span class="dc-tassel" aria-hidden="true"></span><p class="dc-t">Dance card</p><p class="dc-n">Kaluby's Banquet Ballroom</p></div>
<div class="dc-lines" role="tablist" aria-label="Event types" aria-orientation="vertical">{lines}</div><span class="dc-pencil" aria-hidden="true"></span></div><div class="dc-right">{panels}</div></div></div></section>
<section class="sec notes-sec"><div class="wrap">{sec_h("Floor notes","Everything you need is already in the room","No dance floor to rent, no lights to haul in. Every rental includes:")}<ul class="fnotes">{why}</ul></div></section>
<section class="sec bibs-sec"><div class="wrap">{sec_h("By the numbers","The ballroom at a glance")}<ul class="bibs">{bibh}</ul></div></section>
<section class="sec ty-sec"><div class="wrap">{sec_h("Thank-you notes","What our couples and hosts say",'')}<div class="notes">{notes}</div><p class="center"><a class="btn ink" href="reviews.html">Read all the notes</a></p></div></section>
<section class="sec prog-sec"><div class="wrap">{sec_h("Tonight's program","Plan your evening")}<div class="progs">{tease}</div></div></section>
{cta_band("May I have this dance?","Tours are by appointment. Call, email or send us your date and we will set a time to walk the floor with you.","reception-teal","A reception set in teal and white under the draped ceiling")}'''
    ld=[biz(),{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":BASE}]
    return page('index.html',"Kaluby's Banquet Ballroom | Wedding & Event Venue in Jacksonville, FL","Jacksonville ballroom for weddings, birthdays, quinceañeras, showers and banquets. Up to 150 guests, 2,500 sq ft hardwood floor, laser lights, $199/hour. Book a tour.",body,ld,'home')
