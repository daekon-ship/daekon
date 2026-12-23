// Mobil menü: választás után csukódjon be
const menu=document.querySelector('.menu');
menu.addEventListener('click',e=>{if(e.target.closest('nav a'))menu.open=false});
document.addEventListener('click',e=>{if(!menu.contains(e.target))menu.open=false});

// Szolgáltatások: a bal oldali kép a szöveggel együtt vált
const kepek=[...document.querySelectorAll('.keret img')],cikkek=[...document.querySelectorAll('.szo-l article')];
if('IntersectionObserver'in window){
  const o=new IntersectionObserver(es=>es.forEach(e=>{
    if(!e.isIntersecting)return;
    const n=cikkek.indexOf(e.target);
    kepek.forEach((k,i)=>{k.classList.toggle('volt',k.classList.contains('on')&&i!==n);k.classList.toggle('on',i===n)});
  }),{rootMargin:'-50% 0px -50% 0px'});
  cikkek.forEach(c=>o.observe(c));
}

// Mozgás (Motion, motion.dev)
if(window.Motion&&document.documentElement.classList.contains('js')){
  const {animate,inView,scroll}=Motion,ease=[.22,1,.36,1];
  // Nyitókép: a függöny után felkapcsol a fény
  animate('.hero-k img',{filter:['brightness(.12)','brightness(.12)','brightness(.75)','brightness(.2)','brightness(1)']},{duration:3.3,times:[0,.66,.69,.74,1],ease:'easeOut'});
  // Képek alulról felfelé nyílnak ki; ami már látszik, azt nem rejtjük el
  const nyit=[...document.querySelectorAll('.kep')].filter(k=>k.offsetParent&&k.getBoundingClientRect().top>innerHeight);
  nyit.forEach(k=>{k.classList.add('zart');inView(k,()=>{k.classList.remove('zart')},{amount:.12})});
  setTimeout(()=>nyit.forEach(k=>k.classList.remove('zart')),7000);
  // Az áram végigfut a három lépésen
  const d=document.querySelector('.drot');
  if(d.getBoundingClientRect().top>innerHeight){d.classList.add('ki');inView(d,()=>{d.classList.remove('ki')},{amount:.35});setTimeout(()=>d.classList.remove('ki'),9000)}
  // Asztali nyitókép finoman elmarad görgetéskor
  if(innerWidth>1000)scroll(animate('.hero-k img',{y:[0,70]},{ease:'linear'}),{target:document.querySelector('.hero'),offset:['start start','end start']});
}
