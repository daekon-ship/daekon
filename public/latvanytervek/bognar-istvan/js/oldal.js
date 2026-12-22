const csendes=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sorok=[...document.querySelectorAll('details')],kepek=[...document.querySelectorAll('.valto img')];
const mozog=window.Motion&&!csendes,e=[.22,1,.36,1];

// Szolgáltatások: egyszerre egy nyitott sor, mellette a hozzá tartozó kép
sorok.forEach(d=>d.addEventListener('toggle',()=>{
  if(!d.open)return;
  sorok.forEach(x=>{if(x!==d)x.open=false});
  kepek.forEach((k,i)=>k.classList.toggle('aktiv',i==d.dataset.i));
  if(mozog)Motion.animate(d.querySelector('.nyilo'),{opacity:[0,1],y:[-8,0]},{duration:.45,ease:e});
}));

// Animációk (Motion, motion.dev). Nélküle vagy csökkentett mozgásnál minden azonnal látszik.
if(mozog){
  const {animate,inView,scroll,stagger}=Motion;
  animate('.nyito-k img',{scale:[1.07,1],opacity:[.35,1]},{duration:1.6,ease:e});
  animate('.nyito-sz>*',{y:[22,0],opacity:[0,1]},{duration:.8,delay:stagger(.09,{startDelay:.15}),ease:e});
  animate('.harom svg',{scale:[0,1]},{duration:.5,delay:stagger(.16,{startDelay:.8}),ease:e});
  // Az iratok szétnyílnak, amikor a blokk képernyőre ér
  const ir=document.querySelector('.iratok');
  if(ir.getBoundingClientRect().top>innerHeight){
    ir.style.setProperty('--r1','0deg');ir.style.setProperty('--r2','0deg');
    inView(ir,()=>{animate(0,1,{duration:1.1,ease:e,onUpdate:v=>{ir.style.setProperty('--r1',2.2*v+'deg');ir.style.setProperty('--r2',-1.3*v+'deg')}})},{amount:.3});
  }
  const sor=(sz,el)=>{sz=document.querySelector(sz);const t=sz.querySelectorAll(el);
    if(sz.getBoundingClientRect().top<innerHeight)return;
    t.forEach(x=>x.style.opacity=0);
    inView(sz,()=>{animate(t,{opacity:[0,1],y:[18,0]},{duration:.7,delay:stagger(.08),ease:e})},{amount:.12})};
  sor('.menet','li');sor('.kepek','figure');sor('.kepes','li');
}
