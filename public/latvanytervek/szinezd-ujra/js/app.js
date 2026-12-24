(function(){
'use strict';
const $=(s,r)=>(r||document).querySelector(s),$$=(s,r)=>[...(r||document).querySelectorAll(s)];
const C=window.SZU,M=window.Motion||{},calm=matchMedia('(prefers-reduced-motion:reduce)').matches,root=document.documentElement;

/* logó, ha már megvan */
if(C.logo){const i=new Image();i.src=C.logo;i.alt='Színezd Újra – Szobafestés Szeged';$('#brand').replaceChildren(i);}

/* ---------- a fal ---------- */
const box=$('.fal__in'),sec=$('#fal'),hg=$('#henger');
const wall=new window.SzuWall($('#wall'),{color:C.szinek[0].hex});
const cel=()=>{const m=wall.w<700,k=m?1:Math.max(3,Math.round(wall.cols*.42)),f=m?.42:.5;return (k+(k%2?1-f:f))/wall.cols;};
const START=cel();
let target=0,cur=null,mode='ut',hx=0,hy=0,ang=0,visible=true,anim=null;
const place=(x,y,a)=>{hx=x;hy=y;ang=a;const rw=wall.rw;hg.style.setProperty('--rw',rw+'px');hg.style.transformOrigin=rw/2+'px '+rw*.17+'px';
  hg.style.transform=`translate(${x-rw/2}px,${y-rw*.17}px) rotate(${a}rad)`;hg.style.opacity=1;};
const sweep=(to,sec)=>{if(anim)anim.stop();mode='ut';
  if(calm||!M.animate){target=to;wall.advance(to);return;}
  const from=wall.pos;anim=M.animate(from,to,{duration:sec,ease:[.35,0,.25,1],onUpdate:v=>{if(v>target)target=v;},onComplete:()=>{anim=null;}});};
const scrollP=()=>{const r=sec.getBoundingClientRect(),d=r.height-innerHeight;return d>0?Math.max(0,Math.min(1,-r.top/(d*.86))):0;};
const onScroll=()=>{const p=scrollP();if(p>0&&!calm){const t=START+(1-START)*p;if(t>target){target=t;mode='ut';}}
  if(wall.sun!==p){wall.sun=p;wall.dirty=true;}};
let last=0;
const loop=t=>{requestAnimationFrame(loop);if(!visible)return;const dt=Math.min(60,t-last);last=t;
  if(target>wall.pos){const g=target-wall.pos,s=g<.0015?g:g*(1-Math.pow(.8,dt/16));const p=wall.advance(wall.pos+s);if(mode==='ut')place(p[0],p[1],ang*.7);}
  wall.tick();};
new IntersectionObserver(e=>{visible=e[0].isIntersecting;}).observe(sec);
addEventListener('scroll',onScroll,{passive:true});
let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(wall.resize()){const p=wall.at(wall.pos);place(p[0],p[1],0);wall.render();}},120);});
/* festés egérrel vagy ujjal */
const near=(a,b)=>{while(a-b>Math.PI/2)a-=Math.PI;while(b-a>Math.PI/2)a+=Math.PI;return a;};
box.addEventListener('pointermove',e=>{
  if(e.target.closest('a,.kartya')){cur=null;return;}
  const r=box.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
  if(y<parseFloat(getComputedStyle(root).getPropertyValue('--menny'))){cur=null;return;}
  if(!cur){cur=[x,y];cur.uj=true;mode='kez';place(x,y,ang);return;}
  const dx=x-cur[0],dy=y-cur[1],L=Math.hypot(dx,dy);if(L<3)return;
  const a=near(Math.atan2(dy,dx)-Math.PI/2,ang),a0=cur.uj?a:ang,na=cur.uj?a:ang+(a-ang)*Math.min(1,L/70);
  mode='kez';wall.line(cur[0],cur[1],x,y,na,a0);place(x,y,na);cur=[x,y];
});
['pointerleave','pointerup','pointercancel'].forEach(n=>box.addEventListener(n,()=>{cur=null;}));
box.addEventListener('pointerdown',e=>{if(e.pointerType!=='mouse')cur=null;});

/* színkártya */
C.szinek.forEach((s,i)=>{const l=document.createElement('label');l.innerHTML=`<input type="radio" name="szin" ${i?'':'checked'}><i style="--c:${s.hex}"></i>`;l.append(s.nev);
  l.firstChild.addEventListener('change',()=>{root.style.setProperty('--szin',s.hex);const to=Math.max(target,START);if(anim){anim.stop();anim=null;}
    wall.setColor(s.hex);wall.pos=0;target=0;wall.off=0;sweep(to,1.5);falak(s.hex);});$('#szinek').append(l);});

/* ---------- képek a falon ---------- */
const kepek=$('#kepek'),dlg=$('#nagykep'),AR=[[4,3],[3,4],[1,1],[4,5],[1,1],[3,2]],cvs=[];
C.munkak.forEach((m,i)=>{const f=document.createElement('figure');f.className='kep';
  if(m.src){const b=document.createElement('button');b.type='button';b.className='kep__k';const im=new Image();im.src=m.src;im.alt=m.alt||'Szobafestés Szegeden, kész munka';im.loading='lazy';im.decoding='async';b.append(im);
    b.addEventListener('click',()=>{const q=$('img',dlg);q.src=m.src;q.alt=im.alt;$('p',dlg).textContent=m.felirat||'';dlg.showModal();});f.append(b);
    if(m.felirat){const c=document.createElement('figcaption');c.textContent=m.felirat;f.append(c);}}
  else{const d=document.createElement('div');d.className='kep__k';const c=document.createElement('canvas'),a=AR[i%6];c.width=640;c.height=Math.round(640*a[1]/a[0]);c.setAttribute('aria-hidden','true');cvs.push([c,m.minta,C.szinek[(m.szin||0)%C.szinek.length].hex]);d.append(c);f.append(d);}
  kepek.append(f);});
cvs.forEach(c=>window.SzuMinta(c[0],c[1],c[2]));
$('button',dlg).addEventListener('click',()=>dlg.close());dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close();});

/* parketta */
(function(){let s=5,o='';const r=()=>(s=(s*16807)%2147483647)/2147483647,sz=['#A47A52','#B08659','#9A7049','#B98F62','#A98056'];
  const rows=[[0,20],[20,50],[50,100]],X=(x,y)=>600+(x-600)*(1+y/100*.9);
  rows.forEach((q,j)=>{for(let x=-400+j*70;x<1700;x+=190)o+=`<path d="M${X(x,q[0])} ${q[0]}L${X(x+190,q[0])} ${q[0]}L${X(x+190,q[1])} ${q[1]}L${X(x,q[1])} ${q[1]}z" fill="${sz[r()*5|0]}" stroke="#7C5838" stroke-width=".7"/>`;});
  $('#parketta').innerHTML=o;$('#parketta2').innerHTML=o;})();

/* ---------- színskála ---------- */
const arts=$$('#skala article');
arts.forEach(a=>$('button',a).addEventListener('click',()=>{const on=a.classList.contains('nyitva')&&innerWidth<=820;
  arts.forEach(b=>{const n=b===a&&!on;b.classList.toggle('nyitva',n);$('button',b).setAttribute('aria-expanded',n);});}));

/* ---------- munkamenet ---------- */
/* a második fal: a négy lépés ugyanazon a felületen játszódik le */
const h2=$('#henger2');h2.innerHTML=hg.innerHTML;
const w2=new window.SzuWall($('#wall2'),{color:C.szinek[0].hex,ghosts:[[.14,.25,.25,.42],[.44,.25,.15,.17]],crack:.8,sun:[.62,.3],L:0,rw:.155});
let a2=null,st2=1,sz2=C.szinek[0].hex;
const tesz2=p=>{const rw=w2.rw;h2.style.setProperty('--rw',rw+'px');h2.style.transform=`translate(${p[0]-rw/2}px,${p[1]-rw*.17}px)`;};
const proba=()=>C.szinek.slice(0,3).forEach((s,i)=>w2.patch(s.hex,.45+i*.155,.5,.125,.27));
function allapot(k){if(a2){a2.stop();a2=null;}const elore=k>st2;st2=k;
  const cel2=k<3?0:k===3?(4+.48)/w2.cols:1;
  if(!elore||k<3){w2.clear();w2.wetT=0;w2.off=2;if(k>1)proba();if(k===3)w2.advance(cel2,true);}
  const tol=w2.pos,L0=w2.L,L1=k===4?1:0;
  if(calm||!M.animate){tesz2(w2.advance(cel2,true));w2.L=L1;w2.render();return;}
  a2=M.animate(0,1,{duration:cel2>tol?1.5:.5,ease:[.35,0,.25,1],onUpdate:t=>{tesz2(w2.advance(tol+(cel2-tol)*t));w2.L=L0+(L1-L0)*t;w2.dirty=true;}});}
function falak(h){w2.setColor(h);sz2=h;w2.clear();if(st2>1)proba();if(st2>2)w2.advance(st2===3?(4+.48)/w2.cols:1,true);}
let lat2=false;new IntersectionObserver(e=>{lat2=e[0].isIntersecting;if(lat2)w2.dirty=true;}).observe($('#szoba'));
(function k2(){requestAnimationFrame(k2);if(lat2)w2.tick();})();
addEventListener('resize',()=>setTimeout(()=>{const p=w2.pos;if(w2.resize()){w2.clear();if(st2>1)proba();tesz2(w2.advance(p,true));w2.render();}},160));
(function(){const d=document.createElement('div');d.className='kep__k';const m=C.munkak.find(q=>q.src);if(m){const i=new Image();i.src=m.src;i.alt='';d.append(i);}else{const c=document.createElement('canvas');c.width=360;c.height=480;d.append(c);window.SzuMinta(c,'labazat',C.szinek[1].hex);}$('#vissza').append(d);})();
const lis=$$('#lepesek li'),szoba=$('#szoba');
const lep=()=>{const line=innerWidth<=820?innerHeight*.72:innerHeight*.56;let k=0;lis.forEach((l,i)=>{if(l.getBoundingClientRect().top<line)k=i;});
  if(szoba.dataset.lepes!=k+1){szoba.dataset.lepes=k+1;allapot(k+1);lis.forEach((l,i)=>l.classList.toggle('akt',i===k));}};
addEventListener('scroll',lep,{passive:true});lep();

/* ---------- üzenet ---------- */
const ta=$('#szoveg'),val=n=>$(`input[name=${n}]:checked`).value;let sajat=false;
const link=()=>{const t=encodeURIComponent(ta.value),ios=/iPad|iPhone|iPod/.test(navigator.userAgent);
  $('#sms').href=`sms:${C.tel}${ios?'&':'?'}body=${t}`;$('#mail').href=`mailto:${C.email}?subject=${encodeURIComponent('Ajánlatkérés szobafestésre')}&body=${t}`;};
const ir=()=>{const m=val('mit'),s=m==='mást'?'Festéshez kérnék ajánlatot.':`Ajánlatot szeretnék kérni, ${m} kellene kifesteni.`;
  if(!sajat)ta.value=`Szia! ${s} ${val('mikor')} Mikor tudnánk beszélni?`;link();};
$$('.uzenet input').forEach(i=>i.addEventListener('change',ir));ta.addEventListener('input',()=>{sajat=true;link();});ir();

/* térkép csak kérésre */
$('#terkepGomb').addEventListener('click',e=>{const f=document.createElement('iframe');f.title='Térkép: 6723 Szeged, Hajós u. 24/A';f.referrerPolicy='no-referrer-when-downgrade';
  f.src='https://www.google.com/maps?q='+encodeURIComponent('6723 Szeged, Hajós u. 24/A')+'&output=embed';$('#terkep').append(f);e.currentTarget.remove();});

/* hívósáv: csak akkor, ha nincs a képernyőn másik hívógomb */
const sav=$('#hivosav'),lat=new Set();
const io=new IntersectionObserver(es=>{es.forEach(e=>e.isIntersecting?lat.add(e.target):lat.delete(e.target));sav.classList.toggle('fel',lat.size===0);});
[$('.fal__szoveg .gombok'),$('#kapcsolat'),$('footer')].forEach(e=>io.observe(e));

/* belépő mozgások (Motion) */
if(!calm&&M.inView&&M.animate){
  const be=(s,kf,o)=>$$(s).forEach((el,i)=>{if(el.getBoundingClientRect().top<innerHeight)return;el.style.opacity=0;
    M.inView(el,()=>{M.animate(el,kf,Object.assign({duration:.7,ease:[.2,.7,.2,1]},o&&o(i)));},{amount:.15});});
  if(innerWidth>820)be('.kep',{opacity:[0,1],y:[-26,0],rotate:[-1.1,0]},i=>({delay:(i%3)*.09}));
  be('.munkak__fej,.mikor__fej,.menet h2',{opacity:[0,1],y:[18,0]});
}
/* indulás */
wall.render();onScroll();place(wall.w-wall.step/2,0,0);
if(calm){wall.advance(START);target=START;const p=wall.at(START);place(p[0],p[1],0);wall.wetT=0;wall.wc.clearRect(0,0,9999,9999);wall.render();}
else sweep(START,2);
requestAnimationFrame(loop);
window.__szu={wall,get target(){return target;}};
})();
