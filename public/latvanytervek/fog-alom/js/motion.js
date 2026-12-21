/*
 * Fog-alom – Motion (motion.dev, MIT, helyben kiszolgálva)
 * 1) Betöltés: a nyitókép szövegei egymás után finoman beúsznak; a modell alulról felfelé,
 *    rétegenként felépül (implantátum → felépítmény → korona), majd lassan forog (modell.js).
 * 2) Görgetés: a [data-rv] elemek egyszer, finoman jelennek meg (inView).
 * 3) Munkamódszer: a munka útjának pontjai sorban, logókékkel kigyúlnak.
 * 4) Fogpótlások és teleszkópos lépések: az ábrák fő vonalai kirajzolódnak (fülváltáskor újra), a szöveg felúszik.
 * 5) Németország: egy pont lassan oda-vissza utazik Gyula és Németország között (csak láthatóan).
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

  /* 3. Munka útja: pontok sorban kigyúlnak */
  var utPontok = $('.ut li');
  if (utPontok.length) inView('.ut', function () {
    utPontok.forEach(function (li, i) { setTimeout(function () { li.classList.add('is-lit'); }, 200 + i * 260); });
  }, { margin: '0px 0px -25% 0px' });

  /* 4. Ábrák kirajzolása (fülváltáskor és a teleszkópos lépéseknél).
     CSS-átmenettel – SVG-n megbízhatóbb; a szaggatott segédvonalak nem rajzolódnak, csak a fő vonalak. */
  var SZAGG = /ab-(rejt|vezeto|szagg|csont|iny)/;
  function kirajzol(root, kesleltetes) {
    var vonalak = $('.ab path', root).filter(function (p) { return !SZAGG.test(p.getAttribute('class') || ''); });
    vonalak.forEach(function (p, i) {
      p.setAttribute('pathLength', '1');
      p.style.transition = 'none'; p.style.strokeDasharray = '1'; p.style.strokeDashoffset = '1';
      p.getBoundingClientRect();
      p.style.transition = 'stroke-dashoffset 0.9s cubic-bezier(.22,1,.36,1) ' + ((kesleltetes || 0) + Math.min(i * 0.03, 0.6)) + 's';
      requestAnimationFrame(function () { p.style.strokeDashoffset = '0'; });
    });
  }
  function rajzol(panel) {
    kirajzol(panel, 0);
    animate($('.panel__txt > *', panel), { opacity: [0, 1], transform: ['translateY(10px)', 'none'] }, { duration: 0.6, delay: stagger(0.05), ease: EASE });
  }
  document.addEventListener('fa:panel', function (e) { rajzol(e.detail); });
  var elso = document.querySelector('.panel:not([hidden])');
  if (elso) inView(elso, function () { kirajzol(elso, 0.1); }, { margin: '0px 0px -20% 0px' });
  $('.tele__lepesek li').forEach(function (li, i) {
    inView(li, function () { kirajzol(li, 0.15 + i * 0.25); }, { margin: '0px 0px -15% 0px' });
  });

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
