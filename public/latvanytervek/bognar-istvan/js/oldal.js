// Mobil menü: választás után csukódjon be
const menu=document.querySelector('.menu');
menu.addEventListener('click',e=>{if(e.target.closest('nav a'))menu.open=false});
document.addEventListener('click',e=>{if(!menu.contains(e.target))menu.open=false});

// Szolgáltatások: a bal oldali kép a szöveggel együtt vált
const kepek=[...document.querySelectorAll('.keret img')],cikkek=[...document.querySelectorAll('.szo-l article')];
let most=0;
const valt=()=>{
  let n=0;cikkek.forEach((c,i)=>{if(c.getBoundingClientRect().top<innerHeight*.55)n=i});
  if(n===most)return;
  kepek.forEach((k,i)=>{k.classList.toggle('volt',i===most);k.classList.toggle('on',i===n)});most=n;
};
addEventListener('scroll',valt,{passive:true});valt();

// Késleltetett képek: a szekciójuk közeledtével előre betöltjük őket, hogy váltáskor és kinyíláskor már meglegyenek
if('IntersectionObserver'in window){
  const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){o.unobserve(e.target);e.target.querySelectorAll('img[loading]').forEach(i=>{if(i.offsetParent)i.loading='eager'})}}),{rootMargin:'900px 0px'});
  document.querySelectorAll('.elad-k,.keret,.szo-l article,.cs,.munk-r').forEach(x=>o.observe(x));
}

// Előtte-utána csúszka: húzható egérrel és ujjal, nyíllal is állítható
document.querySelectorAll('.cs-k').forEach(k=>{
  const be=k.querySelector('input'),all=v=>{v=Math.max(0,Math.min(100,v));k.style.setProperty('--p',v+'%');be.value=v;k.dataset.p=v};
  const hol=e=>{const r=k.getBoundingClientRect();all((e.clientX-r.left)/r.width*100)};
  let fog=false;
  k.addEventListener('pointerdown',e=>{if(e.button)return;fog=true;k.dataset.volt=1;k.setPointerCapture(e.pointerId);hol(e)});
  k.addEventListener('pointermove',e=>{if(fog)hol(e)});
  for(const n of['pointerup','pointercancel','lostpointercapture'])k.addEventListener(n,()=>fog=false);
  be.addEventListener('input',()=>{k.dataset.volt=1;all(+be.value)});
  k.all=all;
});

// Nyitó rajz: szobánként kapcsolható a lámpa
const lampak=[...document.querySelectorAll('.rajz .lampa')];
document.querySelectorAll('.szoba').forEach(s=>s.addEventListener('click',()=>{
  const l=lampak[s.dataset.i],le=l.classList.toggle('le');l.classList.toggle('be',!le);
}));

// Fejléc: az arany vezeték a görgetéssel halad, a menüben az aktuális rész aláhúzva
const szal=document.querySelector('.aramszal'),menuk=[...document.querySelectorAll('.nagy a')],reszek=menuk.map(a=>document.querySelector(a.hash));
let var_=0;
const halad=()=>{var_=0;
  const h=document.documentElement;szal.style.transform=`scaleX(${Math.min(1,scrollY/Math.max(1,h.scrollHeight-innerHeight))})`;
  let n=-1;reszek.forEach((x,i)=>{if(x.getBoundingClientRect().top<innerHeight*.4)n=i});
  if(scrollY+innerHeight>h.scrollHeight-4)n=reszek.length-1;
  menuk.forEach((a,i)=>i===n?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'));
};
addEventListener('scroll',()=>{if(!var_)var_=requestAnimationFrame(halad)},{passive:true});halad();

// Mozgás (Motion, motion.dev)
if(window.Motion&&document.documentElement.classList.contains('js')){
  const {inView,animate}=Motion;
  // A csúszka egyszer megmozdul, hogy látszódjon: húzható
  document.querySelectorAll('.cs-k').forEach(k=>inView(k,()=>{animate(+k.dataset.v,[+k.dataset.v,28,72,+k.dataset.v],{duration:2.2,delay:.4,ease:'easeInOut',onUpdate:v=>{if(!k.dataset.volt)k.all(v)}})},{amount:.6}));
  // Képek alulról felfelé nyílnak ki; ami már látszik, azt nem rejtjük el
  const nyit=[...document.querySelectorAll('.kep')].filter(k=>k.offsetParent&&k.getBoundingClientRect().top>innerHeight);
  nyit.forEach(k=>{k.classList.add('zart');inView(k,()=>{k.classList.remove('zart')},{amount:.12})});
  setTimeout(()=>nyit.forEach(k=>k.classList.remove('zart')),7000);
  // Szövegblokkok finoman beúsznak; ami már látszik, azt nem rejtjük el
  const be=[...document.querySelectorAll('.elad-sz,.szo-c,.tobb article,.munk-c,.cs,.rolam-f,.rolam-t,.prof,.kerd-r>div,.kapcs-r>*')].filter(x=>x.getBoundingClientRect().top>innerHeight);
  be.forEach(x=>{x.classList.add('var');inView(x,()=>{x.classList.remove('var')},{amount:.1})});
  setTimeout(()=>be.forEach(x=>x.classList.remove('var')),9000);
  // Az áram végigfut a három lépésen
  const d=document.querySelector('.drot');
  if(d.getBoundingClientRect().top>innerHeight){d.classList.add('ki');inView(d,()=>{d.classList.remove('ki')},{amount:.35});setTimeout(()=>d.classList.remove('ki'),9000)}
}
