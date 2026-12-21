(() => {
  /* Barkács / Kert fülek */
  const fulek = [...document.querySelectorAll('.fulek [role=tab]')];
  const valt = (nev, fokusz) => {
    fulek.forEach((f) => {
      const ez = f.dataset.ful === nev;
      f.setAttribute('aria-selected', ez);
      f.tabIndex = ez ? 0 : -1;
      document.getElementById(f.getAttribute('aria-controls')).hidden = !ez;
      if (ez && fokusz) f.focus();
    });
  };
  fulek.forEach((f, i) => {
    f.addEventListener('click', () => valt(f.dataset.ful));
    f.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const k = fulek[(i + (e.key === 'ArrowRight' ? 1 : fulek.length - 1)) % fulek.length];
      valt(k.dataset.ful, true);
    });
  });
  document.querySelectorAll('a[data-ful]').forEach((a) => a.addEventListener('click', () => valt(a.dataset.ful)));

  /* Márkák: logóra kattintva a márka termékei */
  const KR = 'https://www.krause-systems.hu/detail/product/';
  const GO = 'https://uk.gorillaglue.com/products/';
  const adat = {
    krause: {
      cim: 'Krause – létrák, fellépők, dobogók',
      szoveg: 'Német létra- és állványgyártó. Három termékcsaládja: CORDA (alkalmi, otthoni használat), MONTO (rendszeres használat), STABILO (profi ipari és szakipari munka).',
      megj: 'Gyártói fotók a krause-systems.hu-ról. Hogy ezekből mi van a boltban: Tibor listája alapján.',
      link: 'https://www.krause-systems.hu/termekek/termekcsaladok.html',
      termekek: [
        ['krause-dopplo', 'Dopplo állólétra', 'Könnyű, mindkét oldalon járható alumínium létra.', KR + '5514-dopplo-lepcsofokos-ket-oldalon-jarhato-letra-2x3-lepcsofok.html'],
        ['krause-tribilo', 'Tribilo sokcélú létra', 'Háromrészes: támasztó-, toló- és állólétra egyben.', KR + '5203-tribilo-letrafokos-sokcelu-letra-3x9-letrafok.html'],
        ['krause-dubilo', 'Dubilo többcélú létra', 'Kétrészes: álló-, támasztó- és tolólétraként is.', KR + '5210-dubilo-letrafokos-toebbcelu-letra-2x9-letrafok.html'],
        ['krause-vario', 'Vario kompakt dobogó', 'Kis alapterületű dobogó szűk helyre, polcok közé.', KR + '5284-vario-kompakt-dobogo-750-5-lepcsofok.html']
      ]
    },
    gorilla: {
      cim: 'Gorilla – ragasztók és szalagok',
      szoveg: 'Amerikai ragasztó- és szalagmárka: erős, sokoldalú termékek otthoni javításhoz és barkácsoláshoz.',
      megj: 'Gyártói fotók a gorillaglue.com-ról. Hogy ezekből mi van a boltban: Tibor listája alapján.',
      link: 'https://uk.gorillaglue.com/product-categories/glues-adhesives',
      termekek: [
        ['gorilla-glue-original', 'Gorilla Glue Original', 'Nagyon erős, sokoldalú ragasztó a nehéz munkákhoz.', GO + 'gorilla-glue-original'],
        ['gorilla-super-glue', 'Gorilla Super Glue', 'Gyorsan kötő pillanatragasztó a napi javításokhoz.', GO + 'gorilla-super-glue'],
        ['gorilla-tape', 'Gorilla Tape', 'Dupla vastag, időjárásálló javítószalag, kint és bent.', GO + 'gorilla-tape-black'],
        ['gorilla-wood-glue', 'Gorilla Wood Glue', 'Vízálló faragasztó asztalos- és barkácsmunkához.', GO + 'wood-glue']
      ]
    },
    hecht: {
      cim: 'Hecht – kerti gépek és eszközök',
      szoveg: 'Cseh kertigép-márka (HECHT MOTORS, 1994 óta). A teljes kínálat – a katalógussal együtt – a hecht.hu-n lapozható.',
      megj: 'A rajzolt helyekre a Hecht hivatalos logója és gyártói fotói kerülnek. Hogy ezekből mi van a boltban: Tibor listája alapján.',
      link: 'https://www.hecht.hu/',
      termekek: [
        [null, 'Fűnyírók', 'Benzines, elektromos és akkus fűnyírók.', 'https://www.hecht.hu/', 'funyiro'],
        [null, 'Fűkaszák, szegélynyírók', 'A kert széléhez és a magas fűhöz.', 'https://www.hecht.hu/', 'fukasza'],
        [null, 'Láncfűrészek', 'Fa vágásához, gallyazáshoz.', 'https://www.hecht.hu/', 'lancfuresz'],
        [null, 'Kerti traktorok', 'Nagyobb füves területekhez.', 'https://www.hecht.hu/', 'traktor']
      ]
    }
  };
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const IKON = {
    funyiro: '<path d="M8 40h34l6-12H18z"/><circle cx="16" cy="48" r="5"/><circle cx="40" cy="48" r="5"/><path d="M18 28 10 12h-4"/>',
    fukasza: '<path d="M14 8l30 34M44 42l8 10-16 2"/><path d="M22 18l6-4M30 27l6-4"/>',
    lancfuresz: '<rect x="6" y="24" width="20" height="16" rx="3"/><path d="M26 28h30a4 4 0 0 1 0 8H26"/><path d="M10 24v-6h12v6"/>',
    traktor: '<path d="M10 40V28h18l4-10h12v22"/><circle cx="18" cy="46" r="8"/><circle cx="46" cy="48" r="6"/><path d="M28 28h16"/>'
  };
  const rajz = (ikon) => '<div class="tkep rajz kertes"><svg viewBox="0 0 64 64" aria-hidden="true">' + IKON[ikon] + '</svg><span>gyártói fotó</span></div>';
  const logok = [...document.querySelectorAll('.markasor [role=tab]')];
  const fiok = document.getElementById('fiok');
  const mutat = (nev, fokusz) => {
    const a = adat[nev];
    logok.forEach((l) => {
      const ez = l.dataset.marka === nev;
      l.setAttribute('aria-selected', ez); l.tabIndex = ez ? 0 : -1;
      if (ez) { fiok.setAttribute('aria-labelledby', l.id); if (fokusz) l.focus(); }
    });
    document.getElementById('fiok-cim').textContent = a.cim;
    document.getElementById('fiok-szoveg').textContent = a.szoveg;
    document.getElementById('fiok-megj').textContent = a.megj;
    document.getElementById('fiok-link').href = a.link;
    document.getElementById('fiok-termekek').innerHTML = a.termekek.map(([kep, nev2, le, url, ikon]) =>
      '<a class="termek" href="' + url + '" target="_blank" rel="noopener">' +
      (kep ? '<div class="tkep"><img src="img/' + kep + '.webp" alt="' + esc(nev2) + '" width="480" height="480" loading="lazy"></div>' : rajz(ikon)) +
      '<b>' + esc(nev2) + '</b><span>' + esc(le) + '</span><i>Részletek a gyártónál ↗</i></a>').join('');
  };
  logok.forEach((l, i) => {
    l.addEventListener('click', () => mutat(l.dataset.marka));
    l.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      const k = logok[(i + (e.key === 'ArrowRight' ? 1 : logok.length - 1)) % logok.length];
      mutat(k.dataset.marka, true);
    });
  });
  document.querySelectorAll('.markacimke').forEach((c) => c.addEventListener('click', () => {
    mutat(c.dataset.marka);
    document.getElementById('markak').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
  }));
  mutat('krause');
})();
