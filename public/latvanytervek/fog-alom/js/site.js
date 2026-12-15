/* Fog-alom – alapműködés (Motion nélkül is teljes): menü, fülek, jelölések, Munkáim, mobilsáv. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;

  /* Fejléc árnyék görgetéskor */
  var hdr = d.getElementById('hdr');
  function onScroll() { hdr.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* Mobilmenü */
  var gomb = d.getElementById('menuGomb'), nav = d.getElementById('nav');
  function zar() { nav.classList.remove('is-open'); gomb.setAttribute('aria-expanded', 'false'); }
  gomb.addEventListener('click', function () {
    var nyit = !nav.classList.contains('is-open');
    nav.classList.toggle('is-open', nyit); gomb.setAttribute('aria-expanded', String(nyit));
  });
  nav.addEventListener('click', function (e) { if (e.target.closest('a')) zar(); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('is-open')) { zar(); gomb.focus(); } });

  /* Jelölések kapcsoló (ügyfél-egyeztetési címkék) */
  var jk = d.getElementById('jelKapcsolo');
  function jelAllapot() { if (!jk) return; var ki = root.classList.contains('jel-ki'); jk.setAttribute('aria-pressed', String(!ki)); jk.querySelector('span').textContent = ki ? 'ki' : 'be'; }
  if (jk) jk.addEventListener('click', function () {
    root.classList.toggle('jel-ki');
    try { localStorage.setItem('fa-jel', root.classList.contains('jel-ki') ? 'ki' : 'be'); } catch (e) {}
    jelAllapot();
  });
  jelAllapot();

  /* Fogpótlások – akadálymentes fülrendszer, körbe lapozással:
     nyilak (←/→), billentyűzet, és mobilon a rajzon való húzás; az utolsó után az első jön, és fordítva. */
  var tabs = Array.prototype.slice.call(d.querySelectorAll('[role=tab]'));
  var lista = d.getElementById('potlasLista');
  function aktiv() { for (var i = 0; i < tabs.length; i++) if (tabs[i].getAttribute('aria-selected') === 'true') return i; return 0; }
  function kozepre(t) {
    if (!lista || lista.scrollWidth <= lista.clientWidth + 1) return;
    var cel = t.offsetLeft - (lista.clientWidth - t.offsetWidth) / 2;
    lista.scrollTo({ left: Math.max(0, cel), behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }
  function valaszt(t, fokusz) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', String(on)); x.tabIndex = on ? 0 : -1;
      d.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    if (fokusz) t.focus({ preventScroll: true });
    kozepre(t);
    d.dispatchEvent(new CustomEvent('fa:panel', { detail: d.getElementById(t.getAttribute('aria-controls')) }));
  }
  function lep(irany, fokusz) { var n = tabs.length; valaszt(tabs[(aktiv() + irany + n) % n], fokusz); }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { valaszt(t, false); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); lep(1, true); }
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); lep(-1, true); }
      else if (e.key === 'Home') { e.preventDefault(); valaszt(tabs[0], true); }
      else if (e.key === 'End') { e.preventDefault(); valaszt(tabs[tabs.length - 1], true); }
    });
  });
  var elozo = d.getElementById('lapozElozo'), kov = d.getElementById('lapozKov');
  if (elozo) elozo.addEventListener('click', function () { lep(-1, false); });
  if (kov) kov.addEventListener('click', function () { lep(1, false); });
  /* Húzás a rajzon (érintés): vízszintes mozdulat → következő / előző, körbe */
  var panelek = d.querySelector('.potlas__panelek'), x0 = null, y0 = null;
  if (panelek) {
    panelek.addEventListener('touchstart', function (e) { var p = e.touches[0]; x0 = p.clientX; y0 = p.clientY; }, { passive: true });
    panelek.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var p = e.changedTouches[0], dx = p.clientX - x0, dy = p.clientY - y0; x0 = null;
      if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.4) lep(dx < 0 ? 1 : -1, false);
    }, { passive: true });
  }

  /* Aktív menüpont görgetés szerint */
  var linkek = Array.prototype.slice.call(d.querySelectorAll('.nav ul a'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        linkek.forEach(function (a) { a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    ['top', 'rolam', 'fogpotlasok', 'teleszkopos', 'munkamodszer', 'munkaim', 'kapcsolat'].forEach(function (id) { var s = d.getElementById(id); if (s) io.observe(s); });

    /* Mobil gyorssáv: a nyitókép után jelenik meg, a kapcsolat szekciónál eltűnik (nem takar CTA-t) */
    var sav = d.getElementById('mobilsav'), heroLatszik = true, kapcsLatszik = false;
    function savFrissit() { sav.classList.toggle('is-on', !heroLatszik && !kapcsLatszik); }
    new IntersectionObserver(function (es) { heroLatszik = es[0].isIntersecting; savFrissit(); }).observe(d.querySelector('.hero__cta'));
    new IntersectionObserver(function (es) { kapcsLatszik = es[0].isIntersecting; savFrissit(); }, { rootMargin: '0px 0px -10% 0px' }).observe(d.querySelector('.kapcs__gombok'));
  }

  /* Munkáim – a főoldalon és a menüben NINCS. Csak akkor épül fel (szekció + menüpont),
     ha js/config.js: MUNKAIM_LATHATO = true ÉS van legalább egy jóváhagyott munka. */
  var cfg = window.FOGALOM || {};
  var munkak = (cfg.MUNKAK || []).filter(function (m) { return m && m.cim && m.kepek && m.kepek.length; });
  if (cfg.MUNKAIM_LATHATO && munkak.length) {
    var sec = d.createElement('section'); sec.className = 'munkaim'; sec.id = 'munkaim'; sec.setAttribute('aria-labelledby', 'munkaim-cim');
    sec.innerHTML = '<div class="wrap"><div class="fej"><p class="cimke">Munkáim</p><h2 id="munkaim-cim">Elkészült munkák a laborból.</h2>' +
      '<p class="fej__lead">Saját munkáimról készült fotók, a fogorvos partner hozzájárulásával, a páciens azonosítása nélkül.</p></div><div class="munkaim__lista"></div></div>';
    var lista = sec.querySelector('.munkaim__lista');
    munkak.forEach(function (m) {
      var el = d.createElement('article'); el.className = 'munka';
      var fig = d.createElement('figure');
      var fo = d.createElement('div'); fo.className = 'munka__fo';
      var img = d.createElement('img'); img.loading = 'lazy'; img.decoding = 'async';
      img.src = m.kepek[0].src; img.alt = m.kepek[0].alt || m.cim; fo.appendChild(img); fig.appendChild(fo);
      if (m.kepek.length > 1) {
        var kis = d.createElement('div'); kis.className = 'munka__kis';
        m.kepek.forEach(function (k, j) {
          var b = d.createElement('button'); b.type = 'button'; b.setAttribute('aria-pressed', String(j === 0));
          b.setAttribute('aria-label', (j + 1) + '. kép: ' + (k.alt || m.cim));
          var ti = d.createElement('img'); ti.src = k.src; ti.alt = ''; ti.loading = 'lazy'; b.appendChild(ti);
          b.addEventListener('click', function () {
            img.src = k.src; img.alt = k.alt || m.cim;
            Array.prototype.forEach.call(kis.children, function (x) { x.setAttribute('aria-pressed', String(x === b)); });
          });
          kis.appendChild(b);
        });
        fig.appendChild(kis);
      }
      var h = d.createElement('h3'); h.textContent = m.cim;
      var p = d.createElement('p'); p.textContent = m.leiras || '';
      el.appendChild(fig); el.appendChild(h); el.appendChild(p); lista.appendChild(el);
    });
    var hely = d.getElementById('munkaimHely'); hely.parentNode.insertBefore(sec, hely);
    var li = d.createElement('li'); li.innerHTML = '<a href="#munkaim">Munkáim</a>';
    d.getElementById('navLista').appendChild(li);
  }
})();
