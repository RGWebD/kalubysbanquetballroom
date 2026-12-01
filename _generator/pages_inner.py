from layout import *
def faq_list(items):
    return '<div class="faqs">'+''.join(f'<details class="faq" data-r><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a,_ in items)+'</div>'
def faq_ld(items): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a,_ in items]}
def review_ld(rs): return [{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":s,"bestRating":5},"reviewBody":t,"itemReviewed":{"@id":BASE+"#venue"}} for n,s,a,t,_ in rs]
def svc_ld(name,desc,url):
    return {"@context":"https://schema.org","@type":"Service","name":name,"description":desc,"provider":{"@id":BASE+"#venue"},"areaServed":{"@type":"City","name":"Jacksonville, FL"},"url":BASE+url}
def gal_strip(items):
    return '<div class="strip">'+''.join(f'<figure class="sf" data-r>{img(k,a,sizes="(max-width:800px) 80vw, 33vw")}<figcaption>{E(a)}</figcaption></figure>' for k,a in items)+'</div>'

def ballroom():
    inc=''.join(f'<li class="tile" data-r>{icon(k,"ic big")}<h3>{t}</h3><p>{d}</p></li>' for k,t,d in INCLUDED)
    body=phero('01','The Ballroom','The room','Chandeliers, drapes and a <em>real</em> dance floor',
      "Kaluby's Banquet Ballroom gives you the perfect atmosphere for any event: sparkling chandeliers, draped ceilings and beautiful hardwood floors for dining and dancing. We are centrally located on the Southside of Jacksonville, with easy access and ample parking for your guests.",
      'ballroom-teal','The ballroom set with teal accents, black chairs and a long head table',
      f'<ul class="facts"><li>{icon("guests")}Up to 150 guests</li><li>{icon("floor")}2,500 sq ft hardwood</li><li>{icon("clock")}Rent any day of the week</li></ul>')
    body+=f'''<section class="sec"><div class="wrap two">{sec_h("Set it your way","One room, dressed a hundred ways","At Kaluby's you get the greatest flexibility in planning your event. Bring your own DJ, bar, catering and décor, or we can provide everything for you. Our traditional setup uses rectangular or round guest tables, arranged on a floor plan we draw up with you.")}
<div class="duo"><figure class="arch" data-r>{img("ballroom-burgundy","Rows of banquet tables under the draped ceiling",sizes="(max-width:800px) 100vw, 30vw")}</figure><figure class="arch b" data-r>{img("ballroom-blue","Round tables in white with blue uplighting along the walls",sizes="(max-width:800px) 100vw, 30vw")}</figure></div></div></section>
<section class="sec parquet-sec"><div class="wrap">{sec_h("Included with every rental","Already on the floor when you arrive")}<ul class="tiles">{inc}</ul></div></section>
<section class="sec laser-sec"><div class="wrap two rev"><figure class="spot sm" data-r><div class="spot-frame">{img("laser-floor","The dance floor lit with colored lights under the chandeliers",sizes="(max-width:800px) 100vw, 40vw")}</div><figcaption class="tag"><span class="tag-no">Lights</span><span class="tag-l">Free with every rental</span></figcaption></figure>
<div data-r><p class="kick">After dinner</p><h2>Nightclub laser lights, on the house</h2><p class="lead">When the plates are cleared, turn the ballroom into a nightclub. Our laser lights are free with every rental, and our draping and uplighting can carry your colors from the head table to the dance floor.</p><a class="btn gold" href="party-resources.html">See draping &amp; uplighting</a></div></div></section>
<section class="sec"><div class="wrap">{sec_h("From the floor","A few rooms we have set")}{gal_strip([("dancers","Guests dancing at a masquerade party"),("reception-teal","Teal draping and crystal columns at a reception"),("ceremony-white","Ceremony rows in white chair covers")])}</div></section>
<section class="sec find-sec" id="find"><div class="wrap two"><div data-r><p class="kick">Find the floor</p><h2>Deerwood Village, on Old Baymeadows Road</h2><p class="lead">You will find us at {STREET} in the Publix / Rowe's plaza, inside the Kaluby's Dance Club building. Parking is on site, and the entrance, parking lot and restroom are wheelchair accessible.</p>
<p><a class="btn gold" href="{DIR}" target="_blank" rel="noopener">{icon("pin")}Get directions</a> <a class="btn ink" href="contact.html">Contact &amp; hours</a></p></div>
<div class="map" data-r><iframe title="Map to Kaluby's Banquet Ballroom" src="https://maps.google.com/maps?q={LAT},{LNG}&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
{cta_band("Come walk the floor","See the room in person, bring your guest count and we will sketch out your evening.","dance-floor","Guests on the dance floor")}'''
    ld=[biz(),crumbs([("Home",""),("The Ballroom","ballroom.html")])]
    return page('ballroom.html',"The Ballroom | Kaluby's Banquet Ballroom, Jacksonville FL","Inside Kaluby's: chandeliers, draped ceilings, 2,500 sq ft of hardwood, laser lights, mahogany bar and kitchenette. Up to 150 guests in Jacksonville's Deerwood Village.",body,ld)

def weddings():
    wrev=[r for r in REVIEWS if r[4]=='wedding']
    det=[('drape','Ceremony & aisle','Traditional ceremony seating, a white aisle runner and beautiful draping set the tone, right in the ballroom.','ceremony-peach'),
         ('tables','Sweetheart table','Specialty tables fully decorated for the bride and groom, or for your VIP guests of honor.','mr-mrs'),
         ('dance','Your first dance','Surprise your guests with a choreographed dance to the music of your choice, on 2,500 sq ft of hardwood.','first-dance'),
         ('note','DJ, MC & dance hosts','Access to our list of DJs and MCs, plus dance hosts who make sure every guest gets out on the floor.','head-table'),
         ('fork','Our catering or yours','Bring your own caterer, or let us handle everything from place settings to bartending.','cake-blue'),
         ('plan','Planning meeting','A complimentary one-hour meeting to build your timeline and floor plan and review linens, décor and entertainment.','place-setting')]
    deth=''.join(f'<article class="wd" data-r><figure>{img(k,t,sizes="(max-width:800px) 100vw, 33vw")}</figure><div class="wd-tx">{icon(i,"ic")}<h3>{t}</h3><p>{d}</p></div></article>' for i,t,d,k in det)
    night=[('Arrival & setup','Your rental time starts when setup begins, so your decorator, caterer and DJ have the room first.'),('Ceremony','Seats in rows, a white aisle runner and draping at the front of the room.'),
           ('Dinner','Guests move to rounds or long tables while the head table and sweetheart table take center stage.'),('First dance','The hardwood is already there. Lights down, all eyes on the two of you.'),
           ('Party','Laser lights on, the DJ takes over and the dance hosts pull everyone onto the floor.'),('Last dance','Celebrate as late as 2:00 AM, then breakdown closes out your rental time.')]
    nh=''.join(f'<li class="tl" data-r><span class="tl-n">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(night))
    wf=[f for f in FAQ if f[2] in ('booking','pricing')][:5]
    body=phero('02','Weddings','Weddings &amp; vow renewals','Say “I do,” then <em>take the floor</em>',
      "Hold your ceremony and reception in one ballroom: rows of dressed chairs and an aisle runner for the vows, then chandeliers, a sweetheart table and a hardwood floor made for your first dance.",
      'aisle','A ceremony aisle with a white runner between rows of black chairs with peach sashes')
    body+=f'''<section class="sec"><div class="wrap">{sec_h("The wedding details","Everything for the big day, coordinated in one place","Our event coordinator will help you find the best solutions for your day. Here is what we can set up for you.")}<div class="wds">{deth}</div></div></section>
<section class="sec night-sec"><div class="wrap">{sec_h("Your night, count by count","How a wedding at Kaluby's flows","A sample flow for the evening. Your coordinator builds your real timeline with you at the planning meeting.")}<ol class="tline"><span class="tl-rail" aria-hidden="true"><span class="tl-fill"></span></span>{nh}</ol></div></section>
<section class="sec ty-sec"><div class="wrap">{sec_h("Thank-you notes","From our wedding couples")}<div class="notes">{"".join(note_card(r,i) for i,r in enumerate(wrev[:6]))}</div></div></section>
<section class="sec"><div class="wrap narrow">{sec_h("Good to know","Wedding questions")}{faq_list(wf)}<p class="center"><a class="btn ink" href="pricing.html">See rental pricing</a></p></div></section>
{cta_band("Save the first dance for us","Book a tour to see the ballroom and talk through your wedding date.","sweetheart","A sweetheart table with pink florals and a Bride sign")}'''
    ld=[svc_ld("Wedding ceremonies & receptions","Wedding ceremony and reception venue in Jacksonville with ceremony seating, aisle runner, draping, sweetheart table, DJ and dance choreography, for up to 150 guests.","weddings.html"),
        crumbs([("Home",""),("Weddings","weddings.html")]),faq_ld(wf),{"@context":"https://schema.org","@type":"EventVenue","@id":BASE+"#venue","name":NAME,"review":review_ld(wrev)}]
    return page('weddings.html',"Weddings | Kaluby's Banquet Ballroom, Jacksonville FL","Wedding ceremonies, receptions and vow renewals in a Jacksonville ballroom: aisle runner, draping, sweetheart table, first-dance choreography, DJ and up to 150 guests.",body,ld)

def celebrations():
    groups=[('birthdays','Birthdays & milestone birthdays','candy-buffet',"From a 50th to a 75th, celebrate with class and style. Dinner, a dessert or candy table, and a hardwood dance floor for the whole family.",[1,9]),
     ('milestones','Sweet 16s, quinceañeras & graduations','dancers',"Choreographed dances, a DJ and nightclub laser lights that come free with every rental. Masquerade themes welcome.",[3]),
     ('showers','Bridal & baby showers, christenings, communions & bar mitzvahs','cake-pink',"Daytime gatherings dressed in your colors, with linens, centerpieces and a dessert table set just the way you picture it.",[]),
     ('anniversaries','Anniversaries, engagements, reunions & banquets','long-table',"Long banquet tables or rounds for up to 150 guests, with a mahogany bar for your bartender and a kitchenette for your caterer.",[]),
     ('business','Club luncheons, tea socials, business seminars, fund raisers & holiday parties','ballroom-blue',"Rent the ballroom any day of the week. Bring your own caterer and vendors, or let us set up the whole room for you.",[11])]
    gh=''
    for i,(slug,t,k,d,revs) in enumerate(groups):
        rv=''.join(f'<blockquote class="mini rq"><p>“{E(REVIEWS[j][3] if len(REVIEWS[j][3])<240 else REVIEWS[j][3][:230].rsplit(" ",1)[0]+"…")}”</p><cite>{E(REVIEWS[j][0])} · Google review</cite></blockquote>' for j in revs)
        gh+=f'<article class="cel {"rev" if i%2 else ""}" id="{slug}" data-r><figure class="spot sm"><div class="spot-frame">{img(k,t,sizes="(max-width:800px) 100vw, 45vw")}</div><figcaption class="tag"><span class="tag-no">No. {i+1}</span><span class="tag-l">{E(t.split(",")[0].split(" &")[0])}</span></figcaption></figure><div class="cel-tx"><h2>{E(t)}</h2><p>{E(d)}</p>{rv}<p><a class="btn gold sm" href="{mailto(t.split(",")[0]+" at Kaluby\'s","Hi! We are planning an event and would like to schedule a tour.\nEvent type: "+t+"\nEvent date: \nGuest count: ")}">Ask about your date</a></p></div></article>'
    body=phero('03','Celebrations','Celebrations &amp; events','A beautiful setting for <em>any occasion</em>',
      "Birthdays, quinceañeras, showers, christenings, reunions, banquets, fund raisers and holiday parties. Whatever you are celebrating, the floor, the lights and the coordinator come with it.",
      'dance-floor','Guests filling the dance floor at an evening party')
    body+=f'<section class="sec"><div class="wrap cels">{gh}</div></section>'
    body+=f'<section class="sec"><div class="wrap">{sec_h("Make it yours","Dress the room for your party","Linens in your colors, centerpieces, a DJ, dance hosts and full-service catering are all available.")}{gal_strip([("dessert-buffet","A dessert and candy buffet with a Just Married sign"),("teal-table","A round table set with teal napkins and white linens"),("catering-team","Our catering team at the serving station")])}<p class="center"><a class="btn ink" href="party-resources.html">See party resources</a></p></div></section>'
    body+=cta_band("Ready to celebrate?","Tell us the occasion, the date and your guest count, and we will set up a tour.","ballroom-burgundy","The ballroom set with long banquet rows")
    ld=[svc_ld("Private parties & events","Birthday, quinceañera, sweet 16, shower, christening, anniversary, reunion, banquet, luncheon, fund raiser and holiday party venue in Jacksonville for up to 150 guests.","celebrations.html"),crumbs([("Home",""),("Celebrations & Events","celebrations.html")])]
    return page('celebrations.html',"Birthday, Quinceañera & Party Venue | Kaluby's Banquet Ballroom","Host birthdays, sweet 16s, quinceañeras, showers, christenings, reunions, banquets and holiday parties in a Jacksonville ballroom for up to 150 guests.",body,ld)

def resources():
    gh=''
    for g,items in RESOURCES:
        cards=''
        for n,d,k in items:
            fig=f'<figure>{img(k,n,sizes="(max-width:800px) 100vw, 30vw")}</figure>' if k else f'<div class="rs-art" aria-hidden="true">{icon({"DJ & MC":"note","Dance hosts":"dance","Dance choreography":"dance","Photography":"camera"}.get(n,"star"),"ic huge")}</div>'
            cards+=f'<article class="rs" data-r>{fig}<h3>{E(n)}</h3><p>{E(d)}</p></article>'
        gh+=f'<section class="rs-group"><h2 class="rs-h" data-r><span>{E(g)}</span></h2><div class="rss">{cards}</div></section>'
    look=f'''<section class="sec look-sec" id="look"><div class="wrap">{sec_h("Build your look","Put together a wish list for your coordinator","Pick the pieces you like. We will email the list to our coordinator from your own mail app, so nothing is sent until you press send.")}
<form class="look" data-r onsubmit="return false"><fieldset><legend>Chair & table linens</legend><label><input type="radio" name="linen" value="Contemporary linens (fitted spandex chair covers)" checked> Contemporary · fitted spandex</label><label><input type="radio" name="linen" value="Traditional linens (fabric chair covers & sashes)"> Traditional · fabric &amp; sashes</label></fieldset>
<fieldset><legend>Centerpieces</legend><label><input type="radio" name="center" value="Candle arrangement" checked> Candle arrangement</label><label><input type="radio" name="center" value="Tall flower vase"> Tall flower vase</label><label><input type="radio" name="center" value="Ostrich feathers with uplighting"> Ostrich feathers with uplighting</label><label class="inline"><input type="checkbox" name="height" value="high"> Make them high centerpieces</label></fieldset>
<fieldset><legend>Extras</legend>{"".join(f'<label><input type="checkbox" name="extra" value="{v}"> {v}</label>' for v in ["Draping & uplighting","Sweetheart or VIP table","White aisle runner & ceremony seating","Full-service catering","DJ & MC","Dance hosts","Dance choreography","Photographer recommendations"])}</fieldset>
<fieldset class="wide"><legend>Your colors &amp; date</legend><label class="txt">Colors <input type="text" name="colors" placeholder="e.g. teal and white"></label><label class="txt">Event date <input type="date" name="date"></label><label class="txt">Guests <input type="number" name="guests" min="1" max="150" placeholder="up to 150"></label></fieldset>
<div class="look-sum"><p class="kick">Your look</p><p class="look-out" aria-live="polite"></p><a class="btn gold" id="look-send" href="mailto:{EMAIL}">Email my wish list</a></div></form></div></section>'''
    body=phero('04','Party Resources','Party resources','Décor, dining &amp; <em>dancing</em>',
      "These party enhancements are not included in the rental fee, but our event coordinator can arrange any of them for your event. Questions or special requests? Just ask.",
      'teal-table','A round table set with teal napkins, white linens and teal chair sashes')
    body+=f'<section class="sec"><div class="wrap">{gh}</div></section>'+look
    body+=cta_band("Questions? Special requests?","Our event coordinator will help you find the best solutions for your event.","long-table","A long banquet table with damask runners and tall vases")
    ld=[svc_ld("Event décor, catering & entertainment","Draping and uplighting, centerpieces, contemporary and traditional linens, wedding décor, sweetheart tables, full-service catering, DJ and MC, dance hosts, dance choreography and photographer referrals.","party-resources.html"),crumbs([("Home",""),("Party Resources","party-resources.html")])]
    return page('party-resources.html',"Party Resources: Décor, Catering & DJs | Kaluby's Banquet Ballroom","Draping, uplighting, centerpieces, linens, sweetheart tables, full-service catering, DJ & MC, dance hosts and choreography for your Jacksonville event.",body,ld)
