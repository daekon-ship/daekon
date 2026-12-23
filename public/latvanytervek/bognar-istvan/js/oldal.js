// Visszafogott mozgás (Motion, motion.dev). Nélküle vagy csökkentett mozgásnál minden azonnal látszik.
if(window.Motion&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const {animate,inView,stagger}=Motion,ease=[.22,1,.36,1];
  animate('.par>*',{opacity:[0,1],y:[14,0]},{duration:.7,delay:stagger(.1),ease});
  const g=document.querySelector('.kepek'),k=g.querySelectorAll('figure');
  if(g.getBoundingClientRect().top>innerHeight){
    k.forEach(x=>x.style.opacity=0);
    inView(g,()=>{animate(k,{opacity:[0,1],y:[16,0]},{duration:.7,delay:stagger(.1),ease})},{amount:.1});
  }
}
