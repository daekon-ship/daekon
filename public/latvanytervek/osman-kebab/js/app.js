/* Osman Kebab – látványterv V1 · DAEKON
 * Bemutató rendelési folyamat: semmit nem küld el, személyes adatot nem kér és nem tárol.
 * A kosár csak a böngésző localStorage-ében él ('osman-kosar-v1'). */
(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const M = window.OSMAN_MENU, B = window.OSMAN_BUSINESS;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const ft = n => n.toLocaleString('hu-HU').replace(/ /g, ' ') + ' Ft';
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Rajzolt illusztrációk (fotóhelyek, amíg nincs ügyfélfotó) ---------- */
  const doner = (cx, top, h, wt, wb, n = 7) => {
    let s = '', gap = 3, bh = (h - gap * (n - 1)) / n;
    for (let i = 0; i < n; i++) {
      const y0 = top + i * (bh + gap), y1 = y0 + bh, a = wt + (wb - wt) * (i * (bh + gap)) / h, b = wt + (wb - wt) * (i * (bh + gap) + bh) / h;
      s += `<path class="${i % 2 ? 'cf' : 'f'}" d="M${cx - a / 2} ${y0} Q${cx} ${y0 + a * .14} ${cx + a / 2} ${y0} L${cx + b / 2} ${y1} Q${cx} ${y1 + b * .14} ${cx - b / 2} ${y1}Z"/>`;
    }
    return s + `<path d="M${cx} ${top - 18}V${top + h + 20}"/><circle class="f" cx="${cx}" cy="${top - 18}" r="2.4"/><ellipse cx="${cx}" cy="${top + h + 10}" rx="${wb * .8}" ry="${wb * .13}"/>`;
  };
  const tones = { pistachio: ['#7E8F45', '#A9B86A'], walnut: ['#8A5A34', '#B88457'], choco: ['#4A2C1E', '#7A4A33'] };
  const ILLU = {
    wrap: `<svg class="illu" viewBox="0 0 220 150" aria-hidden="true"><path d="M30 104 140 34c14-9 34 1 34 20 0 9-4 16-12 21L56 136c-14 8-32-2-32-18 0-6 2-11 6-14z"/><ellipse cx="160" cy="54" rx="18" ry="24" transform="rotate(-33 160 54)"/><path class="c" d="M160 40c-8 0-12 8-8 14s12 6 14 0-2-12-8-10"/><path d="M48 114l84-54M58 124l72-46" opacity=".5"/><path class="cf" d="M24 118c0 16 18 26 32 18l26-16-30-34-22 14c-4 3-6 10-6 18z" opacity=".85"/></svg>`,
    tal: `<svg class="illu" viewBox="0 0 220 150" aria-hidden="true"><rect x="22" y="22" width="176" height="106"/><path d="M30 30h160v90H30z" opacity=".4"/><path d="M40 40l8 70M52 38l6 74M64 40l4 70M76 38l2 72" /><path class="c" d="M96 44c8 4 14-2 22 2s12 10 20 6M94 64c8 4 14-2 22 2s12 8 20 4M96 84c8 4 14-2 22 2s12 8 20 4"/><path d="M150 46c10 6 22 4 30 0M150 62c10 6 22 4 30 0M150 78c10 6 22 4 30 0M150 94c10 6 22 4 30 0"/></svg>`,
    fries: `<svg class="illu" viewBox="0 0 200 170" aria-hidden="true"><path d="M70 40v60M84 30v70M98 36v64M112 26v74M126 34v66M140 44v56" /><path class="cf" d="M58 96h96l-12 60H70z" opacity=".85"/><path d="M58 96h96"/></svg>`,
    glass: `<svg class="illu" viewBox="0 0 200 170" aria-hidden="true"><path d="M80 34h40c0 22-12 30-12 46 0 14 10 22 12 40H80c2-18 12-26 12-40 0-16-12-24-12-46z"/><path class="c" d="M84 120h32" /><ellipse cx="100" cy="146" rx="40" ry="8"/><path d="M70 146c0-8 60-8 60 0"/></svg>`,
    baklava: (t = 'pistachio') => {
      const [a, b] = tones[t] || tones.pistachio;
      return `<svg viewBox="0 0 200 200" aria-hidden="true"><path d="M100 20 180 100 100 180 20 100z" fill="#E7C48E"/><path d="M100 20 180 100 100 180 20 100z" fill="none" stroke="#85452D" stroke-width="1.6"/>${[0.2, 0.35, 0.5, 0.65, 0.8].map(k => `<path d="M${20 + 80 * k} ${100 - 80 * k}L${100 + 80 * k} ${180 - 80 * k}" stroke="#C99A5E" stroke-width="1" fill="none"/>`).join('')}<path d="M70 92c8-10 22-12 30-4 8-8 22-6 30 4-10 12-50 12-60 0z" fill="${a}"/><circle cx="86" cy="86" r="5" fill="${b}"/><circle cx="104" cy="82" r="4" fill="${b}"/><circle cx="118" cy="90" r="5" fill="${b}"/><circle cx="96" cy="96" r="3" fill="${b}"/></svg>`;
    },
    tray: (() => {
      const s = 52, R = 150, cx = 200, cy = 200; let g = '', lines = '';
      for (let k = -8; k <= 8; k++) { const c = k * s; lines += `<path d="M${cx + c - 260} ${cy - 260}l520 520M${cx + c - 260} ${cy + 260}l520 -520"/>`; }
      for (let i = -6; i < 6; i++) for (let jj = -6; jj < 6; jj++) {
        const u = s * (i + .5), v = s * (jj + .5), x = (u + v) / 2, y = (u - v) / 2;
        if (Math.hypot(x, y) > R - 14) continue;
        const col = x < -48 ? ['#7E8F45', '#A9B86A'] : x < 48 ? ['#8A5A34', '#B88457'] : ['#4A2C1E', '#7A4A33'];
        g += `<ellipse cx="${cx + x}" cy="${cy + y}" rx="8" ry="5.5" fill="${col[0]}"/><circle cx="${cx + x - 3}" cy="${cy + y - 2}" r="2.6" fill="${col[1]}"/>`;
      }
      return `<svg viewBox="0 0 400 400" aria-hidden="true"><defs><clipPath id="trayc"><circle cx="200" cy="200" r="${R}"/></clipPath><radialGradient id="tg" cx=".4" cy=".35"><stop offset="0" stop-color="#EFC88A"/><stop offset="1" stop-color="#D49F5C"/></radialGradient></defs><circle cx="200" cy="206" r="186" fill="#000" opacity=".12"/><circle cx="200" cy="200" r="184" fill="#85452D"/><circle cx="200" cy="200" r="172" fill="none" stroke="#D8AC69" stroke-width="1.2"/><circle cx="200" cy="200" r="${R + 6}" fill="#63432E"/><circle cx="200" cy="200" r="${R}" fill="url(#tg)"/><g clip-path="url(#trayc)" stroke="#9A6A38" stroke-width="1.6" fill="none">${lines}</g><g clip-path="url(#trayc)">${g}</g></svg>`;
    })(),
    map: `<svg class="illu" viewBox="0 0 400 200" aria-hidden="true"><path d="M0 132h150M250 132h150" stroke-width="10" style="stroke:#3A2F26"/><path d="M200 0v92M200 172v28M228 112 400 60" stroke-width="10" style="stroke:#3A2F26"/><circle cx="200" cy="132" r="40" stroke-width="10" style="stroke:#3A2F26"/><circle cx="200" cy="132" r="22" fill="none" opacity=".5"/><path class="f" d="M150 104c0-10 8-18 18-18s18 8 18 18c0 14-18 26-18 26s-18-12-18-26z" style="fill:var(--copper)"/><circle cx="168" cy="104" r="6" style="fill:var(--cream)"/><g font-family="Manrope,sans-serif" font-size="11" style="fill:#BDAA94;stroke:none" letter-spacing="1"><text x="30" y="160">RÁKOS U.</text><text x="210" y="24">RÁDAY GEDEON TÉR</text><text x="290" y="58" transform="rotate(-17 290 58)">ISASZEGI ÚT</text></g><text x="104" y="80" font-family="Manrope,sans-serif" font-size="12" font-weight="700" style="fill:#D8AC69;stroke:none">OSMAN KEBAB</text></svg>`,
    interior: `<svg class="illu" viewBox="0 0 220 170" aria-hidden="true"><path d="M40 150V70c0-22 30-40 40-46 10 6 40 24 40 46v80"/><path d="M80 24v126M40 92h80" opacity=".5"/><path d="M140 112h56M150 112v38M186 112v38M134 132h12M190 132h12"/></svg>`,
    spit: `<svg class="illu" viewBox="0 0 200 200" aria-hidden="true">${doner(100, 40, 110, 70, 34, 8)}</svg>`,
    counter: `<svg class="illu" viewBox="0 0 220 170" aria-hidden="true"><path d="M20 100h180v56H20z"/><path d="M34 100V64h152v36" opacity=".6"/><path d="M60 64V40M160 64V40"/><path class="c" d="M50 82h24M96 82h28M146 82h24"/></svg>`
  };
  const illu = (k, tone) => typeof ILLU[k] === 'function' ? ILLU[k](tone) : (ILLU[k] || '');
  $$('[data-illu]').forEach(el => el.insertAdjacentHTML('afterbegin', illu(el.dataset.illu)));
  $$('[data-baklava]').forEach(el => el.innerHTML = illu('baklava', el.dataset.baklava));

  const PHOTOS = {
    'tal-sotet': { w: 3840, h: 3821, ws: [640, 960, 1440, 1920, 2560, 3840], alt: 'Gyrostál hússal, hasábburgonyával és zöldségekkel' },
    'tal-terasz': { w: 3840, h: 5120, ws: [640, 960, 1440, 1920, 2560, 3840], alt: 'Gyrostál a péceli teraszon' }
  };
  const pic = (k, sizes = '(max-width:760px) 100vw, 640px', lazy = true) => {
    const p = PHOTOS[k];
    const set = ext => p.ws.map(w => `img/${k}-${w}.${ext} ${w}w`).join(', ');
    return `<picture><source type="image/avif" srcset="${set('avif')}" sizes="${sizes}"><source type="image/webp" srcset="${set('webp')}" sizes="${sizes}"><img src="img/${k}-1440.jpg" width="${p.w}" height="${p.h}" alt="${p.alt}" ${lazy ? 'loading="lazy" decoding="async"' : ''}></picture>`;
  };

  /* ---------- Fejléc, navigáció ---------- */
  const hd = $('#hd');
  const onScroll = () => hd.classList.toggle('is-compact', scrollY > 24);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const burger = $('.burger'), mnav = $('#mnav');
  const setNav = open => {
    burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Menü bezárása' : 'Menü megnyitása');
    mnav.hidden = !open; document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setNav(burger.getAttribute('aria-expanded') !== 'true'));
  mnav.addEventListener('click', e => { if (e.target.closest('a')) setNav(false); });

  // aktív menüpont
  const navLinks = $$('.nav a');
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) navLinks.forEach(a => a.classList.toggle('is-active', a.getAttribute('href') === '#' + e.target.id));
  }), { rootMargin: '-45% 0px -50% 0px' });
  ['fooldal', 'etlap', 'rolunk', 'galeria', 'hazhoz', 'kapcsolat'].forEach(id => { const s = document.getElementById(id); s && io.observe(s); });

  /* ---------- Kapcsolati linkek, értékelések, nyitvatartás, szállítás ---------- */
  $$('[data-maps]').forEach(a => a.href = B.links.maps);
  $$('[data-fb]').forEach(a => a.href = B.links.facebook);
  $$('[data-ig]').forEach(a => a.href = B.links.instagram);
  $('[data-price-note]').textContent = M.priceNote;

  $('[data-ratings]').innerHTML = B.ratings.map(r => `<div class="score"><span class="pf">${esc(r.platform)}</span><span class="v">${esc(r.value)}</span><span class="l">${esc(r.label)}${r.count ? ` · ${r.count} ${esc(r.countLabel)}` : ` · ${esc(r.countLabel)}`}</span><span class="chk">Forrás: ${esc(r.checked)}</span></div>`).join('');

  const days = [['Hétfő', 1], ['Kedd', 2], ['Szerda', 3], ['Csütörtök', 4], ['Péntek', 5], ['Szombat', 6], ['Vasárnap', 0]];
  $('[data-hours-table]').insertAdjacentHTML('beforeend', '<tbody>' + days.map(([n, d]) => {
    const r = B.hours.weekly[d] || [];
    return `<tr class="${r.length ? '' : 'closed'}"><td>${n}</td><td>${r.length ? r.map(x => x.join('–')).join(', ') : 'zárva'}${B.hours.confirmed ? '' : ' *'}</td></tr>`;
  }).join('') + '</tbody>');
  $('[data-hours-src]').innerHTML = '<li>* Javasolt rend, a legfrissebb saját bejegyzés alapján – megerősítendő.</li>' + B.hours.sources.map(s => `<li><b>${esc(s.label)}:</b> ${esc(s.text)}</li>`).join('');

  /* Nyitva/zárva állapot – CSAK megerősített adatnál, Europe/Budapest időzónában. */
  function openState(now = new Date()) {
    if (!B.hours.confirmed) return null;
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: B.hours.timezone, weekday: 'short', hour: '2-digit', minute: '2-digit', year: 'numeric', month: '2-digit', day: '2-digit', hour12: false }).formatToParts(now).map(x => [x.type, x.value]));
    const iso = `${p.year}-${p.month}-${p.day}`, mins = (+p.hour % 24) * 60 + +p.minute;
    const dow = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
    if (B.hours.closures.some(c => iso >= c.from && iso <= c.to)) return false;
    const hol = B.hours.holidays.find(h => h.date === iso);
    const ranges = hol ? hol.ranges : (B.hours.weekly[dow] || []);
    const toM = t => { const [h, m] = t.split(':'); return +h * 60 + +m; };
    return ranges.some(([a, b]) => mins >= toM(a) && mins < toM(b));
  }
  window.OSMAN_openState = openState; // későbbi admin/éles használatra

  const D = B.delivery, na = 'egyeztetés alatt';
  $('[data-delivery]').innerHTML = [
    ['Rendelés', D.phoneOrder ? 'telefonon' : na],
    ['Kiszállítási terület', D.zones.length ? D.zones.map(z => esc(z.name)).join(', ') : na],
    ['Szállítási díj', D.fee != null ? ft(D.fee) : na],
    ['Minimális rendelés', D.minOrder != null ? ft(D.minOrder) : na],
    ['Várható idő', D.eta || na]
  ].map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('') + `<p class="note">${esc(D.note)}</p>`;

  /* ---------- Étlap ---------- */
  const state = { meat: 'csirke', cat: 'all', q: '' };
  const catsEl = $('[data-cats]'), listEl = $('[data-menu-list]');
  catsEl.innerHTML = [{ id: 'all', name: 'Mind' }, ...M.categories].map(c => `<button type="button" role="tab" data-cat="${c.id}" aria-selected="${c.id === 'all'}">${esc(c.name)}</button>`).join('');
  const statusChip = it => it.status === 'egyeztetendo' ? '<span class="chip demo">elérhetőség egyeztetendő</span>' : it.status === 'igazolt' ? '<span class="chip ok">2026-os bejegyzés</span>' : '';
  const priceOf = (it, meat) => it.prices ? it.prices[meat] : it.price;
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

  function renderMenu() {
    const q = norm(state.q.trim());
    const html = M.categories.filter(c => state.cat === 'all' || state.cat === c.id).map(c => {
      const items = M.items.filter(i => i.cat === c.id && (!q || norm(i.name + ' ' + i.desc + ' ' + c.name).includes(q)));
      if (q && !items.length) return '';
      const num = String(M.categories.indexOf(c) + 1).padStart(2, '0');
      const rows = items.length ? items.map(it => {
        const p = priceOf(it, state.meat);
        return `<li class="mrow"><button class="mrow-name" type="button" data-open="${it.id}">${esc(it.name)}</button>
          <span class="mrow-price${p == null ? ' na' : ''}">${p == null ? 'Ár egyeztetés alatt' : ft(p)}</span>
          <p class="mrow-desc">${esc(it.desc)}${statusChip(it)}</p>
          <button class="mrow-add" type="button" data-open="${it.id}" aria-label="${esc(it.name)} – testreszabás és kosárba"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v14M3 10h14"/></svg></button></li>`;
      }).join('') : `<li class="empty">${c.id === 'ital' ? 'Az italkínálatot még egyeztetjük – addig helyben vagy telefonon érdeklődj.' : 'Nincs találat.'}</li>`;
      const sub = c.id === 'ital' ? 'Egyeztetés alatt' : c.id === 'koret' ? 'Elérhetőség egyeztetendő' : c.id === 'desszert' ? 'Ár egyeztetés alatt' : 'Csirke vagy borjú';
      return `<section class="mcat" data-reveal><div class="mcat-side"><div><span class="mcat-n">${num}</span><h3>${esc(c.name)}</h3><p>${sub}</p></div></div><ul class="mrows">${rows}</ul></section>`;
    }).join('');
    listEl.innerHTML = html || `<p class="empty">Nincs találat erre: „${esc(state.q)}”. Próbáld így: tál, feta, baklava.</p>`;
    reveal(listEl);
  }
  catsEl.addEventListener('click', e => {
    const b = e.target.closest('[data-cat]'); if (!b) return;
    state.cat = b.dataset.cat; $$('[data-cat]', catsEl).forEach(x => x.setAttribute('aria-selected', x === b)); renderMenu();
  });
  $$('[data-meat]').forEach(b => b.addEventListener('click', () => {
    state.meat = b.dataset.meat; $$('[data-meat]').forEach(x => x.setAttribute('aria-checked', x === b)); renderMenu();
  }));
  let st; $('[data-search]').addEventListener('input', e => { clearTimeout(st); st = setTimeout(() => { state.q = e.target.value; renderMenu(); }, 120); });
  $$('[data-goto-cat]').forEach(a => a.addEventListener('click', () => {
    const b = $(`[data-cat="${a.dataset.gotoCat}"]`, catsEl); b && b.click();
  }));
  listEl.addEventListener('click', e => { const b = e.target.closest('[data-open]'); if (b) openProduct(b.dataset.open, b); });

  /* ---------- Modal segédek ---------- */
  let lastFocus = null;
  function openLayer(el) {
    lastFocus = document.activeElement; el.hidden = false; document.body.style.overflow = 'hidden';
    const card = el.querySelector('.modal-card,.drawer-card') || el;
    if (!reduce && window.Motion) {
      Motion.animate(el.querySelector('.modal-bg') || el, { opacity: [0, 1] }, { duration: .25 });
      const isDrawer = el.classList.contains('drawer'), mobile = innerWidth <= 760;
      Motion.animate(card, isDrawer ? { transform: ['translateX(40px)', 'translateX(0px)'], opacity: [0, 1] } : { transform: [mobile ? 'translateY(40px) scale(1)' : 'translateY(16px) scale(.98)', 'translateY(0px) scale(1)'], opacity: [0, 1] }, { duration: .35, easing: [.2, .7, .2, 1] });
    }
    setTimeout(() => (el.querySelector('[autofocus]') || card).focus(), 30);
  }
  function closeLayer(el) {
    if (!el || el.hidden) return;
    el.hidden = true;
    if (![...$$('.modal,.drawer,.lb')].some(x => !x.hidden)) document.body.style.overflow = '';
    lastFocus && lastFocus.focus && lastFocus.focus();
  }
  document.addEventListener('click', e => { if (e.target.closest('[data-close]')) closeLayer(e.target.closest('.modal,.drawer,.lb')); });
  document.addEventListener('keydown', e => {
    const open = [...$$('.lb,.modal,.drawer')].filter(x => !x.hidden).pop();
    if (e.key === 'Escape') { if (open) closeLayer(open); else if (!mnav.hidden) setNav(false); }
    if (e.key === 'Tab' && open) { // egyszerű fókuszcsapda
      const f = $$('a[href],button:not([disabled]),input,textarea,[tabindex="0"]', open).filter(x => x.offsetParent !== null);
      if (!f.length) return; const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  let toastT;
  function toast(msg) { const t = $('.toast'); t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => t.hidden = true, 2600); }

  /* ---------- Termékválasztó ---------- */
  const pm = $('#pmodal'), pmCard = $('.pm', pm);
  function openProduct(id) {
    const it = M.items.find(i => i.id === id); if (!it) return;
    const cat = M.categories.find(c => c.id === it.cat);
    const optsHtml = it.opts.map(key => {
      const o = M.options[key], multi = key === 'extras';
      const chip = o.verified ? '' : '<span class="chip demo">demó</span>';
      const def = key === 'meat' ? state.meat : key === 'side' ? 'hasab' : key === 'sauce' ? 'feher' : null;
      return `<fieldset class="opt"><legend>${esc(o.label)} ${chip}</legend>${o.note ? `<p class="opt-note">${esc(o.note)}</p>` : ''}<div class="choices">${o.choices.map(c => {
        const extra = key === 'meat' && it.prices ? ` <small>${ft(it.prices[c.id])}</small>` : c.price ? ` <small>+${ft(c.price)}</small>` : '';
        return `<label class="choice"><input type="${multi ? 'checkbox' : 'radio'}" name="${key}" value="${c.id}" ${c.id === def ? 'checked' : ''}><span>${esc(c.name)}${extra}</span></label>`;
      }).join('')}</div></fieldset>`;
    }).join('');
    const media = it.photo ? pic(it.photo, '(max-width:760px) 100vw, 640px', false) : `<div class="illu-wrap">${it.cat === 'desszert' ? illu('baklava', it.tone) : illu(cat.illu)}</div>`;
    pmCard.innerHTML = `<div class="pm-media">${media}<button class="x" type="button" data-close aria-label="Bezárás"></button></div>
      <form class="pm-body" novalidate>
        <h2 id="pm-title">${esc(it.name)}</h2>
        <p>${esc(it.desc)} ${statusChip(it)}</p>
        ${optsHtml}
        <fieldset class="opt"><legend>Mennyiség</legend><div class="qty"><button type="button" data-q="-1" aria-label="Kevesebb">−</button><output name="qty">1</output><button type="button" data-q="1" aria-label="Több">+</button></div></fieldset>
        <fieldset class="opt"><legend><label for="pm-note">Megjegyzés</label></legend><textarea id="pm-note" class="note-in" name="note" maxlength="160" placeholder="Pl. hagyma nélkül, extra szósszal…"></textarea></fieldset>
      </form>
      <div class="pm-foot"><span class="pm-total" data-pm-total></span><button class="btn btn-gold" type="button" data-pm-add>Kosárba</button></div>`;
    const form = $('form', pmCard);
    const read = () => {
      const fd = new FormData(form);
      return { id, meat: fd.get('meat'), side: fd.get('side'), sauce: fd.get('sauce'), extras: fd.getAll('extras'), qty: +form.qty.value, note: (fd.get('note') || '').trim().slice(0, 160) };
    };
    const upd = () => { const l = read(), u = unitPrice(l); $('[data-pm-total]', pmCard).innerHTML = u == null ? '<small>Egységár</small>egyeztetés alatt' : `<small>${l.qty} db</small>${ft(u * l.qty)}`; };
    form.addEventListener('change', upd);
    form.addEventListener('click', e => { const b = e.target.closest('[data-q]'); if (!b) return; form.qty.value = Math.max(1, Math.min(20, +form.qty.value + +b.dataset.q)); upd(); });
    form.addEventListener('submit', e => e.preventDefault());
    $('[data-pm-add]', pmCard).addEventListener('click', () => { addToCart(read()); closeLayer(pm); toast(`${it.name} a kosárban`); });
    upd(); openLayer(pm);
  }

  /* ---------- Kosár ---------- */
  const KEY = 'osman-kosar-v1';
  let cart = [];
  try { cart = JSON.parse(localStorage.getItem(KEY) || '[]').filter(l => M.items.some(i => i.id === l.id)); } catch (_) { cart = []; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(cart)); } catch (_) { } };
  function unitPrice(l) {
    const it = M.items.find(i => i.id === l.id); const base = it.prices ? it.prices[l.meat || 'csirke'] : it.price;
    if (base == null) return null;
    return base + (l.extras || []).reduce((s, x) => s + (M.options.extras.choices.find(c => c.id === x)?.price || 0), 0);
  }
  const sig = l => [l.id, l.meat, l.side, l.sauce, (l.extras || []).slice().sort().join('+'), l.note].join('|');
  function addToCart(l) {
    const ex = cart.find(c => sig(c) === sig(l));
    ex ? ex.qty = Math.min(20, ex.qty + l.qty) : cart.push({ ...l, key: Date.now().toString(36) + Math.random().toString(36).slice(2, 6) });
    save(); renderCart(true);
  }
  const optName = (k, v) => M.options[k]?.choices.find(c => c.id === v)?.name;
  function lineDetails(l) {
    const it = M.items.find(i => i.id === l.id), d = [];
    if (it.prices && l.meat) d.push(optName('meat', l.meat));
    if (l.side) d.push('Köret: ' + optName('side', l.side) + ' (demó)');
    if (l.sauce) d.push('Szósz: ' + optName('sauce', l.sauce) + ' (demó)');
    if (l.extras?.length) d.push('Extra: ' + l.extras.map(x => optName('extras', x)).join(', ') + ' (demó)');
    if (l.note) d.push('Megjegyzés: ' + l.note);
    return d;
  }
  function totals() {
    let sub = 0, pending = 0, count = 0;
    cart.forEach(l => { const u = unitPrice(l); count += l.qty; u == null ? pending += l.qty : sub += u * l.qty; });
    return { sub, pending, count };
  }
  function renderCart(bump) {
    const { sub, pending, count } = totals();
    $$('[data-cart-count]').forEach(c => { c.hidden = !count; c.textContent = count; if (bump && !reduce) { c.classList.remove('bump'); void c.offsetWidth; c.classList.add('bump'); } });
    $$('.cart-btn').forEach(b => b.setAttribute('aria-label', `Kosár, ${count} tétel`));
    const body = $('[data-cart-body]'), foot = $('[data-cart-foot]');
    if (!cart.length) {
      body.innerHTML = `<div class="cart-empty"><svg class="illu" viewBox="0 0 24 24"><path d="M5 7h14l-1.3 11.1a2 2 0 0 1-2 1.9H8.3a2 2 0 0 1-2-1.9L5 7Z"/><path d="M9 7V6a3 3 0 0 1 6 0v1"/></svg><p>A kosár még üres.</p><a class="btn btn-line" href="#etlap" data-close>Irány az étlap</a></div>`;
      foot.innerHTML = ''; return;
    }
    body.innerHTML = cart.map(l => {
      const it = M.items.find(i => i.id === l.id), u = unitPrice(l);
      return `<article class="ci"><h3>${esc(it.name)}</h3><span class="p${u == null ? ' na' : ''}">${u == null ? 'ár egyeztetés alatt' : ft(u * l.qty)}</span>
        <ul>${lineDetails(l).map(x => `<li>${esc(x)}</li>`).join('')}${u != null && l.qty > 1 ? `<li>${ft(u)} / db</li>` : ''}</ul>
        <div class="ci-act"><div class="qty"><button type="button" data-cq="-1" data-k="${l.key}" aria-label="Kevesebb: ${esc(it.name)}">−</button><output>${l.qty}</output><button type="button" data-cq="1" data-k="${l.key}" aria-label="Több: ${esc(it.name)}">+</button></div>
        <button class="ci-del" type="button" data-del="${l.key}">Törlés</button></div></article>`;
    }).join('');
    foot.innerHTML = `<div class="sum"><span>Részösszeg</span><span>${ft(sub)}</span></div>
      <div class="sum"><span>Szállítási díj</span><span>egyeztetés alatt</span></div>
      <div class="sum total"><span>Végösszeg</span><span>${ft(sub)}</span></div>
      <p class="sum-note">${pending ? `${pending} tétel ára egyeztetés alatt, ezek nincsenek a végösszegben. ` : ''}Árak az étlapfotó alapján, demó extrákkal.</p>
      <button class="btn btn-gold btn-block" type="button" data-checkout>Tovább az átvételhez</button>`;
  }
  $('#cart').addEventListener('click', e => {
    const q = e.target.closest('[data-cq]'), d = e.target.closest('[data-del]'), co = e.target.closest('[data-checkout]');
    if (q) { const l = cart.find(c => c.key === q.dataset.k); l.qty = Math.max(1, Math.min(20, l.qty + +q.dataset.cq)); save(); renderCart(); }
    if (d) { cart = cart.filter(c => c.key !== d.dataset.del); save(); renderCart(); toast('Tétel törölve'); }
    if (co) { closeLayer($('#cart')); openCheckout(); }
  });
  const openCart = () => { renderCart(); openLayer($('#cart')); };
  $$('[data-open-cart]').forEach(b => b.addEventListener('click', openCart));
  $$('[data-start-order]').forEach(b => b.addEventListener('click', () => cart.length ? openCart() : (document.getElementById('etlap').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }), toast('Válassz az étlapról – a + gombbal testreszabhatod.'))));

  /* ---------- Bemutató rendelés ---------- */
  const co = $('#checkout'), coCard = $('.co', co);
  let mode = 'atvetel';
  function openCheckout(step = 1) {
    const { sub, pending } = totals();
    const steps = `<ol class="steps" aria-label="Lépés ${step} / 3">${[1, 2, 3].map(i => `<li class="${i <= step ? 'on' : ''}"></li>`).join('')}</ol>`;
    let b = '';
    if (step === 1) b = `<h3>Hogyan veszed át?</h3>
      <div class="mode" role="radiogroup">
        <label><input type="radio" name="mode" value="atvetel" ${mode === 'atvetel' ? 'checked' : ''}><span><b>Személyes átvétel</b><small>2119 Pécel, Rákos utca 1.</small></span></label>
        <label><input type="radio" name="mode" value="hazhoz" ${mode === 'hazhoz' ? 'checked' : ''}><span><b>Házhozszállítás</b><small>Terület, díj, minimum: egyeztetés alatt</small></span></label>
      </div>
      <p class="co-info">A bemutatóban nem kérünk nevet, címet vagy telefonszámot. Az éles rendszerben itt adod meg a szállítási adatokat.</p>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-back>Vissza a kosárhoz</button><button class="btn btn-gold" type="button" data-co-next="2">Összesítés</button></div>`;
    if (step === 2) b = `<h3>Rendelés-összesítés</h3>
      <ul class="co-list">${cart.map(l => { const it = M.items.find(i => i.id === l.id), u = unitPrice(l); return `<li><span>${l.qty}× ${esc(it.name)}<small>${esc(lineDetails(l).join(' · '))}</small></span><b>${u == null ? 'egyeztetendő' : ft(u * l.qty)}</b></li>`; }).join('')}</ul>
      <div class="sum"><span>Átvétel</span><span>${mode === 'hazhoz' ? 'Házhozszállítás' : 'Személyes átvétel'}</span></div>
      ${mode === 'hazhoz' ? '<div class="sum"><span>Szállítási díj</span><span>egyeztetés alatt</span></div>' : ''}
      <div class="sum total"><span>Végösszeg</span><span>${ft(sub)}</span></div>
      ${pending ? `<p class="sum-note">${pending} tétel ára egyeztetés alatt, a végösszegben nem szerepel.</p>` : ''}
      <p class="co-info">Fizetés: az éles rendszerben átvételkor – a bemutatóban nincs fizetés.</p>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-next="1">Vissza</button><button class="btn btn-gold" type="button" data-co-next="3">Bemutató rendelés leadása</button></div>`;
    if (step === 3) b = `<div class="demo-box" role="alert"><b>Ez egy bemutató rendelés.</b>Valódi rendelés nem kerül továbbításra.</div>
      <p class="co-info">Nem ment el rendelés, SMS vagy e-mail, és nem indult fizetés. Ha most szeretnél enni: hívd az Osman Kebabot.</p>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-clear>Kosár ürítése</button><a class="btn btn-gold" href="tel:+36300953880">Hívás: +36 30 095 3880</a></div>`;
    coCard.innerHTML = `<div class="co-h"><h2 id="co-title">Rendelés – bemutató</h2><button class="x" type="button" data-close aria-label="Bezárás"></button></div>${steps}<div class="co-b">${b}</div>`;
    if (co.hidden) openLayer(co); else coCard.focus();
  }
  co.addEventListener('change', e => { if (e.target.name === 'mode') mode = e.target.value; });
  co.addEventListener('click', e => {
    const n = e.target.closest('[data-co-next]');
    if (n) openCheckout(+n.dataset.coNext);
    if (e.target.closest('[data-co-back]')) { closeLayer(co); openCart(); }
    if (e.target.closest('[data-co-clear]')) { cart = []; save(); renderCart(); closeLayer(co); toast('A kosár kiürítve'); }
  });

  /* ---------- Galéria lightbox ---------- */
  const LB = [
    { src: 'img/tal-sotet-2560.webp', alt: 'Gyrostál', cap: 'Gyrostál – az Osman saját fotója' },
    { src: 'img/reszlet-hus-1920.webp', alt: 'Hús és szósz közelről', cap: 'Részlet: hús és szósz – az Osman saját fotójából' },
    { src: 'img/reszlet-hasab-1920.webp', alt: 'Hasábburgonya közelről', cap: 'Részlet: hasábburgonya – az Osman saját fotójából' },
    { src: 'img/tal-terasz-2560.webp', alt: 'Tál a teraszon', cap: 'Terasz – az Osman saját fotója' },
    { src: 'img/reszlet-zoldseg-1920.webp', alt: 'Friss zöldség közelről', cap: 'Részlet: friss zöldség – az Osman saját fotójából' },
    { src: 'img/etlap-2560.webp', alt: 'Az Osman Kebab étlaptáblája', cap: 'Étlaptábla – az ügyféltől kapott fotó' }
  ];
  const lb = $('#lb'), lbImg = $('img', lb), lbCap = $('figcaption', lb);
  let li = 0;
  const showLb = i => { li = (i + LB.length) % LB.length; lbImg.src = LB[li].src; lbImg.alt = LB[li].alt; lbCap.textContent = `${LB[li].cap} · ${li + 1} / ${LB.length}`; };
  $$('[data-lb]').forEach(b => b.addEventListener('click', () => { showLb(+b.dataset.lb); openLayer(lb); }));
  $('.lb-prev').addEventListener('click', () => showLb(li - 1));
  $('.lb-next').addEventListener('click', () => showLb(li + 1));
  lb.addEventListener('click', e => { if (e.target === lb) closeLayer(lb); });
  document.addEventListener('keydown', e => { if (lb.hidden) return; if (e.key === 'ArrowLeft') showLb(li - 1); if (e.key === 'ArrowRight') showLb(li + 1); });
  let tx = null;
  lb.addEventListener('touchstart', e => tx = e.touches[0].clientX, { passive: true });
  lb.addEventListener('touchend', e => { if (tx == null) return; const dx = e.changedTouches[0].clientX - tx; if (Math.abs(dx) > 50) showLb(li + (dx < 0 ? 1 : -1)); tx = null; });

  /* ---------- Mozgás (Motion) ---------- */
  function reveal(root = document) {
    const els = $$('[data-reveal]', root);
    if (reduce || !window.Motion) { els.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; }); return; }
    els.forEach(el => Motion.inView(el, () => { Motion.animate(el, { opacity: [0, 1], transform: ['translateY(18px)', 'translateY(0px)'] }, { duration: .7, easing: [.2, .7, .2, 1] }); }, { margin: '0px 0px -8% 0px' }));
  }
  function intro() {
    const hero = $$('[data-hero]'), pictureEl = $('[data-hero-img] picture');
    if (reduce || !window.Motion) { hero.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; }); pictureEl.style.clipPath = 'none'; reveal(); return; }
    const { animate, stagger } = Motion;
    // 1) a boltív felfelé „kinyílik” a fotóra (a kép nagy része azonnal látszik → jó LCP)  2) a szöveg lépcsőzetesen beúszik  3) a nyárs aranyvonala lefut
    animate(pictureEl, { clipPath: ['inset(18% 0 0 0)', 'inset(0% 0 0 0)'] }, { duration: .9, easing: [.5, 0, .2, 1] });
    animate(hero, { opacity: [0, 1], transform: ['translateY(14px)', 'translateY(0px)'] }, { delay: stagger(.09, { start: .25 }), duration: .7, easing: [.2, .7, .2, 1] });
    animate($('[data-hero-img] img'), { transform: ['scale(1.07)', 'scale(1)'] }, { duration: 2.4, easing: [.2, .7, .2, 1] });
    // fotósáv: lassú parallaxis a görgetéssel (csak transform, nincs scroll-hijacking)
    const band = $('[data-parallax]');
    if (band && Motion.scroll) Motion.scroll(animate(band, { transform: ['translateY(-6%)', 'translateY(6%)'] }, { easing: 'linear' }), { target: band.parentElement, offset: ['start end', 'end start'] });
    $$('.sec-h, .sweet-copy, .tray, .about-copy, .timeline li, .g, .rev-head, .rev-scores, .rev-themes, .deliv-grid > *, .con-grid > *, .band-copy').forEach(e => e.setAttribute('data-reveal', ''));
    reveal();
  }

  renderMenu(); renderCart();
  const start = () => intro();
  if (window.Motion) start(); else addEventListener('load', start);
})();
