/*
 * G-Factor – Motion (motion.dev, MIT, helyben kiszolgálva)
 * 1) Nyitókép: a kép finoman „fókuszba áll” (méretarány 1,035 → 1).
 * 2) Görgetés: a .reveal elemek finoman, egyszer jelennek meg (inView).
 * prefers-reduced-motion esetén semmi nem mozog; a végállapot a HTML-ben van.
 */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var M = window.Motion;
  function done() { root.classList.add('motion-done'); }
  if (reduce || !M || !M.animate) { done(); return; }
  var animate = M.animate, inView = M.inView;
  // SVG-elemeken a WAAPI-alapú animateMini fut (CSS-tulajdonságot animál, a késleltetés alatt is a kezdőállapotot tartja)
  var svgAnimate = M.animateMini || M.animate;

  /* --- 1. Nyitókép --- */
  var sheets = Array.prototype.slice.call(document.querySelectorAll('.sheet'));
  // Kiinduló „rendetlenség” (eltolás px, forgatás fok) – a végállapot a style attribútumban van
  var chaos = [[-46, 34, -11], [58, -26, 9], [-30, -40, -6], [34, 44, 7]];
  sheets.forEach(function (el, i) {
    var end = el.style.transform;
    var m = /translate\(([-\d.]+)px,\s*([-\d.]+)px\)\s*rotate\(([-\d.]+)deg\)/.exec(end);
    if (!m) return;
    var x = +m[1], y = +m[2], r = +m[3], c = chaos[i] || [0, 0, 0];
    var from = 'translate(' + (x + c[0]) + 'px,' + (y + c[1]) + 'px) rotate(' + (r + c[2]) + 'deg)';
    el.style.opacity = '1';
    svgAnimate(el, { transform: [from, end], opacity: [0, 1] }, { duration: 1.1, delay: 0.15 + i * 0.12, ease: [0.22, 1, 0.36, 1] });
  });
  var lines = document.querySelectorAll('.sum__line, .tick');
  Array.prototype.forEach.call(lines, function (ln, i) {
    svgAnimate(ln, { strokeDasharray: ['0 1', '1 1'] }, { duration: 0.6, delay: 1.25 + i * 0.18, ease: [0.33, 1, 0.68, 1] });
  });
  var pen = document.querySelector('.pen');
  if (pen) {
    var pend = pen.style.transform;
    pen.style.opacity = '1';
    svgAnimate(pen, { transform: [pend.replace('translate(372px,498px)', 'translate(452px,580px)'), pend], opacity: [0, 1] }, { duration: 0.9, delay: 1.0, ease: [0.22, 1, 0.36, 1] });
  }
  var nb = document.querySelector('.notebook');
  if (nb) {
    var nend = nb.style.transform; nb.style.opacity = '1';
    svgAnimate(nb, { transform: [nend.replace('rotate(9deg)', 'rotate(15deg)'), nend], opacity: [0, 1] }, { duration: 1.0, delay: 0.05, ease: [0.22, 1, 0.36, 1] });
  }
  var cp = document.querySelector('.compass'), needle = document.querySelector('.needle');
  if (cp) { cp.style.opacity = '1'; svgAnimate(cp, { opacity: [0, 1] }, { duration: 0.6, delay: 0.5 }); }
  if (needle) svgAnimate(needle, { transform: ['rotate(118deg)', 'rotate(-10deg)', 'rotate(4deg)', 'rotate(0deg)'] }, { duration: 1.8, delay: 0.7, ease: [0.22, 1, 0.36, 1] });
  // Nyitókép: finom „fókuszba állás” (csak méretarány, az átlátszóság nem változik – az LCP-t nem késlelteti)
  var himg = document.querySelector('.hero__img');
  if (himg) animate(himg, { transform: ['scale(1.035)', 'scale(1)'] }, { duration: 1.4, ease: [0.22, 1, 0.36, 1] });
  // A szöveg (LCP) szándékosan nem animált: azonnal olvasható.
  setTimeout(done, 2600);

  /* --- 2. Görgetéses megjelenés --- */
  if (inView) {
    document.querySelectorAll('.reveal').forEach(function (el) {
      el.classList.add('reveal--armed');
      inView(el, function () {
        animate(el, { opacity: [0, 1], transform: ['translateY(18px)', 'translateY(0)'] }, { duration: 0.7, ease: [0.22, 1, 0.36, 1] });
        el.classList.remove('reveal--armed');
      }, { amount: 0.25 });
    });
    // Finom arany vonal: a szekciók szemöldökcímének vonala kirajzolódik
    document.querySelectorAll('.sec-head, .switch__copy, .about__copy, .contact__info').forEach(function (el) {
      el.classList.add('reveal-line');
      inView(el, function () { el.classList.add('is-in'); }, { amount: 0.3 });
    });
  }
})();
