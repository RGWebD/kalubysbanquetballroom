from pages_inner import *
def pricing():
    steps=[('Tour','Call or email to set a tour appointment. We will show you the ballroom, talk through your event and give you an estimate.'),
           ('Reserve','A non-refundable deposit equal to six hours of rental, with a signed rental agreement, secures your date. We do not accept verbal commitments.'),
           ('Plan','Your complimentary one-hour planning meeting: timeline, floor plan, linens, décor and entertainment.'),
           ('Balance','Your final balance is due eight days before your event.')]
    box=''.join(f'<li class="bx bx{i+1}" data-step><span class="bx-ft">{foot_svg("l" if i%2==0 else "r")}</span><span class="bx-n">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(steps))
    inc=''.join(f'<li>{icon(k)}<span><b>{t}.</b> {d}</span></li>' for k,t,d in INCLUDED)
    est=f'''<form class="est" data-r onsubmit="return false" aria-describedby="est-note">
<div class="est-in"><label>Event date<input type="date" name="date"></label>
<label>Start of setup<select name="start">{"".join(f'<option value="{h}"{" selected" if h==14 else ""}>{(h-1)%12+1}:00 {"AM" if h<12 else "PM"}</option>' for h in range(8,21))}</select></label>
<label>Hours of rental <span class="est-hv"><output name="hv">7</output> hours</span><input type="range" name="hours" min="6" max="16" value="7"></label>
<label class="chk"><input type="checkbox" name="cater"> Add full-service catering (18% service fee on catering, quoted separately)</label></div>
<div class="est-out" aria-live="polite"><p class="kick">Your evening, counted out</p><ol class="est-lines"></ol><p class="est-total"><span>Estimated total</span><b>$0</b></p><p class="est-dep"></p><p class="est-warn" hidden></p>
<a class="btn gold" id="est-send" href="mailto:{EMAIL}">Email this to the coordinator</a></div></form>
<p class="small center" id="est-note">This estimate covers the room rental and standard fees. Your coordinator confirms the final quote for your date at your tour. Peak periods (wedding season, holidays) may carry minimums.</p>'''
    pf=[f for f in FAQ if f[2] in ('pricing','booking')]
    body=phero('05','Rental &amp; Pricing','Rental &amp; pricing','$199 an hour, <em>six-hour minimum</em>',
      "The ballroom is available seven days a week and booked first come, first served. Your time begins with setup (caterers, entertainment, decorations) and ends when breakdown is finished and your guests and vendors have gone.",
      'sweetheart','A sweetheart table with pink florals, a Bride sign and rose petals',
      f'<div class="rate"><span class="rate-v">${RATE}</span><span class="rate-u">per hour<br>6-hour minimum</span></div>')
    body+=f'''<section class="sec est-sec" id="estimate"><div class="wrap">{sec_h("Count it out","Estimate your rental","Choose when setup starts and how many hours you need. We add the standard fees and sales tax for you.")}{est}</div></section>
<section class="sec"><div class="wrap two"><div data-r><p class="kick">Included with every rental</p><h2>What your hourly rate covers</h2><ul class="inc">{inc}</ul></div>
<div class="fees" data-r><p class="kick">Fees &amp; policies</p><h2>The fine print, in plain words</h2><ul>
<li><b>Sales tax</b><span>7.5%</span></li><li><b>Cleaning fee</b><span>$200 per event</span></li><li><b>Attendant fee</b><span>$200 per event</span></li><li><b>Full-service catering</b><span>18% service fee</span></li>
<li><b>After midnight</b><span>$199 per hour, in addition to the hourly rental</span></li><li><b>Latest end time</b><span>2:00 AM</span></li><li><b>Deposit</b><span>6 hours of rental (${RATE*6:,}), non-refundable</span></li><li><b>Final balance</b><span>Due 8 days before your event</span></li></ul>
<p class="small">There are peak periods during the year, such as wedding season and the holidays, when minimums may apply.</p></div></div></section>
<section class="sec box-sec"><div class="wrap">{sec_h("The box step","How booking works","Four steps, in time. Then it is your turn on the floor.")}<ol class="box">{box}<li class="bx-and" aria-hidden="true"><span>&amp; dance!</span></li></ol></div></section>
<section class="sec"><div class="wrap narrow">{sec_h("Questions","Pricing &amp; booking FAQ")}{faq_list(pf)}</div></section>
{cta_band("Lock in your date","Dates are booked first come, first served. Book a tour and get an estimate for your event.","ceremony-white","Ceremony rows in white chair covers facing a draped backdrop")}'''
    ld=[crumbs([("Home",""),("Rental & Pricing","pricing.html")]),faq_ld(pf),
        {"@context":"https://schema.org","@type":"Offer","name":"Ballroom rental","itemOffered":{"@type":"Service","name":"Ballroom rental for up to 150 guests","provider":{"@id":BASE+"#venue"}},
         "priceSpecification":{"@type":"UnitPriceSpecification","price":RATE,"priceCurrency":"USD","unitCode":"HUR","referenceQuantity":{"@type":"QuantitativeValue","value":1,"unitCode":"HUR"},"eligibleQuantity":{"@type":"QuantitativeValue","minValue":6,"unitCode":"HUR"}},"url":BASE+"pricing.html"}]
    return page('pricing.html',"Rental Pricing | Kaluby's Banquet Ballroom, Jacksonville FL","Ballroom rental is $199/hour with a 6-hour minimum. See what is included, fees, deposit, late-night policy and estimate your event online.",body,ld)

GAL=[('hero-floor','The ballroom, open floor and draped ceiling','room'),('ballroom-teal','Teal accents and a long head table','room'),('ballroom-burgundy','Long banquet rows','room'),('ballroom-blue','Rounds in white with blue uplighting','room'),
 ('reception-teal','Teal draping and crystal columns','room'),('ceremony-white','Ceremony rows in white chair covers','wedding'),('ceremony-peach','Ceremony rows with peach sashes','wedding'),('aisle','The aisle and a white runner','wedding'),
 ('first-dance','A first dance beside the cake table','wedding'),('mr-mrs','Mr & Mrs sweetheart table with pink uplighting','wedding'),('head-table','A burgundy and white draped head table','wedding'),('sweetheart','Sweetheart table in pink florals','wedding'),
 ('cake-blue','A blue and white tiered cake','tables'),('cake-pink','A cake under pink uplighting','tables'),('place-setting','Cream roses and charger plates','tables'),('long-table','Damask runners and tall vases','tables'),('burgundy-setting','Burgundy napkins and white draping','tables'),('teal-table','Teal napkins on white linens','tables'),
 ('candy-buffet','A pink candy buffet with balloons','tables'),('dessert-buffet','A dessert buffet','tables'),('buffet-pastries','Pastries and platters on the buffet','food'),('catering-chef','At the catering buffet','food'),('catering-team','Our catering team','food'),
 ('dancers','On the floor at a masquerade party','dance'),('dance-floor','A full dance floor','dance'),('laser-floor','The dance floor under colored lights','dance')]
def gallery():
    cats=[('all','All'),('room','The room'),('wedding','Weddings'),('tables','Tables & décor'),('food','Catering'),('dance','On the floor')]
    chips=''.join(f'<button class="chip" aria-pressed="{"true" if c=="all" else "false"}" data-f="{c}">{n}</button>' for c,n in cats)
    items=''.join(f'<figure class="gi" data-c="{c}"><button class="gi-b" aria-label="Open photo: {E(a)}">{img(k,a,sizes="(max-width:600px) 50vw, 25vw")}</button><figcaption>{E(a)}</figcaption></figure>' for k,a,c in GAL if k!='mr-mrs')
    body=phero('06','Gallery','From the floor','Photos from <em>our ballroom</em>',"Weddings, birthdays, masquerades, showers and banquets. So many options and colors: see what we can do for your event.",'mr-mrs','A lit MR & MRS sign on the sweetheart table')
    body+=f'<section class="sec"><div class="wrap"><div class="chips" role="group" aria-label="Filter photos">{chips}</div><div class="gal" data-gal>{items}</div></div></section>'
    body+=cta_band("Picture your event here","Book a tour and see the room set in person.")
    return page('gallery.html',"Photo Gallery | Kaluby's Banquet Ballroom, Jacksonville FL","Photos of weddings, receptions, ceremonies, birthdays, masquerade parties, table settings and catering at Kaluby's Banquet Ballroom in Jacksonville.",body,[crumbs([("Home",""),("Gallery","gallery.html")])])
def reviews():
    bars=''.join(f'<li><span>{s}★</span><span class="bar"><span style="width:{n/COUNT*100:.1f}%"></span></span><span>{n}</span></li>' for s,n in DIST.items())
    notes=''.join(note_card(r,i) for i,r in enumerate(REVIEWS))
    body=phero('07','Reviews','Thank-you notes','We love a <em>thank-you note</em>',f"Our clients rate us {RATING} out of 5 across {COUNT} Google reviews. Here are some of the notes they left.",'first-dance','A couple sharing their first dance',
      f'<div class="judge"><p class="score-h">Judges\' card</p><p class="score-v"><b>{RATING}</b>{stars(RATING)}</p><ul class="dist">{bars}</ul><p class="score-c">{COUNT} Google reviews</p></div>')
    body+=f'<section class="sec ty-sec"><div class="wrap"><div class="notes all">{notes}</div><p class="center"><a class="btn ink" href="{SOCIAL[2][1]}" target="_blank" rel="noopener">See all reviews on Google</a></p></div></section>'
    body+=cta_band("Write the next note with us","Book a tour and start planning your celebration.","ballroom-teal","The ballroom set with teal accents")
    ld=[crumbs([("Home",""),("Reviews","reviews.html")]),{"@context":"https://schema.org","@type":"EventVenue","@id":BASE+"#venue","name":NAME,"aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":5},"review":review_ld(REVIEWS)}]
    return page('reviews.html',"Reviews | Kaluby's Banquet Ballroom, Jacksonville FL",f"Rated {RATING}/5 from {COUNT} Google reviews. Read what wedding couples and party hosts say about Kaluby's Banquet Ballroom.",body,ld)
def faq():
    groups=[('venue','The ballroom'),('pricing','Pricing & fees'),('booking','Booking & planning')]
    gh=''.join(f'<h2 class="faq-g" data-r>{n}</h2>'+faq_list([f for f in FAQ if f[2]==g]) for g,n in groups)
    body=phero('08','FAQ','Questions','Before you <em>take the floor</em>',"Capacity, pricing, catering, late nights and how booking works, all in one place.",'ceremony-peach','Ceremony rows with black chairs and peach sashes')
    body+=f'<section class="sec"><div class="wrap narrow">{gh}</div></section>'+cta_band("Still have a question?","Call us or send an email. Our event coordinator is happy to help.","ballroom-blue","Round tables with blue uplighting")
    return page('faq.html',"FAQ | Kaluby's Banquet Ballroom, Jacksonville FL","Answers about capacity, pricing, fees, catering, late-night events, deposits, tours, parking and accessibility at Kaluby's Banquet Ballroom.",body,[crumbs([("Home",""),("FAQ","faq.html")]),faq_ld(FAQ)])
def contact():
    soc=''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{icon("fb" if n=="Facebook" else ("star" if n=="Google" else "ext"))}{n}</a></li>' for n,u in SOCIAL)
    form=f'''<form class="inq" id="inq" data-r onsubmit="return false"><div class="row"><label>Your name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel"></label></div>
<div class="row"><label>Email<input name="email" type="email" autocomplete="email"></label><label>Event date<input name="date" type="date"></label></div>
<div class="row"><label>Event type<select name="type">{"".join(f"<option>{E(e[1])}</option>" for e in EVENTS)}<option>Something else</option></select></label><label>Guests<input name="guests" type="number" min="1" max="150" placeholder="up to 150"></label></div>
<label>Tell us about your event<textarea name="msg" rows="4" placeholder="Tour days that work for you, colors, catering plans..."></textarea></label>
<div class="ctas"><button class="btn gold" type="submit">Email my tour request</button><a class="btn ink" href="tel:{TEL}">Or call {PHONE}</a></div>
<p class="small">Pressing the button opens your email app with everything filled in. Nothing is sent until you press send.</p></form>'''
    body=phero('09','Contact','Contact &amp; tours','Come see the <em>floor</em>',"Call or email to schedule a tour, get our rental information and talk through your event with our event coordinator. Tours are by appointment.",'ballroom-burgundy','The ballroom set with long banquet rows')
    body+=f'''<section class="sec" id="tour"><div class="wrap two"><div data-r><p class="kick">Book a tour</p><h2>Send us your date</h2>{form}</div>
<div class="cinfo" data-r><ul class="clist"><li>{icon("phone")}<span><b>Call</b><a href="tel:{TEL}">{PHONE}</a></span></li><li>{icon("mail")}<span><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></span></li>
<li>{icon("pin")}<span><b>Visit</b>{STREET}<br>{CITY}, {REGION} {ZIP}<br><small>Deerwood Village · Publix / Rowe's plaza · inside the Kaluby's Dance Club building</small></span></li>
<li>{icon("clock")}<span><b>Hours</b>{HOURS}<br><small>Tours by appointment</small><span class="status" data-status><span class="dot"></span><span class="st-t"></span></span></span></li></ul>
<h3>Follow along</h3><ul class="csoc">{soc}</ul><div class="map">{'<iframe title="Map to Kaluby\'s Banquet Ballroom" src="https://maps.google.com/maps?q='+str(LAT)+','+str(LNG)+'&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'}</div><p><a class="btn gold" href="{DIR}" target="_blank" rel="noopener">{icon("pin")}Get directions</a></p></div></div></section>'''
    return page('contact.html',"Contact & Tours | Kaluby's Banquet Ballroom, Jacksonville FL",f"Schedule a tour of Kaluby's Banquet Ballroom at {ADDR}. Call {PHONE} or email {EMAIL}. Open daily 12–8 PM.",body,[biz(),crumbs([("Home",""),("Contact","contact.html")])])
def notfound():
    body=f'''<section class="nf"><canvas class="lasers" aria-hidden="true"></canvas><div class="wrap nf-in"><p class="kick">404 · missed a count</p><h1>You stepped off the floor.</h1><p class="lead">Even the best dancers miss a step. This page isn't on the program, so let's get you back to the music.</p><div class="nf-feet" aria-hidden="true">{foot_svg("l")}{foot_svg("r")}{foot_svg("l")}{foot_svg("r")}</div><div class="ctas"><a class="btn gold xl" href="index.html">Back to the floor</a><a class="btn ghost xl" href="contact.html">Book a tour</a></div></div></section>'''
    return page('404.html',"Page not found | Kaluby's Banquet Ballroom","This page could not be found.",body,(),'nfp')
