/* G-Factor látványterv – alapműködés (Motion nélkül is teljes). Nincs süti, nincs hálózati kérés. */
(function () {
  'use strict';
  var C = window.GF_CONFIG || { demoMode: true, contact: {}, services: [], faq: {}, about: {} };
  var demo = !!C.demoMode;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Konfiguráció → oldal ---------- */
  if (!demo) { var strip = $('.demo-strip'); if (strip) strip.hidden = true; }

  // Elérhetőségek: csak az ügyfél által jóváhagyott adat jelenik meg (a jóváhagyásra várók rejtve maradnak)
  ['email'].forEach(function (key) {
    var item = C.contact && C.contact[key];
    var row = $('[data-contact="' + key + '"]');
    if (!row || !item || !item.approved) return;
    var a = document.createElement('a'); a.href = 'mailto:' + item.value; a.textContent = item.value;
    $('dd', row).appendChild(a); row.hidden = false;
  });

  // Bemutatkozó szöveg (ügyfél saját szövege, jóváhagyás után)
  var A = C.about || {};
  if (A.intro) { $('#bem-szoveg').innerHTML = ''; A.intro.split(/\n\s*\n/).forEach(function (t) { var pp = document.createElement('p'); pp.textContent = t; $('#bem-szoveg').appendChild(pp); }); }

  // Könyvelőváltás: szezonális (évváltás) ↔ általános változat
  var S = (C.switchSeason && C.switchTexts && C.switchTexts[C.switchSeason]) || null;
  if (S) { $('[data-season-label]').textContent = S.label; $('[data-season-title]').textContent = S.title; }

  /* ---------- Fejléc ---------- */
  var hdr = $('#hdr');
  var onScroll = function () { hdr.classList.toggle('is-scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- Mobilmenü ---------- */
  var btn = $('.menu-btn'), panel = $('#mnav'), main = $('#tartalom'), ftr = $('.ftr');
  var lastFocus = null;
  function focusables() { return $$('a[href], button:not([disabled])', panel).concat([btn]); }
  function openMenu() {
    lastFocus = document.activeElement;
    panel.hidden = false;
    requestAnimationFrame(function () { panel.classList.add('is-open'); });
    btn.setAttribute('aria-expanded', 'true'); btn.setAttribute('aria-label', 'Menü bezárása');
    document.documentElement.classList.add('menu-open');
    [main, ftr].forEach(function (el) { el.setAttribute('inert', ''); });
    var first = $('a', panel); if (first) first.focus();
  }
  function closeMenu(restore) {
    panel.classList.remove('is-open');
    btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-label', 'Menü megnyitása');
    document.documentElement.classList.remove('menu-open');
    [main, ftr].forEach(function (el) { el.removeAttribute('inert'); });
    setTimeout(function () { if (btn.getAttribute('aria-expanded') === 'false') panel.hidden = true; }, 260);
    if (restore !== false) (lastFocus && lastFocus.focus ? lastFocus : btn).focus();
  }
  btn.addEventListener('click', function () { btn.getAttribute('aria-expanded') === 'true' ? closeMenu() : openMenu(); });
  panel.addEventListener('click', function (e) { if (e.target.closest('a')) closeMenu(false); });
  document.addEventListener('keydown', function (e) {
    if (btn.getAttribute('aria-expanded') !== 'true') return;
    if (e.key === 'Escape') { e.preventDefault(); closeMenu(); return; }
    if (e.key === 'Tab') {
      var f = focusables(), i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
    }
  });
  window.matchMedia('(min-width: 1024px)').addEventListener('change', function (m) { if (m.matches && btn.getAttribute('aria-expanded') === 'true') closeMenu(false); });

  /* ---------- Érdeklődési téma előválasztása a CTA-gombokból ----------
     - data-tema="…" gomb: beállítja a témát (a már kitöltött mezők megmaradnak)
     - általános „Kapcsolatfelvétel” link: csak az automatikusan beállított témát törli,
       a látogató saját választását nem írja felül */
  var tema = $('#f-tema');
  function clearErr(id, errId) { var el = document.getElementById(id), er = document.getElementById(errId); if (el) el.removeAttribute('aria-invalid'); if (er) er.hidden = true; }
  if (tema) {
    tema.addEventListener('change', function () { tema.dataset.auto = '0'; });
    $$('a[href="#kapcsolat"]').forEach(function (a) {
      a.addEventListener('click', function () {
        var t = a.getAttribute('data-tema');
        if (t) { tema.value = t; tema.dataset.auto = '1'; clearErr('f-tema', 'e-tema'); }
        else if (tema.dataset.auto === '1') { tema.value = ''; tema.dataset.auto = '0'; }
      });
    });
  }

  /* ---------- Aktív navigációs pont ---------- */
  var navLinks = $$('.nav__list a');
  var secs = navLinks.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
  function markActive() {
    var y = window.scrollY + (hdr.offsetHeight || 80) + 120, cur = 0, best = -1;
    secs.forEach(function (sec, i) { if (sec && sec.offsetTop <= y && sec.offsetTop > best) { best = sec.offsetTop; cur = i; } });
    if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4) cur = -1;
    navLinks.forEach(function (a, i) { if (i === cur) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
  }
  window.addEventListener('scroll', markActive, { passive: true }); markActive();

  /* ---------- Mobil hívósáv: a nyitókép után jelenik meg, a kapcsolatnál és a láblécnél elrejtőzik ---------- */
  var bar = $('#callbar');
  if (bar) {
    bar.hidden = false;
    var heroEl = $('.hero'), kap = $('#kapcsolat'), foot = $('.ftr');
    function inView(el) { var r = el.getBoundingClientRect(); return r.top < window.innerHeight && r.bottom > 0; }
    function barUpdate() {
      var past = heroEl.getBoundingClientRect().bottom < 0;
      bar.classList.toggle('is-on', past && !inView(kap) && !inView(foot));
    }
    window.addEventListener('scroll', barUpdate, { passive: true }); window.addEventListener('resize', barUpdate); barUpdate();
  }

  /* ---------- Harmonika (GYIK) ---------- */
  $$('.acc__btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var open = b.getAttribute('aria-expanded') === 'true';
      b.setAttribute('aria-expanded', String(!open));
      b.closest('.acc__item').classList.toggle('is-open', !open);
    });
  });

  /* ---------- Bemutató űrlap: ellenőrzés, adatküldés nélkül ---------- */
  var form = $('#urlap');
  if (form) {
    var rules = [
      ['f-nev', 'e-nev', function (v) { return v.trim().length > 1; }],
      ['f-email', 'e-email', function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); }],
      ['f-tel', 'e-tel', function (v) { v = v.trim(); return v === '' || /^\+?[\d\s()\/-]{8,20}$/.test(v); }],
      ['f-forma', 'e-forma', function (v) { return v !== ''; }],
      ['f-tema', 'e-tema', function (v) { return v !== ''; }],
      ['f-uzenet', 'e-uzenet', function (v) { return v.trim().length > 4; }],
      ['f-adat', 'e-adat', function (_, el) { return el.checked; }]
    ];
    function check(r, show) {
      var el = document.getElementById(r[0]), er = document.getElementById(r[1]);
      var ok = r[2](el.value, el);
      if (show) { er.hidden = ok; el.setAttribute('aria-invalid', String(!ok)); }
      return ok;
    }
    rules.forEach(function (r) {
      var el = document.getElementById(r[0]);
      // a mező elhagyásakor csak az első küldési próbálkozás után ellenőrzünk: így a megjelenő hibaüzenet
      // nem tolja el a „Küldés” gombot éppen kattintás közben
      el.addEventListener(el.type === 'checkbox' || el.tagName === 'SELECT' ? 'change' : 'blur', function () { if (form.dataset.tried === '1') check(r, true); });
      // javítás közben a hibaüzenet azonnal eltűnik, amint a mező helyes
      el.addEventListener('input', function () { if (el.getAttribute('aria-invalid') === 'true' && r[2](el.value, el)) check(r, true); });
    });
    var busy = false, submitBtn = $('.form__submit', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault(); // bemutató: semmi nem hagyja el a böngészőt
      if (busy) return;   // kettős gombnyomás: a második kattintás nem indít újabb „küldést”
      form.dataset.tried = '1';
      var firstBad = null;
      rules.forEach(function (r) { if (!check(r, true) && !firstBad) firstBad = document.getElementById(r[0]); });
      var st = $('#urlap-allapot');
      if (firstBad) { st.className = 'form__status is-error'; st.textContent = 'Kérjük, ellenőrizze a megjelölt mezőket.'; firstBad.focus(); return; }
      busy = true; submitBtn.setAttribute('aria-disabled', 'true');
      st.className = 'form__status is-ok';
      st.textContent = 'Sikeres próba – ez csak bemutató: üzenet nem lett elküldve, és semmilyen adat nem került tárolásra. Az éles oldalon itt jelenik majd meg a visszaigazolás.';
      form.reset(); form.dataset.tried = '0'; if (tema) tema.dataset.auto = '0';
      rules.forEach(function (r) { document.getElementById(r[0]).removeAttribute('aria-invalid'); });
      setTimeout(function () { busy = false; submitBtn.removeAttribute('aria-disabled'); }, 1500);
    });
  }
})();
