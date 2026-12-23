// Mobil menü: választás után csukódjon be
const menu=document.querySelector('.menu');
menu.addEventListener('click',e=>{if(e.target.closest('nav a'))menu.open=false});
document.addEventListener('click',e=>{if(!menu.contains(e.target))menu.open=false});

// Visszafogott mozgás (Motion, motion.dev). Semmit nem rejt el: minden azonnal látszik.
if(window.Motion&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const {animate,inView,stagger}=Motion,ease=[.22,1,.36,1];
  animate('.nyito-k img',{scale:[1.06,1]},{duration:1.6,ease});
  animate('.nyito-sz>*',{y:[16,0]},{duration:.7,delay:stagger(.07),ease});
  document.querySelectorAll('.sor').forEach(s=>{
    if(s.getBoundingClientRect().top>innerHeight)inView(s,()=>{animate(s.querySelector('img'),{scale:[1.05,1]},{duration:1,ease})},{amount:.2});
  });
}
