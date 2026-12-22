// Munkáim szalag léptetése
const szalag=document.querySelector('.szalag');
const csendes=matchMedia('(prefers-reduced-motion: reduce)').matches;
document.querySelectorAll('.nyilak button').forEach(b=>b.addEventListener('click',()=>szalag.scrollBy({left:b.dataset.l*420,behavior:csendes?'auto':'smooth'})));

// Animációk (Motion, motion.dev). Motion vagy JS nélkül minden azonnal látszik.
if(window.Motion&&!csendes){
  const {animate,inView,stagger}=Motion,e=[.22,1,.36,1];
  // Nyitó: a fotó kinyílik, a lap rácsúszik, a pipák egymás után húzódnak meg
  animate('.nyito-k>img',{clipPath:['inset(0 0 14% 0 round 10px)','inset(0 0 0% 0 round 10px)']},{duration:.9,ease:e});
  animate('.lap',{opacity:[0,1],y:[26,0]},{duration:.7,delay:.25,ease:e});
  animate('.lap li svg',{scale:[0,1],rotate:[-25,0]},{duration:.4,delay:stagger(.22,{startDelay:.7}),ease:e});
  // Folyamat és jegyzőkönyvek: sorban, amikor odaér a görgetés
  const sor=(szulo,elem,o)=>{const sz=document.querySelector(szulo),t=sz.querySelectorAll(elem);
    if(sz.getBoundingClientRect().top<innerHeight)return;
    t.forEach(x=>x.style.opacity=0);
    inView(sz,()=>{animate(t,{opacity:[0,1],...o},{duration:.6,delay:stagger(.14),ease:e})},{amount:.15})};
  sor('.menet','li',{x:[-14,0]});
  sor('.ivek','article',{y:[16,0]});
  sor('.kepes','li',{x:[14,0]});
}
