/* FOG-ALOM – korai jelzők: JS + mozgás engedélyezve → a megjelenő elemek kezdőállapota rejtett.
   Biztonsági háló: 2,5 mp után minden láthatóvá válik, ha a Motion nem töltődne be. */
(function(){var d=document.documentElement;
try{if(localStorage.getItem('fa-jel')==='ki')d.classList.add('jel-ki')}catch(e){}
if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){d.classList.add('mo');setTimeout(function(){d.classList.add('motion-done')},2500)}})();
