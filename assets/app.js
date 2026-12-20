(function(){
  var d=document, root=d.documentElement, reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $=function(s,c){return (c||d).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};

  /* intro */
  var intro=$('.intro'), skip=root.classList.contains('no-intro')||reduce;
  var introMs=skip?0:1900;
  if(intro&&!skip){setTimeout(function(){intro.classList.add('done');try{sessionStorage.setItem('kIntro','1')}catch(e){}},introMs)}

  /* line reveal wrappers */
  $$('.lns>span').forEach(function(s){var i=d.createElement('span');while(s.firstChild)i.appendChild(s.firstChild);s.appendChild(i)});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.2,rootMargin:'0px 0px -8% 0px'});
  setTimeout(function(){$$('.lns,.reveal').forEach(function(el){if(el.closest('.hero'))el.classList.add('in');else io.observe(el)})},skip?60:introMs-300);

  /* header */
  var hdr=$('#hdr'), lastY=0;
  function onHdr(){var y=scrollY;hdr.classList.toggle('solid',y>innerHeight*.75);hdr.classList.toggle('hide',y>lastY&&y>innerHeight&&!d.body.classList.contains('menu-open'));lastY=y}
  addEventListener('scroll',onHdr,{passive:true});

  /* menu */
  var burger=$('.burger'), menu=$('.menu');
  function setMenu(o){d.body.classList.toggle('menu-open',o);burger.setAttribute('aria-expanded',o);burger.setAttribute('aria-label',o?'Chiudi il menu':'Apri il menu');menu.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''}
  burger.addEventListener('click',function(){setMenu(!d.body.classList.contains('menu-open'))});
  $$('.menu a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});

  /* hero film slider */
  var stage=$('.hero-stage'), handle=$('.handle'), meters={heat:$('[data-m=heat]'),glare:$('[data-m=glare]'),priv:$('[data-m=priv]'),light:$('[data-m=light]')};
  var x=100, dragging=false, auto=null;
  function setX(v){x=Math.max(0,Math.min(100,v));stage.style.setProperty('--x',x);handle.setAttribute('aria-valuenow',Math.round(100-x));
    var p=(100-x)/100;
    meters.heat.style.width=(92-58*p)+'%';meters.glare.style.width=(95-70*p)+'%';meters.priv.style.width=(12+70*p)+'%';meters.light.style.width=(98-24*p)+'%';}
  setX(100);
  function fromEvent(e){var r=stage.getBoundingClientRect();return (e.clientX-r.left)/r.width*100}
  handle.addEventListener('pointerdown',function(e){dragging=true;cancelAnimationFrame(auto);handle.setPointerCapture(e.pointerId);stage.classList.add('dragging','touched')});
  // touch: horizontal swipe anywhere on the image moves the line, vertical swipe scrolls
  var sx=0,sy=0,swiping=null;
  stage.addEventListener('touchstart',function(e){if(handle.contains(e.target))return;var t=e.touches[0];sx=t.clientX;sy=t.clientY;swiping=null},{passive:true});
  stage.addEventListener('touchmove',function(e){if(handle.contains(e.target))return;var t=e.touches[0],dx=t.clientX-sx,dy=t.clientY-sy;
    if(swiping===null&&(Math.abs(dx)>8||Math.abs(dy)>8))swiping=Math.abs(dx)>Math.abs(dy);
    if(swiping){cancelAnimationFrame(auto);stage.classList.add('touched');setX(fromEvent(t));e.preventDefault()}},{passive:false});
  handle.addEventListener('pointermove',function(e){if(dragging)setX(fromEvent(e))});
  ['pointerup','pointercancel'].forEach(function(t){handle.addEventListener(t,function(){dragging=false;stage.classList.remove('dragging')})});
  handle.addEventListener('keydown',function(e){if(e.key==='ArrowLeft'){setX(x-4);e.preventDefault()}if(e.key==='ArrowRight'){setX(x+4);e.preventDefault()}});
  // tap on hero image moves the line (desktop click)
  stage.addEventListener('click',function(e){if(e.target===handle||handle.contains(e.target))return;if(matchMedia('(pointer:fine)').matches)tween(fromEvent(e),700)});
  function tween(to,ms){cancelAnimationFrame(auto);var from=x,t0=performance.now();(function step(t){var k=Math.min(1,(t-t0)/ms);k=1-Math.pow(1-k,3);setX(from+(to-from)*k);if(k<1)auto=requestAnimationFrame(step)})(t0)}
  setTimeout(function(){if(!dragging)tween(innerWidth<860?50:56,reduce?1:1700)},skip?500:introMs+200);
  // gentle hint until the user interacts
  setTimeout(function hint(){if(stage.classList.contains('touched')||dragging||reduce)return;var b=x;tween(b-9,500);setTimeout(function(){if(!stage.classList.contains('touched'))tween(b,600)},520);setTimeout(hint,4200)},(skip?500:introMs+200)+2600);

  /* K marks: draw header mark after intro, others when visible */
  var hk=$('.brand .kmark');setTimeout(function(){hk&&hk.classList.add('on')},skip?200:introMs-200);
  var kio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');kio.unobserve(e.target)}})},{threshold:.4});
  $$('.cta-k .kmark,.ftr-brand .kmark').forEach(function(k){kio.observe(k)});

  /* whatsapp bubble */
  var wa=$('.wa');setTimeout(function(){wa&&wa.classList.add('show')},skip?900:introMs+900);

  /* fog footer */
  (function(){
    var wrap=$('.fog-wrap'),cv=$('.fog');if(!wrap||!cv)return;
    var ctx=cv.getContext('2d'),W=0,H=0,dpr=Math.min(2,devicePixelRatio||1),drops=[],last=0,visible=false;
    function paintFog(a){ctx.globalCompositeOperation='source-over';var g=ctx.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(226,232,230,'+a+')');g.addColorStop(1,'rgba(206,216,213,'+a+')');ctx.fillStyle=g;ctx.fillRect(0,0,W,H)}
    function size(){var r=wrap.getBoundingClientRect();W=Math.round(r.width*dpr);H=Math.round(r.height*dpr);cv.width=W;cv.height=H;paintFog(.9);
      drops=[];for(var i=0;i<Math.round(W*H/9000);i++)drops.push([Math.random()*W,Math.random()*H,(Math.random()*2.2+.6)*dpr]);dots()}
    function dots(){ctx.globalCompositeOperation='source-over';drops.forEach(function(d){ctx.beginPath();ctx.arc(d[0],d[1],d[2],0,6.283);ctx.fillStyle='rgba(255,255,255,.55)';ctx.fill()})}
    function wipe(x,y,px,py){ctx.globalCompositeOperation='destination-out';var r=46*dpr;var steps=Math.max(1,Math.ceil(Math.hypot(x-px,y-py)/(r/3)));
      for(var i=0;i<=steps;i++){var ix=px+(x-px)*i/steps,iy=py+(y-py)*i/steps;var g=ctx.createRadialGradient(ix,iy,0,ix,iy,r);g.addColorStop(0,'rgba(0,0,0,.9)');g.addColorStop(.6,'rgba(0,0,0,.45)');g.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(ix,iy,r,0,6.283);ctx.fill()}
      wrap.classList.add('wiped')}
    var p=null;
    function pos(e){var r=cv.getBoundingClientRect();return [(e.clientX-r.left)*dpr,(e.clientY-r.top)*dpr]}
    cv.addEventListener('pointermove',function(e){var q=pos(e);if(p)wipe(q[0],q[1],p[0],p[1]);p=q});
    cv.addEventListener('pointerleave',function(){p=null});
    cv.addEventListener('touchmove',function(e){var t=e.touches[0],q=pos(t);if(p)wipe(q[0],q[1],p[0],p[1]);p=q},{passive:true});
    cv.addEventListener('touchend',function(){p=null});
    // fog slowly returns
    function tick(t){if(visible&&t-last>120){last=t;paintFog(.018);if(Math.random()<.3)dots()}requestAnimationFrame(tick)}
    new IntersectionObserver(function(es){visible=es[0].isIntersecting}).observe(wrap);
    var lw=innerWidth;size();addEventListener('resize',function(){if(innerWidth===lw)return;lw=innerWidth;clearTimeout(size.t);size.t=setTimeout(size,200)});requestAnimationFrame(tick);
  })();

  /* mobile action bar */
  var mbar=$('.mbar'), hero=$('#hero'), ctaSec=$('#contatti');
  function onBar(){if(!mbar)return;var past=scrollY>hero.offsetHeight*.8;var r=ctaSec.getBoundingClientRect();var atCta=r.top<innerHeight&&r.bottom>0;mbar.classList.toggle('show',past&&!atCta)}
  addEventListener('scroll',onBar,{passive:true});

  /* services dots (mobile carousel) */
  var trk=$('.sv-track'), dots=$$('.sv-dots i');
  if(trk)trk.addEventListener('scroll',function(){var cards=trk.children;var w=cards[0].offsetWidth+12;var i=Math.round(trk.scrollLeft/w);dots.forEach(function(dd,j){dd.classList.toggle('on',j===i)})},{passive:true});

  /* manifesto words */
  var mf=$('#mf');
  if(mf){mf.innerHTML=mf.textContent.trim().split(/\s+/).map(function(w){return '<span class="w">'+w+'</span>'}).join(' ')}
  var words=$$('.mf-text .w');

  /* counters */
  var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var n=+e.target.dataset.count,t0=performance.now();(function s(t){var k=Math.min(1,(t-t0)/1400);e.target.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(s)})(t0)})},{threshold:.6});
  $$('[data-count]').forEach(function(el){cio.observe(el)});

  /* scroll-driven bits */
  var sv=$('.services'), track=$('.sv-track'), prog=$('.sv-progress i'), imgs=$$('.sv-img');
  var mt=$('.mt-steps'), mtPath=$('.mt-line path'), ctaBg=$('.cta-bg'), cta=$('.cta');
  var wide=matchMedia('(min-width:861px)');
  var ticking=false;
  function frame(){ticking=false;var vh=innerHeight;
    if(words.length){var r=mf.getBoundingClientRect();var p=(vh*.85-r.top)/(r.height+vh*.35);p=Math.max(0,Math.min(1,p));var n=Math.round(p*words.length);words.forEach(function(w,i){w.classList.toggle('on',i<n)})}
    if(wide.matches&&sv){var r2=sv.getBoundingClientRect();var total=sv.offsetHeight-vh;var p2=Math.max(0,Math.min(1,-r2.top/total));var max=track.scrollWidth-track.clientWidth;track.style.transform='translate3d('+(-max*p2)+'px,0,0)';prog.style.width=(p2*100)+'%';imgs.forEach(function(im,i){im.style.setProperty('--px',((p2*(imgs.length-1)-i)*-40)+'px')})}
    else if(track){track.style.transform=''}
    if(mt){var r3=mt.getBoundingClientRect();var p3=Math.max(0,Math.min(1,(vh*.7-r3.top)/r3.height));mtPath.style.strokeDashoffset=1-p3}
    if(cta){var r4=cta.getBoundingClientRect();ctaBg.style.setProperty('--cy',(r4.top*-.12)+'px')}
  }
  function req(){if(!ticking){ticking=true;requestAnimationFrame(frame)}}
  addEventListener('scroll',req,{passive:true});addEventListener('resize',req);frame();
  mtPath&&(mtPath.setAttribute('pathLength','1'),mtPath.style.strokeDasharray='1');

  /* lab */
  var data={
    sole:{t:'Antisolare e selettiva',x:'Riduce calore e abbagliamento mantenendo la luce naturale. Le selettive lasciano passare la luce e respingono gran parte del calore.',f:'Uffici, vetrine e abitazioni esposte a sud e ovest',p:'60–110 €/m²',q:'pellicole antisolari'},
    termo:{t:'Isolamento termico',x:'Le pellicole basso emissive limitano lo scambio di calore attraverso il vetro: più fresco d’estate, meno dispersione d’inverno, senza cambiare gli infissi.',f:'Edifici dove sostituire i serramenti costerebbe troppo',p:'Su preventivo',q:'pellicole per isolamento termico'},
    sicurezza:{t:'Sicurezza e antisfondamento',x:'In caso di rottura trattiene i frammenti di vetro. I sistemi antisfondamento rendono più difficile anche l’effrazione.',f:'Negozi, scuole, uffici, edifici aperti al pubblico',p:'80–150 €/m² e oltre',q:'pellicole di sicurezza'},
    privacy:{t:'Privacy e decorative',x:'Filtra gli sguardi senza rinunciare alla luce: satinate, decorative o oscuranti, anche con grafiche personalizzate.',f:'Sale riunioni, studi, bagni, vetrate su strada',p:'35–50 €/m²',q:'pellicole privacy'},
    graffiti:{t:'Antigraffiti e protezione',x:'Uno strato di sacrificio protegge il vetro da graffi, scritte e atti vandalici: si sostituisce la pellicola, non il vetro.',f:'Vetrine, mezzi pubblici, ascensori, spazi esposti',p:'Su preventivo',q:'pellicole antigraffiti'}
  };
  var pane=$('.pane'), tabs=$$('.lab-list button'), tg=$('.pane-toggle'), tgb=$$('.pane-toggle button');
  var T=$('#lab-title'),X=$('#lab-text'),F=$('#lab-for'),P=$('#lab-price'),C=$('#lab-cta'),info=$('.lab-info');
  function setWith(w){pane.dataset.with=w;tg.classList.toggle('right',w==='1');tgb.forEach(function(b){b.classList.toggle('on',b.dataset.with===w)});
    if(pane.dataset.k==='sicurezza'){pane.classList.remove('hit');void pane.offsetWidth;pane.classList.add('hit')}}
  function setK(k){var o=data[k];pane.dataset.k=k;tabs.forEach(function(b){var on=b.dataset.k===k;b.classList.toggle('on',on);b.setAttribute('aria-selected',on)});
    T.textContent=o.t;X.textContent=o.x;F.textContent=o.f;P.textContent=o.p;
    C.href='https://wa.me/393939340749?text='+encodeURIComponent('Ciao Kreion Group, vorrei un preventivo per '+o.q+'.');
    info.classList.remove('swap');void info.offsetWidth;info.classList.add('swap');
    pane.classList.remove('hit');setWith('0');
    clearTimeout(setK.t);setK.t=setTimeout(function(){if(pane.dataset.k===k)setWith('1')},1400);}
  tabs.forEach(function(b){b.addEventListener('click',function(){setK(b.dataset.k)})});
  tgb.forEach(function(b){b.addEventListener('click',function(){clearTimeout(setK.t);setWith(b.dataset.with)})});
  var lio=new IntersectionObserver(function(es){if(es[0].isIntersecting){lio.disconnect();setTimeout(function(){setWith('1')},900)}},{threshold:.5});
  lio.observe(pane);
})();
