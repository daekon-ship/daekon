/* G-Factor látványterv – alapműködés (Motion nélkül is teljes). Nincs süti, nincs hálózati kérés. */
(function () {
  'use strict';
  var C = window.GF_CONFIG || { demoMode: true, contact: {}, services: [], faq: {}, about: {} };
  var demo = !!C.demoMode;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- Konfiguráció → oldal ---------- */
  // Csak bemutató módban látszó fejlesztői jelölések
  $$('[data-demo-only]').forEach(function (el) { el.hidden = !demo; });
  if (!demo) { var strip = $('.demo-strip'); if (strip) strip.hidden = true; }

  function visible(item) { return item && (item.approved || demo); }
  function pendingBadge(item, dark) {
    if (!item || item.approved) return null;
    var b = document.createElement('span');
    b.className = 'badge' + (dark ? ' badge--dark' : '');
    b.textContent = 'Megerősítésre vár';
    if (item.note) b.title = item.note;
    return b;
  }

  // Elérhetőségek
  ['email', 'phone', 'seat'].forEach(function (key) {
    var item = C.contact && C.contact[key];
    var row = $('[data-contact="' + key + '"]');
    if (!row || !visible(item)) return;
    var dd = $('dd', row);
    var node;
    if (key === 'email') { node = document.createElement('a'); node.href = 'mailto:' + item.value; node.textContent = item.value; }
    else if (key === 'phone') { node = document.createElement('a'); node.href = item.href; node.textContent = item.value; }
    else { node = document.createElement('span'); node.textContent = item.value; }
    dd.appendChild(node);
    var b = pendingBadge(item); if (b) dd.appendChild(b);
    row.hidden = false;
  });

  // Szolgáltatáskategóriák (jóváhagyásig nem igazoltak)
  var list = $('#szolg-lista');
  var shown = (C.services || []).filter(visible);
  if (list && shown.length) {
    shown.forEach(function (s, i) {
      var li = document.createElement('li');
      li.className = 'ledger__row' + (s.approved ? '' : ' is-pending');
      li.innerHTML = '<span class="ledger__no mono" aria-hidden="true"></span><div class="ledger__txt"><h4></h4><p></p></div>';
      $('.ledger__no', li).textContent = String(i + 1).padStart(2, '0');
      $('h4', li).textContent = s.title;
      $('p', li).textContent = s.text;
      if (!s.approved) {
        var st = document.createElement('span'); st.className = 'ledger__state'; st.textContent = 'Jóváhagyásra vár';
        li.appendChild(st);
      }
      list.appendChild(li);
    });
    $('#szolg-tovabbi').hidden = false;
    // ha minden jóvá van hagyva, a jelölő szöveg felesleges
    if (shown.every(function (s) { return s.approved; })) { var n = $('.ledger__note'); if (n) n.hidden = true; }
  }

  // GYIK: online együttműködés
  var fo = C.faq && C.faq.online;
  if (fo && visible(fo)) {
    var p = $('#gyik-online-valasz'); p.textContent = fo.answer;
    var b2 = pendingBadge(fo); if (b2) { p.appendChild(document.createTextNode(' ')); p.appendChild(b2); }
  }

  // Portré és bemutatkozás
  var A = C.about || {};
  if (A.portrait) {
    var fr = $('.portrait__frame');
    var pic = document.createElement('picture');
    if (A.portrait.avif) pic.innerHTML += '<source type="image/avif" srcset="' + A.portrait.avif + '">';
    if (A.portrait.webp) pic.innerHTML += '<source type="image/webp" srcset="' + A.portrait.webp + '">';
    var img = new Image(); img.src = A.portrait.jpg || A.portrait.webp; img.alt = A.portrait.alt || ''; img.width = 800; img.height = 1000; img.decoding = 'async'; img.loading = 'lazy';
    pic.appendChild(img); fr.innerHTML = ''; fr.appendChild(pic);
    var fc = $('#portre figcaption'); if (fc) fc.hidden = true;
  }
  if (A.intro) { $('#bem-szoveg').innerHTML = ''; A.intro.split(/\n\s*\n/).forEach(function (t) { var pp = document.createElement('p'); pp.textContent = t; $('#bem-szoveg').appendChild(pp); }); }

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
      ['f-forma', 'e-forma', function (v) { return v !== ''; }],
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
      el.addEventListener(el.type === 'checkbox' || el.tagName === 'SELECT' ? 'change' : 'blur', function () { if (el.getAttribute('aria-invalid') !== null || el.value) check(r, true); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault(); // bemutató: semmi nem hagyja el a böngészőt
      var firstBad = null;
      rules.forEach(function (r) { if (!check(r, true) && !firstBad) firstBad = document.getElementById(r[0]); });
      var st = $('#urlap-allapot');
      if (firstBad) { st.className = 'form__status is-error'; st.textContent = 'Kérjük, ellenőrizze a megjelölt mezőket.'; firstBad.focus(); return; }
      st.className = 'form__status is-ok';
      st.textContent = 'Bemutató üzemmód: az üzenet nem lett elküldve, és semmilyen adat nem került tárolásra. Élesben itt jelenik meg a visszaigazolás.';
      form.reset();
      rules.forEach(function (r) { document.getElementById(r[0]).removeAttribute('aria-invalid'); });
    });
  }
})();
