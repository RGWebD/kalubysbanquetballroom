(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const EMAIL='kalubysbanquetballroom@gmail.com';
document.documentElement.classList.add('js');
$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
/* intro: once per session */
const intro=$('.intro');
function go(){document.body.classList.add('go')}
if(intro){
  if(!RM&&!sessionStorage.getItem('kbIntro')){
    sessionStorage.setItem('kbIntro','1');intro.hidden=false;
    let done=false;const end=()=>{if(done)return;done=true;intro.classList.add('out');go();setTimeout(()=>intro.remove(),650)};
    addEventListener('keydown',end,{once:true});intro.addEventListener('click',end);setTimeout(end,2200);
  }else{intro.remove();go()}
}else go();
/* nav */
const nav=$('.nav');const onS=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
  nav&&nav.classList.toggle('solid',y>30);document.documentElement.style.setProperty('--sp',h>0?Math.min(1,y/h).toFixed(4):0);
  const mb=$('.mbar');mb&&mb.classList.toggle('show',y>innerHeight*.6)};
addEventListener('scroll',onS,{passive:true});onS();
const bur=$('.burger'),mn=$('#mnav');
bur&&bur.addEventListener('click',()=>{const o=bur.getAttribute('aria-expanded')==='true';bur.setAttribute('aria-expanded',!o);mn.hidden=o;nav.classList.add('solid');bur.setAttribute('aria-label',o?'Open menu':'Close menu')});
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd);b.addEventListener('click',e=>{e.stopPropagation();const o=dd.classList.toggle('open');b.setAttribute('aria-expanded',o)});
  document.addEventListener('click',e=>{if(!dd.contains(e.target)){dd.classList.remove('open');b.setAttribute('aria-expanded','false')}});
  dd.addEventListener('keydown',e=>{if(e.key==='Escape'){dd.classList.remove('open');b.setAttribute('aria-expanded','false');b.focus()}})});
/* demo pill */
const dm=$('.demo');dm&&$('button',dm).addEventListener('click',()=>dm.remove());
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(e=>RM?e.classList.add('in'):io.observe(e));
/* status: open daily 12-8 PM America/New_York */
function status(){const p=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());
  const h=+p.find(x=>x.type==='hour').value%24,m=+p.find(x=>x.type==='minute').value,t=h*60+m,open=t>=720&&t<1200;
  const txt=open?'Open now · until 8 PM':(t<720?'Closed · opens today at 12 PM':'Closed · opens tomorrow at 12 PM');
  $$('[data-status]').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);$('.st-t',s).textContent=txt})}
status();setInterval(status,60000);
/* odometer bibs */
function odo(el){$$('.od-col',el).forEach((c,i)=>{const d=+c.dataset.d;c.style.transitionDelay=(i*120)+'ms';c.style.transform=`translateY(-${d}em)`})}
const oio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){odo(e.target);oio.unobserve(e.target)}}),{threshold:.4});
$$('.odo').forEach(o=>RM?($$('.od-col',o).forEach(c=>{c.style.transform=`translateY(-${c.dataset.d}em)`})):oio.observe(o));
/* dance card tabs */
const tl=$('.dc-lines');
if(tl){const tabs=$$('[role=tab]',tl);let auto=!RM,timer;
  const sel=(t,focus)=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));p.hidden=!on;if(on)$$('img',p).forEach(i=>i.loading='eager')});if(focus)t.focus()};
  const stop=()=>{auto=false;clearInterval(timer)};
  tabs.forEach((t,i)=>{t.addEventListener('click',()=>{stop();sel(t);if(innerWidth<=900){const p=document.getElementById(t.getAttribute('aria-controls'));const r=p.getBoundingClientRect();if(r.top>innerHeight*.6||r.bottom<0)p.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'})}});t.addEventListener('keydown',e=>{let j=null;
    if(e.key==='ArrowDown'||e.key==='ArrowRight')j=(i+1)%tabs.length;else if(e.key==='ArrowUp'||e.key==='ArrowLeft')j=(i-1+tabs.length)%tabs.length;else if(e.key==='Home')j=0;else if(e.key==='End')j=tabs.length-1;
    if(j!==null){e.preventDefault();stop();sel(tabs[j],true)}})});
  setTimeout(()=>$$('.dc-panel img').forEach(i=>i.loading='eager'),1500);
  const card=$('.dcard');let vis=false;new IntersectionObserver(es=>{vis=es[0].isIntersecting}).observe(card);
  card.addEventListener('pointerenter',stop,{once:true});
  if(auto)timer=setInterval(()=>{if(!auto||!vis||document.hidden)return;const i=tabs.findIndex(t=>t.getAttribute('aria-selected')==='true');sel(tabs[(i+1)%tabs.length])},5200);
}
/* lasers */
function lasers(cv){const ctx=cv.getContext('2d');let W,H,dpr=Math.min(2,devicePixelRatio||1),run=false,t0=performance.now();
  const beams=[...Array(7)].map((_,i)=>({o:i%2?1:0,c:i%3===0?'47,230,210':(i%3===1?'255,79,168':'226,195,139'),s:.25+Math.random()*.35,ph:Math.random()*6.28,w:1+Math.random()*1.6}));
  const size=()=>{const r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*dpr;cv.height=H*dpr;ctx.setTransform(dpr,0,0,dpr,0,0)};
  const draw=(t)=>{ctx.clearRect(0,0,W,H);ctx.globalCompositeOperation='lighter';
    beams.forEach(b=>{const x0=b.o?W*.92:W*.08,y0=-10,a=Math.PI/2+Math.sin(t/1000*b.s+b.ph)*0.75*(b.o?1:-1)*-1,L=Math.hypot(W,H);
      const x1=x0+Math.cos(a)*L,y1=y0+Math.sin(a)*L;const g=ctx.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,`rgba(${b.c},.55)`);g.addColorStop(.6,`rgba(${b.c},.12)`);g.addColorStop(1,`rgba(${b.c},0)`);
      ctx.strokeStyle=g;ctx.lineWidth=b.w;ctx.beginPath();ctx.moveTo(x0,y0);ctx.lineTo(x1,y1);ctx.stroke();ctx.lineWidth=b.w*6;ctx.globalAlpha=.12;ctx.stroke();ctx.globalAlpha=1});
    for(let i=0;i<26;i++){const x=(Math.sin(i*12.9+t/4000)*.5+.5)*W,y=(Math.cos(i*7.3+t/5200)*.5+.5)*H*.8,a=(Math.sin(t/300+i)*.5+.5)*.5;ctx.fillStyle=`rgba(255,240,210,${a})`;ctx.fillRect(x,y,1.6,1.6)}};
  const loop=t=>{if(!run)return;draw(t);requestAnimationFrame(loop)};
  size();addEventListener('resize',size);
  if(RM){draw(1200);return}
  new IntersectionObserver(es=>{const v=es[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(loop)}else if(!v)run=false}).observe(cv);
}
$$('canvas.lasers').forEach(lasers);
/* count-in 5 6 7 8 */
$$('.count-in').forEach(ci=>{const s=$$('.ci',ci);if(RM){s[4].classList.add('on');return}let i=0,timer,vis=false;
  new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis&&!timer)timer=setInterval(()=>{if(!vis)return;s.forEach(x=>x.classList.remove('on'));s[i%5].classList.add('on');i++},560)}).observe(ci)});
/* timeline + box step: lit once passed */
const tlx=$('.tline');
if(tlx){const items=$$('.tl',tlx);const upd=()=>{const r=tlx.getBoundingClientRect();const q=Math.max(0,Math.min(1,(innerHeight*.75-r.top)/(r.height+innerHeight*.2)));tlx.style.setProperty('--q',q);
  items.forEach((it,i)=>{if(it.getBoundingClientRect().top<innerHeight*.8)it.classList.add('on')})};if(RM){tlx.style.setProperty('--q',1);items.forEach(i=>i.classList.add('on'))}else{addEventListener('scroll',upd,{passive:true});upd()}}
const bxs=$$('[data-step]');
if(bxs.length){if(RM)bxs.forEach(b=>b.classList.add('on'));else{const bio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){const i=bxs.indexOf(e.target);setTimeout(()=>e.target.classList.add('on'),i*350);bio.unobserve(e.target)}}),{threshold:.6});bxs.forEach(b=>bio.observe(b))}}
/* estimator */
const est=$('.est');
if(est){const f=est,money=n=>'$'+Math.round(n).toLocaleString('en-US');
  const fmt=h=>{h=((h%24)+24)%24;const ap=h<12?'AM':'PM';return ((h+11)%12+1)+':00 '+ap};
  const calc=()=>{const start=+f.start.value;let hrs=+f.hours.value;f.hv.value=hrs;let end=start+hrs;const latest=26;let warn='';
    if(end>latest){hrs=latest-start;end=latest;warn='The latest time permitted is 2:00 AM, so we capped your rental at '+hrs+' hours.'}
    if(hrs<6){hrs=6;end=start+6}
    const late=Math.max(0,end-24);const rent=hrs*199,lateFee=late*199,fees=400,sub=rent+lateFee+fees,tax=sub*.075,tot=sub+tax;
    const L=[[`Rental · ${hrs} hours × $199 (${fmt(start)} – ${fmt(end)})`,rent]];if(late)L.push([`After-midnight fee · ${late} hour${late>1?'s':''} × $199`,lateFee]);
    L.push(['Cleaning fee',200],['Attendant fee',200],['Sales tax · 7.5%',tax]);
    $('.est-lines',f).innerHTML=L.map(([a,b])=>`<li><span>${a}</span><span>${money(b)}</span></li>`).join('');
    $('.est-total b',f).textContent=money(tot);
    $('.est-dep',f).textContent='Deposit to hold your date: 6 hours of rental ($1,194), non-refundable. Final balance due 8 days before your event.'+(f.cater.checked?' Full-service catering carries an 18% service fee, quoted with your menu.':'');
    const w=$('.est-warn',f);w.hidden=!warn;w.textContent=warn;
    const d=f.date.value||'(date to be decided)';
    const body=`Hi! I'd like to schedule a tour.\n\nEvent date: ${d}\nSetup starts: ${fmt(start)}\nRental: ${hrs} hours (ends ${fmt(end)})\nFull-service catering: ${f.cater.checked?'interested':'no / own caterer'}\nOnline estimate: ${money(tot)}\n\nName:\nPhone:\nGuest count:`;
    $('#est-send').href=`mailto:${EMAIL}?subject=${encodeURIComponent('Ballroom rental estimate · '+d)}&body=${encodeURIComponent(body)}`;f._total=tot};
  f.addEventListener('input',calc);calc()}
/* look builder */
const lk=$('.look');
if(lk){const out=$('.look-out',lk);const upd=()=>{const fd=new FormData(lk);const c=fd.get('center')+(fd.get('height')?' (high)':' (low)');const ex=fd.getAll('extra');
  const s=`${fd.get('linen')}, ${c.toLowerCase()}${ex.length?', plus '+ex.join(', ').toLowerCase():''}${fd.get('colors')?', in '+fd.get('colors'):''}.`;out.textContent=s.charAt(0).toUpperCase()+s.slice(1);
  const body=`Hi! Here is the look I have in mind for my event:\n\nLinens: ${fd.get('linen')}\nCenterpieces: ${c}\nExtras: ${ex.join(', ')||'none yet'}\nColors: ${fd.get('colors')||''}\nEvent date: ${fd.get('date')||''}\nGuests: ${fd.get('guests')||''}\n\nName:\nPhone:`;
  $('#look-send').href=`mailto:${EMAIL}?subject=${encodeURIComponent('My event wish list')}&body=${encodeURIComponent(body)}`};lk.addEventListener('input',upd);lk.addEventListener('change',upd);upd()}
/* inquiry form -> mailto */
const iq=$('#inq');
if(iq){iq.addEventListener('submit',e=>{e.preventDefault();const fd=new FormData(iq);const body=`Hi! I'd like to schedule a tour.\n\nName: ${fd.get('name')}\nPhone: ${fd.get('phone')}\nEmail: ${fd.get('email')}\nEvent date: ${fd.get('date')}\nEvent type: ${fd.get('type')}\nGuests: ${fd.get('guests')}\n\n${fd.get('msg')}`;
  iq._href=`mailto:${EMAIL}?subject=${encodeURIComponent('Tour request · '+(fd.get('type')||'event'))}&body=${encodeURIComponent(body)}`;location.href=iq._href})}
/* gallery filter + lightbox */
const gal=$('[data-gal]');
if(gal){$$('.chip').forEach(ch=>ch.addEventListener('click',()=>{$$('.chip').forEach(c=>c.setAttribute('aria-pressed',c===ch));const f=ch.dataset.f;$$('.gi',gal).forEach(g=>g.hidden=!(f==='all'||g.dataset.c===f))}))}
const lb=$('.tlb');
if(lb){let list=[],idx=0,last;const im=$('img',lb),cap=$('figcaption',lb);
  const show=i=>{idx=(i+list.length)%list.length;const s=list[idx];im.src=s.img.currentSrc.replace('-s.webp','.webp')||s.img.src;im.alt=s.img.alt;cap.textContent=s.img.alt};
  const open=(btn)=>{const scope=btn.closest('[data-gal]');list=$$('.gi:not([hidden])',scope).map(g=>({img:$('img',g)}));last=btn;lb.hidden=false;show(list.findIndex(x=>x.img===$('img',btn)));$('.tlb-x',lb).focus();document.body.style.overflow='hidden'};
  const close=()=>{lb.hidden=true;document.body.style.overflow='';last&&last.focus()};
  $$('.gi-b').forEach(b=>b.addEventListener('click',()=>open(b)));
  $('.tlb-x',lb).onclick=close;$('.tlb-p',lb).onclick=()=>show(idx-1);$('.tlb-n',lb).onclick=()=>show(idx+1);
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  lb.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1);
    if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(document.activeElement);if(e.shiftKey&&a<=0){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f.length-1){e.preventDefault();f[0].focus()}}});
  let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(idx+(dx<0?1:-1));sx=null})}
/* easter egg: type 5678 */
let seq='';addEventListener('keydown',e=>{if(e.target.matches('input,textarea,select'))return;seq=(seq+e.key).slice(-4);if(seq==='5678'){seq='';const t=document.createElement('div');t.className='egg';t.setAttribute('role','status');t.textContent='…and dance!';document.body.appendChild(t);
  if(!RM){const c=document.createElement('canvas');c.className='eggfx';document.body.appendChild(c);lasers(c)}setTimeout(()=>{t.remove();$('.eggfx')&&$('.eggfx').remove()},2800)}});
})();
