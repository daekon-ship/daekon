// Visszafogott mozgás (Motion, motion.dev). Semmit nem rejt el: minden kép és szöveg azonnal látszik.
if(window.Motion&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const {animate,inView,stagger}=Motion,ease=[.22,1,.36,1];
  animate('.par>*',{y:[14,0]},{duration:.7,delay:stagger(.08),ease});
  const g=document.querySelector('.kepek');
  if(g.getBoundingClientRect().top>innerHeight)
    inView(g,()=>{animate(g.querySelectorAll('figure'),{y:[14,0]},{duration:.6,delay:stagger(.07),ease})},{amount:.1});
}
