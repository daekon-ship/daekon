/* Dobi Tyre Dealer Kft. – látványterv V6.0 (DAEKON)
   Interakciók + Motion (motion.dev) animációk. Csökkentett mozgásnál vagy Motion nélkül minden azonnal látszik. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var M = window.Motion;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var canAnim = !!M && !reduce && doc.classList.contains('anim');
  if (!canAnim) doc.classList.remove('anim');
  var ease = [0.2, 0.7, 0.15, 1];
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var mobil = window.matchMedia('(max-width: 860px)');

  /* ---------- Fejléc + mobil hívássáv ---------- */
  var hdr = $('#fejlec'), mcta = $('#mcta'), lab = $('.lab');
  var celzona = $('#kapcsolat'), elso = $('.hos') || $('.lapfej');
  function onScroll() {
    hdr.classList.toggle('is-gorgetve', window.scrollY > 8);
    if (!mcta) return;
    var vh = window.innerHeight;
    var tul = elso ? elso.getBoundingClientRect().bottom < 0 : window.scrollY > 400;
    var k = celzona ? celzona.getBoundingClientRect() : null;
    var bent = k ? (k.top < vh * 0.75 && k.bottom > 0) : false;
    var labNal = lab && lab.getBoundingClientRect().top < vh - 20;
    var be = tul && !bent && !labNal;
    mcta.classList.toggle('is-be', be);
    mcta.setAttribute('aria-hidden', be ? 'false' : 'true');
    $$('a', mcta).forEach(function (a) { a.tabIndex = be ? 0 : -1; });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- Aktív menüpont ---------- */
  var navLinks = $$('.nav a[href^="#"]');
  if ('IntersectionObserver' in window && navLinks.length) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        navLinks.forEach(function (a) { a.classList.toggle('is-aktiv', a.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    $$('main section[id]').forEach(function (s) { io.observe(s); });
  }

  /* ---------- Termék-CTA → űrlap előválasztás ---------- */
  var kat = $('#f-kat');
  $$('a[data-kat]').forEach(function (a) {
    a.addEventListener('click', function () {
      if (kat) kat.value = a.getAttribute('data-kat');
      setTimeout(function () { var n = $('#f-nev'); if (n) n.focus({ preventScroll: true }); }, 700);
    });
  });

  /* ---------- Bemutató űrlap (nem küld adatot) ---------- */
  var urlap = $('#urlap');
  if (urlap) {
    urlap.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = true;
      function ell(id, hid, uz, felt) {
        var el = $(id), h = $(hid), j = felt(el.value.trim());
        el.setAttribute('aria-invalid', j ? 'false' : 'true');
        if (j) { el.removeAttribute('aria-describedby'); h.textContent = ''; }
        else { el.setAttribute('aria-describedby', hid.slice(1)); h.textContent = uz; if (ok) el.focus(); ok = false; }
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

  /* ---------- Képnagyító (Kínálat oldal) ---------- */
  var nagy = $('#nagyito'), nImg = $('#nagyito-img'), nCim = $('#nagyito-cim'), aktiv = 0, elozo = null;
  function kepek() { return $$('.kepgomb[data-nagy]'); }
  function mutat(i) {
    var l = kepek(); if (!l.length) return;
    aktiv = (i + l.length) % l.length;
    var b = l[aktiv], img = b.querySelector('img'), cap = b.parentNode.querySelector('figcaption');
    nImg.src = b.getAttribute('data-nagy'); nImg.alt = img.alt;
    var kat = cap && cap.querySelector('b') ? cap.querySelector('b').textContent : '';
    var cim = cap ? cap.textContent.replace(kat, '').trim() : img.alt;
    nCim.textContent = [kat, cim].filter(Boolean).join(' · ') + '  (' + (aktiv + 1) + '/' + l.length + ')';
    if (canAnim) M.animate(nImg, { opacity: [0, 1], scale: [0.97, 1] }, { duration: 0.3, ease: ease });
  }
  function nyit(i) { elozo = document.activeElement; nagy.hidden = false; document.body.style.overflow = 'hidden'; mutat(i); $('[data-zar]', nagy).focus(); }
  function zar() { nagy.hidden = true; document.body.style.overflow = ''; if (elozo) elozo.focus(); }
  if (nagy) {
    document.addEventListener('click', function (e) { var b = e.target.closest && e.target.closest('button[data-nagy]'); if (b) nyit(kepek().indexOf(b)); });
    $('[data-zar]', nagy).addEventListener('click', zar);
    $('[data-elozo]', nagy).addEventListener('click', function () { mutat(aktiv - 1); });
    $('[data-kovetkezo]', nagy).addEventListener('click', function () { mutat(aktiv + 1); });
    nagy.addEventListener('click', function (e) { if (e.target === nagy || e.target.classList.contains('nagyito__kep')) zar(); });
    document.addEventListener('keydown', function (e) {
      if (nagy.hidden) return;
      if (e.key === 'Escape') zar();
      if (e.key === 'ArrowLeft') mutat(aktiv - 1);
      if (e.key === 'ArrowRight') mutat(aktiv + 1);
      if (e.key === 'Tab') { var f = $$('button', nagy), a = f[0], z = f[f.length - 1];
        if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
        else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
    });
    var tx = null;
    nagy.addEventListener('touchstart', function (e) { tx = e.touches[0].clientX; }, { passive: true });
    nagy.addEventListener('touchend', function (e) { if (tx === null) return; var d = e.changedTouches[0].clientX - tx; if (Math.abs(d) > 50) mutat(aktiv + (d < 0 ? 1 : -1)); tx = null; });
  }

  /* ---------- Mozgás (Motion) ---------- */
  if (!canAnim) return;
  window.dobiKesz = true; // a fejléc-szkript csak ennek megléte esetén tartja meg a belépő animációkat

  // 1) Betöltés – a nyitóblokk szövege lépcsőzetesen, a fotó lassan beúszik, a névjegy ferde sávjai becsúsznak, végül a sötét szalag.
  var hos = $$('[data-hos]');
  if (hos.length) M.animate(hos, { opacity: [0, 1], y: [16, 0] }, { duration: 0.6, delay: M.stagger(0.08, { startDelay: 0.05 }), ease: ease });
  var hImg = $('.hos__kep img');
  if (hImg) M.animate(hImg, { opacity: [0, 1], scale: [1.06, 1] }, { duration: 1.1, delay: 0.1, ease: ease });
  var sav = $$('.savok span');
  if (sav.length) M.animate(sav, { x: ['-110%', '0%'] }, { duration: 0.8, delay: M.stagger(0.1, { startDelay: 0.45 }), ease: ease });
  var ix = $$('[data-ix]');
  if (ix.length) M.animate(ix, { opacity: [0, 1], y: [10, 0] }, { duration: 0.5, delay: M.stagger(0.06, { startDelay: 0.6 }), ease: ease });

  // 2) Belépés görgetéskor – szöveg felúszik, képek balról jobbra „lehúzódnak”, egyszer.
  M.inView('[data-rv]', function (a) {
    var el = a && a.target ? a.target : a;
    var sorrend = $$('[data-rv]', el.parentNode).indexOf(el);
    M.animate(el, { opacity: [0, 1], y: [16, 0] }, { duration: 0.6, delay: Math.max(0, Math.min(sorrend, 5)) * 0.06, ease: ease }).then(function () { el.style.transform = ''; });
  }, { amount: 0.15 });
  M.inView('[data-rv-kep]', function (a) {
    var el = a && a.target ? a.target : a;
    M.animate(el, { opacity: [0, 1], y: [12, 0] }, { duration: 0.7, ease: ease }).then(function () { el.style.transform = ''; });
  }, { amount: 0.12 });

  // 3) Műszaki rajzok – a vonalak „megrajzolódnak”, amikor a rajz a képbe ér.
  M.inView('[data-rajz]', function (a) {
    var svg = a && a.target ? a.target : a;
    $$('path, circle', svg).forEach(function (p, i) {
      var h = p.getTotalLength ? p.getTotalLength() : 0; if (!h) return;
      p.style.strokeDasharray = h; p.style.strokeDashoffset = h;
      M.animate(p, { strokeDashoffset: [h, 0] }, { duration: 1.1, delay: i * 0.05, ease: ease }).then(function () { p.style.strokeDasharray = ''; p.style.strokeDashoffset = ''; });
    });
  }, { amount: 0.3 });

})();
