/* Dobi Tyre Dealer Kft. – látványterv V2.0 (DAEKON)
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
  var mobil = window.matchMedia('(max-width: 1000px)');

  /* ---------- Fejléc + mobil hívássáv ---------- */
  var hdr = $('#fejlec'), mcta = $('#mcta'), fiok = $('#fiok'), lab = $('.lab');
  var celzona = $('#kapcsolat'), elso = $('.hos') || $('.lapfej'), hosLogo = $('#hos-logo');
  function onScroll() {
    hdr.classList.toggle('is-gorgetve', window.scrollY > 8);
    if (hosLogo) hdr.classList.toggle('logo-be', hosLogo.getBoundingClientRect().bottom < hdr.getBoundingClientRect().bottom + 8);
    if (!mcta) return;
    var vh = window.innerHeight;
    var tul = elso ? elso.getBoundingClientRect().bottom < 0 : window.scrollY > 400;
    var k = celzona ? celzona.getBoundingClientRect() : null;
    var bent = k ? (k.top < vh * 0.75 && k.bottom > 0) : false;
    var labNal = lab && lab.getBoundingClientRect().top < vh - 20;
    var be = tul && !bent && !labNal && (!fiok || fiok.hidden);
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
    if (nyit && canAnim) M.animate($$('.fiok__lista li, .fiok__alja', fiok), { opacity: [0, 1], x: [-16, 0] }, { duration: 0.35, delay: M.stagger(0.04), ease: ease });
    onScroll();
  }
  if (mg && fiok) {
    mg.addEventListener('click', function () { menu(fiok.hidden); });
    $$('a', fiok).forEach(function (a) { a.addEventListener('click', function () { menu(false); }); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !fiok.hidden) { menu(false); mg.focus(); } });
    if (mobil.addEventListener) mobil.addEventListener('change', function (e) { if (!e.matches && !fiok.hidden) menu(false); });
  }

  /* ---------- Aktív menüpont ---------- */
  var navLinks = $$('.nav a[href^="#"], .ugrosav a[href^="#"]');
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

  /* ---------- Galéria: szűrők + nagyító ---------- */
  var gal = $('[data-galeria]');
  $$('.szuro').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-szuro');
      $$('.szuro').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      $$('.g', gal).forEach(function (g) {
        var lat = k === 'mind' || g.getAttribute('data-kat') === k;
        g.hidden = !lat;
        if (lat && canAnim) M.animate(g, { opacity: [0, 1] }, { duration: 0.35, ease: ease });
      });
    });
  });
  var nagy = $('#nagyito'), nImg = $('#nagyito-img'), nCim = $('#nagyito-cim'), aktiv = 0, elozo = null;
  function kepek() { return $$('.g:not([hidden]) button[data-nagy]', gal || document); }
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

  // 1) Betöltés – a hős szövege lépcsőzetesen; a fotó a névjegy ferde vágása mentén nyílik; utána a termékindex.
  var hos = $$('[data-hos]');
  if (hos.length) M.animate(hos, { opacity: [0, 1], y: [18, 0] }, { duration: 0.6, delay: M.stagger(0.07, { startDelay: 0.05 }), ease: ease });
  var fig = $('.hos__kep figure');
  if (fig) {
    var cel = mobil.matches ? 'polygon(0% 0%, 100% 0%, 100% 100%, 0% 100%)' : 'polygon(10% 0%, 100% 0%, 100% 100%, 0% 100%)';
    M.animate(fig, { clipPath: cel }, { duration: 1.0, delay: 0.15, ease: ease }).then(function () { fig.style.clipPath = ''; });
  }
  var sav = $$('.savok span');
  if (sav.length) M.animate(sav, { x: [-80, 0], opacity: [0, 1] }, { duration: 0.7, delay: M.stagger(0.08, { startDelay: 0.6 }), ease: ease });
  var ht = $('[data-hos-termek]');
  if (ht) {
    M.animate(ht, { opacity: [0, 1], y: [28, 0], scale: [0.97, 1] }, { duration: 1.2, delay: 0.25, ease: ease });
    var htImg = ht.querySelector('img');
    if (htImg && M.scroll && !mobil.matches) M.scroll(M.animate(htImg, { rotate: [0, -3], y: [0, 40] }, { ease: 'linear' }), { target: ht.closest('section'), offset: ['start start', 'end start'] });
  }
  var ix = $$('[data-ix]');
  if (ix.length) M.animate(ix, { opacity: [0, 1], y: [14, 0] }, { duration: 0.5, delay: M.stagger(0.08, { startDelay: 0.45 }), ease: ease });

  // 2) Belépés görgetéskor – szöveg felúszik, képek balról jobbra „lehúzódnak”, egyszer.
  M.inView('[data-rv]', function (a) {
    var el = a && a.target ? a.target : a;
    var sorrend = $$('[data-rv]', el.parentNode).indexOf(el);
    M.animate(el, { opacity: [0, 1], y: [16, 0] }, { duration: 0.6, delay: Math.max(0, Math.min(sorrend, 5)) * 0.06, ease: ease }).then(function () { el.style.transform = ''; });
  }, { amount: 0.15 });
  M.inView('[data-rv-kep]', function (a) {
    var el = a && a.target ? a.target : a;
    M.animate(el, { opacity: [0, 1], y: [24, 0] }, { duration: 1.0, ease: ease }).then(function () { el.style.transform = ''; }); var im = el.querySelector('img'); if (im) M.animate(im, { scale: [1.06, 1] }, { duration: 1.4, ease: ease });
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

  // 4) Görgetés – a gumifotó visszafogott parallaxisa (asztali), és az ajánlatkérés lépéssávja kitöltődik.
  if (M.scroll) {
    if (!mobil.matches) $$('[data-parallax]').forEach(function (img) {
      img.style.height = '112%'; img.style.top = '-6%';
      M.scroll(M.animate(img, { y: ['-4%', '4%'] }, { ease: 'linear' }), { target: img.parentNode, offset: ['start end', 'end start'] });
    });
    var lep = $('#lepesek');
    if (lep) M.scroll(function (p) { lep.style.setProperty('--halad', Math.min(1, Math.max(0.04, p * 1.6)).toFixed(3)); }, { target: lep, offset: ['start end', 'end center'] });
  }
})();
