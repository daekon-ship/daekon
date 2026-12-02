/* Dobi Tyre Dealer Kft. – látványterv (DAEKON)
   Interakciók + Motion (motion.dev) animációk. Csökkentett mozgásnál / Motion nélkül minden azonnal látszik. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var M = window.Motion;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canAnim = !!M && !reduce && doc.classList.contains('anim');
  if (!canAnim) doc.classList.remove('anim');
  var ease = [0.22, 0.7, 0.2, 1];
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var mobil = window.matchMedia('(max-width: 960px)');

  /* ---------- Fejléc, mobil hívássáv ---------- */
  var hdr = $('#fejlec'), mcta = $('#mcta'), ajanlat = $('#ajanlat') || $('#kapcsolat'), lab = $('.lab'), fiok = $('#fiok');
  var elso = $('.hos') || $('.lapfej');
  function onScroll() {
    var y = window.scrollY;
    hdr.classList.toggle('is-gorgetve', y > 12);
    if (!mcta) return;
    var vh = window.innerHeight;
    var tul = elso ? elso.getBoundingClientRect().bottom < 80 : y > 300;
    var aj = ajanlat ? ajanlat.getBoundingClientRect() : null;
    var ajanlatban = aj ? (aj.top < vh * 0.8 && aj.bottom > 0) : false;
    var labban = lab.getBoundingClientRect().top < vh - 10;
    var be = tul && !ajanlatban && !labban && fiok.hidden;
    mcta.classList.toggle('is-be', be);
    mcta.setAttribute('aria-hidden', be ? 'false' : 'true');
    $$('a', mcta).forEach(function (a) { a.tabIndex = be ? 0 : -1; });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- Mobil menü ---------- */
  var mg = $('#menugomb');
  function menu(nyit) {
    fiok.hidden = !nyit;
    mg.setAttribute('aria-expanded', nyit ? 'true' : 'false');
    mg.setAttribute('aria-label', nyit ? 'Menü bezárása' : 'Menü megnyitása');
    mg.querySelector('use').setAttribute('href', nyit ? '#i-x' : '#i-menu');
    document.body.style.overflow = nyit ? 'hidden' : '';
    if (nyit && canAnim) M.animate($$('.fiok__link, .fiok__alja', fiok), { opacity: [0, 1], x: [-14, 0] }, { duration: 0.35, delay: M.stagger(0.04), ease: ease });
    onScroll();
  }
  if (mg) mg.addEventListener('click', function () { menu(fiok.hidden); });
  if (fiok) {
    $$('a', fiok).forEach(function (a) { a.addEventListener('click', function () { menu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !fiok.hidden) { menu(false); mg.focus(); } });
  }
  mobil.addEventListener && mobil.addEventListener('change', function (e) { if (!e.matches && !fiok.hidden) menu(false); });

  /* ---------- Aktív menüpont ---------- */
  var navLinks = $$('.nav a[href^="#"], .ugrosav a[href^="#"]');
  if ('IntersectionObserver' in window && navLinks.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        navLinks.forEach(function (a) { a.classList.toggle('is-aktiv', a.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-40% 0px -55% 0px' });
    $$('main section[id]').forEach(function (s) { io.observe(s); });
  }

  /* ---------- Termék-CTA → űrlap előválasztás ---------- */
  var urlap = $('#urlap'), kat = $('#f-kat');
  $$('[data-kat]').forEach(function (a) {
    if (a.tagName !== 'A') return;
    a.addEventListener('click', function () {
      if (kat) kat.value = a.getAttribute('data-kat');
      setTimeout(function () { var n = $('#f-nev'); if (n) n.focus({ preventScroll: true }); }, 650);
    });
  });

  /* ---------- Bemutató űrlap (nem küld adatot) ---------- */
  if (urlap) {
    urlap.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      function ell(id, hid, uz, felt) {
        var el = $(id), h = $(hid), j = felt(el.value.trim());
        el.setAttribute('aria-invalid', j ? 'false' : 'true');
        if (j) { el.removeAttribute('aria-describedby'); h.textContent = ''; } else { el.setAttribute('aria-describedby', hid.slice(1)); h.textContent = uz; if (ok) el.focus(); ok = false; }
      }
      ell('#f-nev', '#h-nev', 'Kérjük, adja meg a nevét.', function (v) { return v.length > 1; });
      ell('#f-elerh', '#h-elerh', 'Telefonszám vagy e-mail-cím szükséges.', function (v) { return /@.+\./.test(v) || v.replace(/\D/g, '').length >= 8; });
      ell('#f-kat', '#h-kat', 'Válasszon kategóriát.', function (v) { return !!v; });
      if (!ok) return;
      var kesz = $('#urlap-kesz');
      kesz.hidden = false; kesz.focus();
      if (canAnim) M.animate(kesz, { opacity: [0, 1], y: [10, 0] }, { duration: 0.4, ease: ease });
    });
  }

  /* ---------- Galéria: szűrők + nagyító ---------- */
  var gal = $('[data-galeria]');
  $$('.szuro').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-szuro');
      $$('.szuro').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      $$('.g', gal).forEach(function (g) {
        var lat = k === 'mind' || g.getAttribute('data-kat') === k;
        g.hidden = !lat;
        if (lat && canAnim) M.animate(g, { opacity: [0, 1], scale: [0.98, 1] }, { duration: 0.35, ease: ease });
      });
    });
  });

  var nagy = $('#nagyito'), nImg = $('#nagyito-img'), nCim = $('#nagyito-cim'), aktiv = 0, elozoFokusz = null;
  function kepek() { return $$('.g:not([hidden]) button[data-nagy]', gal || document); }
  function mutat(i) {
    var l = kepek(); if (!l.length) return;
    aktiv = (i + l.length) % l.length;
    var b = l[aktiv], img = b.querySelector('img'), cap = b.parentNode.querySelector('figcaption');
    nImg.src = b.getAttribute('data-nagy'); nImg.alt = img.alt;
    nCim.textContent = (cap ? cap.textContent.replace(/^(Gumi|Ülés|Villa)/, '$1 · ') : img.alt) + '  (' + (aktiv + 1) + '/' + l.length + ')';
    if (canAnim) M.animate(nImg, { opacity: [0, 1], scale: [0.97, 1] }, { duration: 0.3, ease: ease });
  }
  function nyit(i) { elozoFokusz = document.activeElement; nagy.hidden = false; document.body.style.overflow = 'hidden'; mutat(i); $('[data-zar]', nagy).focus(); }
  function zar() { nagy.hidden = true; document.body.style.overflow = ''; if (elozoFokusz) elozoFokusz.focus(); }
  if (nagy) {
    document.addEventListener('click', function (e) {
      var b = e.target.closest && e.target.closest('button[data-nagy]');
      if (b) nyit(kepek().indexOf(b));
    });
    $('[data-zar]', nagy).addEventListener('click', zar);
    $('[data-elozo]', nagy).addEventListener('click', function () { mutat(aktiv - 1); });
    $('[data-kovetkezo]', nagy).addEventListener('click', function () { mutat(aktiv + 1); });
    nagy.addEventListener('click', function (e) { if (e.target === nagy || e.target.classList.contains('nagyito__kep')) zar(); });
    document.addEventListener('keydown', function (e) {
      if (nagy.hidden) return;
      if (e.key === 'Escape') zar();
      if (e.key === 'ArrowLeft') mutat(aktiv - 1);
      if (e.key === 'ArrowRight') mutat(aktiv + 1);
      if (e.key === 'Tab') {
        var f = $$('button', nagy), a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
      }
    });
    var tx = null;
    nagy.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    nagy.addEventListener('touchend', function (e) { if (tx === null) return; var d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) mutat(aktiv + (d < 0 ? 1 : -1)); tx = null; });
  }

  /* ---------- Mozgás (Motion) ---------- */
  if (!canAnim) return;

  // 1) Betöltés: a hős szövege lépcsőzetesen, a fotó a névjegy ferde vágása mentén nyílik ki.
  var hosElemek = $$('[data-hos]');
  if (hosElemek.length) M.animate(hosElemek, { opacity: [0, 1], y: [16, 0] }, { duration: 0.6, delay: M.stagger(0.08, { startDelay: 0.1 }), ease: ease });
  var fig = $('.hos__kep figure');
  if (fig) {
    var cel = mobil.matches ? 'polygon(0% 10%, 100% 0%, 100% 100%, 0% 100%)' : 'polygon(16% 0%, 100% 0%, 100% 100%, 0% 100%)';
    M.animate(fig, { clipPath: cel }, { duration: 1.0, delay: 0.2, ease: ease }).then(function () { fig.style.clipPath = ''; });
  }
  var hs = $$('.lapfej .savok span');
  if (hs.length) M.animate(hs, { x: [-60, 0], opacity: [0, 1] }, { duration: 0.7, delay: M.stagger(0.1, { startDelay: 0.55 }), ease: ease });

  // 2) Görgetés: a futófelület-szalag „gördül” – a minta a görgetéssel együtt halad.
  var futo = $('#futo');
  if (futo && M.scroll) M.scroll(function (p) { futo.style.backgroundPositionX = (-p * 1400).toFixed(1) + 'px'; });

  // 3) Szekciók: belépéskor finom felúszás, egyszer.
  M.inView('[data-rv]', function (a) {
    var el = a && a.target ? a.target : a;
    var testverek = $$('[data-rv]', el.parentNode).filter(function (x) { return x.style.opacity !== '1'; });
    var i = Math.max(0, testverek.indexOf(el));
    M.animate(el, { opacity: [0, 1], y: [18, 0] }, { duration: 0.6, delay: Math.min(i, 5) * 0.06, ease: ease }).then(function () { el.style.transform = ''; });
    el.style.opacity = '1';
  }, { amount: 0.15, margin: '0px 0px -6% 0px' });

  // 4) Termékfotók: visszafogott parallaxis a kereten belül (csak asztali nézetben).
  if (!mobil.matches && M.scroll) {
    $$('[data-parallax]').forEach(function (img) {
      M.scroll(M.animate(img, { y: ['-6%', '0%'] }, { ease: 'linear' }), { target: img.parentNode, offset: ['start end', 'end start'] });
    });
  }
})();
