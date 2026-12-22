const csendes=matchMedia('(prefers-reduced-motion: reduce)').matches;
const mozog=window.Motion&&!csendes,e=[.22,1,.36,1];
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];

// Szolgáltatások: egyszerre egy nyitott panel
const panelek=$$('.panel'),kicsi=matchMedia('(max-width:1000px)');
const magas=()=>panelek.forEach(p=>p.style.setProperty('--h',p.querySelector('.tart').offsetHeight+30+'px'));
const nyit=p=>{
  const zar=kicsi.matches&&p.classList.contains('aktiv');
  panelek.forEach(x=>{const n=x===p&&!zar;x.classList.toggle('aktiv',n);x.querySelector('button').setAttribute('aria-expanded',n)});
  magas();setTimeout(magas,820);
};
panelek.forEach(p=>p.querySelector('button').addEventListener('click',()=>nyit(p)));
magas();addEventListener('resize',magas);document.fonts?.ready.then(magas);

// Munkáim: nagyítás
const nagy=$('.nagyito');
$$('.kepek button').forEach(b=>b.addEventListener('click',()=>{
  const k=nagy.querySelector('img');k.src=b.dataset.kep;k.alt=b.querySelector('img').alt;
  nagy.querySelector('p').textContent=b.querySelector('span').textContent;nagy.showModal();
  if(mozog)Motion.animate(nagy,{opacity:[0,1],scale:[.96,1]},{duration:.35,ease:e});
}));
nagy.addEventListener('click',()=>nagy.close());

// Animációk (Motion, motion.dev). Nélküle vagy csökkentett mozgásnál minden azonnal látszik.
if(mozog){
  const {animate,inView,scroll,stagger}=Motion;
  // Nyitó: felkapcsol a villany
  animate('.nyito-k img',{filter:['brightness(.18) saturate(.5)','brightness(1) saturate(1)'],scale:[1.06,1]},{duration:1.9,ease:[.3,.7,.2,1]});
  animate('.nyito-sz>*',{y:[24,0],opacity:[0,1]},{duration:.8,delay:stagger(.09,{startDelay:.1}),ease:e});
  animate('.biz li',{opacity:[0,1]},{duration:.8,delay:stagger(.1,{startDelay:.6})});
  const kesobb=(s,cb,amount=.25)=>{const x=$(s);if(x.getBoundingClientRect().top>innerHeight){cb(false);inView(x,()=>{cb(true)},{amount})}};
  // A pecsét rákerül a jegyzőkönyv lapjára
  kesobb('.pecset',k=>{const p=$('.pecset');if(!k){p.style.opacity=0;return}
    animate(p,{opacity:[0,.88],scale:[1.7,1],rotate:[-26,-13]},{duration:.5,delay:.25,ease:[.5,0,.2,1]})},.6);
  kesobb('.irat',k=>{const i=$('.irat');if(!k){i.style.opacity=0;return}animate(i,{opacity:[0,1],y:[46,0]},{duration:.9,ease:e})},.12);
  if(!kicsi.matches)scroll(animate('.par-k img',{y:['0%','-10%']},{ease:'linear'}),{target:$('.par-k'),offset:['start end','end start']});
  kesobb('.kepek',k=>{const t=$$('.kepek button');if(!k){t.forEach(x=>x.style.opacity=0);return}
    animate(t,{opacity:[0,1],y:[26,0]},{duration:.8,delay:stagger(.08),ease:e})},.1);
}
