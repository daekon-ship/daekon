/*
 * FOG-ALOM – Motion (motion.dev, MIT, helyben kiszolgálva)
 * 1) Betöltés: a nyitókép szövegei egymás után finoman beúsznak; a modell alulról felfelé,
 *    rétegenként felépül (implantátum → felépítmény → korona), majd lassan forog (modell.js).
 * 2) Görgetés: a [data-rv] elemek egyszer, finoman jelennek meg (inView).
 * 3) Digitális munka: a folyamatvonal balról jobbra (mobilon fentről lefelé) kirajzolódik, a pontok sorban kigyúlnak.
 * 4) Megoldások: fülváltáskor a rajz vonalai újrarajzolódnak, a szöveg felúszik.
 * 5) Németország: a szaggatott útvonal Gyulától indulva kirajzolódik.
 * prefers-reduced-motion: semmi nem mozog, minden végállapotban látszik.
 */
(function () {
  'use strict';
  var root = document.documentElement, M = window.Motion;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function done() { root.classList.add('motion-done'); }
  if (reduce || !M || !M.animate) { done(); if (window.FAModell) { window.FAModell.setProgress(1); window.FAModell.start(); } return; }
  var animate = M.animate, inView = M.inView, stagger = M.stagger;
  var EASE = [0.22, 1, 0.36, 1];
  var $ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* 1. Nyitókép */
  var heroEls = $('.hero [data-rv]');
  heroEls.forEach(function (el) { el.style.opacity = '0'; });
  animate(heroEls, { opacity: [0, 1], transform: ['translateY(14px)', 'none'] }, { duration: 0.9, delay: stagger(0.08, { startDelay: 0.1 }), ease: EASE });
  if (window.FAModell) {
    window.FAModell.start();
    animate(0, 1, { duration: 2.6, delay: 0.25, ease: [0.45, 0, 0.2, 1], onUpdate: function (v) { window.FAModell.setProgress(v); } });
  }
  var cimkek = document.getElementById('modellCimkek');
  if (cimkek) animate(cimkek, { opacity: [0, 1] }, { duration: 0.8, delay: 2.4 });
  var csillag = document.getElementById('modellCsillag');
  if (csillag) setTimeout(function () { csillag.classList.add('is-on'); }, 2650);   // CSS-átmenet: SVG-n megbízhatóbb

  /* 2. Görgetésre megjelenő elemek */
  $('[data-rv]').forEach(function (el) {
    if (el.closest('.hero')) return;
    el.style.opacity = '0';
    inView(el, function () {
      animate(el, { opacity: [0, 1], transform: ['translateY(18px)', 'none'] }, { duration: 0.85, ease: EASE });
    }, { margin: '0px 0px -12% 0px' });
  });
  done();

  /* 3. Folyamatvonal */
  var fv = document.getElementById('folyamatVonal');
  if (fv) {
    var mobil = window.matchMedia('(max-width: 860px)').matches, tengely = mobil ? 'scaleY' : 'scaleX';
    fv.style.transform = tengely + '(0)';
    var pontok = $('.folyamat li');
    pontok.forEach(function (li) { li.style.opacity = '.25'; });
    inView('.folyamat', function () {
      animate(fv, { transform: [tengely + '(0)', tengely + '(1)'] }, { duration: 1.6, ease: [0.65, 0, 0.35, 1] });
      pontok.forEach(function (li, i) { setTimeout(function () { li.classList.add('is-lit'); }, 150 + i * 240); });
      animate(pontok, { opacity: [0.25, 1] }, { duration: 0.5, delay: stagger(0.24, { startDelay: 0.15 }) });
    }, { margin: '0px 0px -20% 0px' });
  }

  /* 4. Megoldások – rajz újrarajzolása fülváltáskor */
  function rajzol(panel) {
    var paths = $('.ab path, .ab circle', panel);
    paths.forEach(function (p) { p.setAttribute('pathLength', '1'); });
    var solid = paths.filter(function (p) { return !/ab-(halo|vek|szagg)/.test(p.getAttribute('class') || ''); });
    solid.forEach(function (p) { p.style.strokeDasharray = '1'; });
    animate(solid, { strokeDashoffset: [1, 0] }, { duration: 1.1, delay: stagger(0.05), ease: EASE });
    animate($('.panel__txt > *', panel), { opacity: [0, 1], transform: ['translateY(10px)', 'none'] }, { duration: 0.6, delay: stagger(0.05), ease: EASE });
  }
  document.addEventListener('fa:panel', function (e) { rajzol(e.detail); });
  var elso = document.querySelector('.panel:not([hidden])');
  if (elso) inView(elso, function () { rajzol(elso); }, { margin: '0px 0px -20% 0px' });

  /* 5. Útvonal Gyula → Németország: a pont oda-vissza utazik az íven (csak láthatóan) */
  var iv = document.getElementById('utIv'), mozgo = document.getElementById('utMozgo');
  var racs = document.querySelector('.u-racs'), NS = 'http://www.w3.org/2000/svg';
  if (racs) for (var x = 26; x < 520; x += 26) for (var y = 26; y < 400; y += 26) {
    var c = document.createElementNS(NS, 'circle'); c.setAttribute('cx', x); c.setAttribute('cy', y); c.setAttribute('r', 0.9); racs.appendChild(c);
  }
  if (iv && mozgo) {
    var L = iv.getTotalLength(), fut = null;
    inView('#utvonal', function () {
      animate('.u-gyuru', { transform: ['scale(.3)', 'scale(1)'], opacity: [0, 0.35] }, { duration: 1.2, delay: stagger(0.5), ease: EASE });
      fut = animate(0, 1, { duration: 4.2, repeat: Infinity, repeatType: 'reverse', ease: [0.45, 0, 0.55, 1], onUpdate: function (v) {
        var p = iv.getPointAtLength(v * L); mozgo.setAttribute('cx', p.x.toFixed(1)); mozgo.setAttribute('cy', p.y.toFixed(1));
      } });
      return function () { if (fut) fut.pause(); };
    }, { margin: '0px 0px -10% 0px' });
  }
})();
