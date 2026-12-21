/* Fog-alom – fotós változat: a fotók finom, felülről lefelé felfedő megjelenése görgetéskor (Motion inView).
   Csökkentett mozgásnál nincs animáció; Motion nélkül a 2,5 mp-es biztonsági háló (early.js) mindent megmutat. */
(function () {
  'use strict';
  var M = window.Motion;
  if (!M || !M.inView || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  Array.prototype.forEach.call(document.querySelectorAll('[data-kep]'), function (el) {
    el.style.clipPath = 'inset(0 0 100% 0)';
    M.inView(el, function () {
      M.animate(el, { clipPath: ['inset(0 0 100% 0)', 'inset(0 0 0% 0)'] }, { duration: 1.1, ease: [0.65, 0, 0.35, 1] })
        .then(function () { el.style.clipPath = 'none'; });
    }, { margin: '0px 0px -12% 0px' });
  });
})();

/* Fülváltáskor (kattintás) a kiválasztott fogpótlás eleje látható helyre kerül – főleg mobilon, ahol a fülrács a panel fölött van. */
(function () {
  'use strict';
  var lista = document.getElementById('potlasLista');
  if (!lista) return;
  lista.addEventListener('click', function (e) {
    var t = e.target.closest('[role=tab]'); if (!t) return;
    var panel = document.getElementById(t.getAttribute('aria-controls')); if (!panel) return;
    requestAnimationFrame(function () {
      var r = panel.getBoundingClientRect(), fejlec = 90;
      if (r.top < fejlec || r.top > window.innerHeight * 0.55) {
        var simit = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        window.scrollTo({ top: window.scrollY + r.top - fejlec - 12, behavior: simit ? 'smooth' : 'auto' });
      }
    });
  });
})();
