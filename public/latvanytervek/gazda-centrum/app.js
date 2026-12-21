(() => {
  const io = 'IntersectionObserver' in window ? new IntersectionObserver((es) => {
    es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('lat'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' }) : null;
  document.querySelectorAll('.be').forEach((el, i) => {
    el.style.transitionDelay = (i % 6) * 60 + 'ms';
    io ? io.observe(el) : el.classList.add('lat');
  });

  const adat = {
    krause: { cim: 'Krause – létrák és állványok', szoveg: 'Német létra- és állványgyártó. Háztartási és ipari létrák, állványok, dobogók.', lista: ['Létrák', 'Állványok', 'Dobogók', 'Bolti kínálat: egyeztetendő'], link: 'https://www.krause-systems.hu/' },
    hecht: { cim: 'Hecht – kerti gépek és eszközök', szoveg: 'Kerti gépek és eszközök. A teljes termékkör a gyártó oldalán is megnézhető.', lista: ['Kerti gépek', 'Bolti kínálat: egyeztetendő'], link: 'https://www.hecht.hu/' },
    gorilla: { cim: 'Gorilla – ragasztók', szoveg: 'Erős ragasztók javításhoz és barkácsoláshoz.', lista: ['Ragasztók', 'Bolti kínálat: egyeztetendő'], link: 'https://www.gorillaglue.com/' }
  };
  const fiok = document.getElementById('fiok');
  const gombok = document.querySelectorAll('.markagomb[data-marka]');
  gombok.forEach((g) => g.addEventListener('click', () => {
    const nyitva = g.getAttribute('aria-expanded') === 'true';
    gombok.forEach((x) => x.setAttribute('aria-expanded', 'false'));
    if (nyitva) { fiok.hidden = true; return; }
    const a = adat[g.dataset.marka];
    document.getElementById('fiok-cim').textContent = a.cim;
    document.getElementById('fiok-szoveg').textContent = a.szoveg;
    document.getElementById('fiok-lista').innerHTML = a.lista.map((t) => '<li>' + t + '</li>').join('');
    document.getElementById('fiok-link').href = a.link;
    g.setAttribute('aria-expanded', 'true');
    fiok.hidden = false;
  }));
})();
