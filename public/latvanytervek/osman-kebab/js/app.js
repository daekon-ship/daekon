/* Osman Kebab – látványterv V1 · DAEKON
 * Bemutató rendelési folyamat: semmit nem küld el.
 * A kosár ('osman-kosar-v1') és – csak a látogató kérésére – a rendelési adatai ('osman-adataim-v1')
 * a böngésző localStorage-ében, ezen az eszközön élnek; szerverre nem kerülnek. */
(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const M = window.OSMAN_MENU, B = window.OSMAN_BUSINESS;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const ft = n => n.toLocaleString('hu-HU').replace(/ /g, ' ') + ' Ft';
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;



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
  ['fooldal', 'etlap', 'rolunk', 'hazhoz', 'kapcsolat'].forEach(id => { const s = document.getElementById(id); s && io.observe(s); });

  /* ---------- Kapcsolati linkek, értékelések, nyitvatartás, szállítás ---------- */
  $$('[data-maps]').forEach(a => a.href = B.links.maps);
  $$('[data-fb]').forEach(a => a.href = B.links.facebook);
  $$('[data-ig]').forEach(a => a.href = B.links.instagram);


  $('[data-ratings]').innerHTML = B.ratings.map(r => `<div class="score"><span class="pf">${esc(r.platform)}</span><span class="v">${esc(r.value)}</span><span class="l">${esc(r.label)}${r.count ? ` · ${r.count} ${esc(r.countLabel)}` : (r.countLabel ? ` · ${esc(r.countLabel)}` : '')}</span></div>`).join('');

  const days = [['Hétfő', 1], ['Kedd', 2], ['Szerda', 3], ['Csütörtök', 4], ['Péntek', 5], ['Szombat', 6], ['Vasárnap', 0]];
  $('[data-hours-table]').insertAdjacentHTML('beforeend', '<tbody>' + days.map(([n, d]) => {
    const r = B.hours.weekly[d] || [];
    return `<tr class="${r.length ? '' : 'closed'}"><td>${n}</td><td>${r.length ? r.map(x => x.join('–')).join(', ') : 'zárva'}</td></tr>`;
  }).join('') + '</tbody>');
  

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

  const D = B.delivery, na = '';
  const delEl = $('[data-delivery]'); if (delEl) delEl.innerHTML = [
    ['Rendelés', D.phoneOrder ? 'telefonon' : na],
    ['Kiszállítási terület', D.zones.length ? D.zones.map(z => esc(z.name)).join(', ') : na],
    ['Szállítási díj', D.fee != null ? ft(D.fee) : na],
    ['Minimális rendelés', D.minOrder != null ? ft(D.minOrder) : na],
    ['Várható idő', D.eta || na]
  ].filter(([, v]) => v).map(([k, v]) => `<div><dt>${k}</dt><dd>${v}</dd></div>`).join('');

  /* ---------- Étlap ---------- */
  const state = { meat: 'csirke', cat: 'all', q: '' };
  const catsEl = $('[data-cats]'), listEl = $('[data-menu-list]');
  catsEl.innerHTML = [{ id: 'all', name: 'Mind', short: 'Mind' }, ...M.categories].map(c => `<button type="button" role="tab" data-cat="${c.id}" aria-selected="${c.id === 'all'}"><span class="c-long">${esc(c.name)}</span><span class="c-short">${esc(c.short || c.name)}</span></button>`).join('');
  const statusChip = () => '';
  const priceOf = (it, meat) => it.prices ? it.prices[meat] : it.price;
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const fullName = it => it.full || it.name;
  /* minden keresett szó egy szó elejére illeszkedjen (a „tál” ne találja meg a „saláta” szót) */
  const hit = (text, q) => { const w = norm(text).split(/[^a-z0-9]+/); return q.split(/\s+/).every(t => w.some(x => x.startsWith(t))); };

  function renderMenu() {
    const q = norm(state.q.trim());
    const html = M.categories.filter(c => state.cat === 'all' || state.cat === c.id).map(c => {
      const items = M.items.filter(i => i.cat === c.id && (!q || hit(fullName(i) + ' ' + i.desc + ' ' + c.name, q)));
      if (q && !items.length) return '';
      const num = String(M.categories.indexOf(c) + 1).padStart(2, '0');
      const rows = items.length ? items.map(it => {
        const p = priceOf(it, state.meat);
        return `<li class="mrow"><button class="mrow-name" type="button" data-open="${it.id}">${esc(it.name)}</button>
          <span class="mrow-price${p == null ? ' na' : ''}">${p == null ? '' : ft(p)}</span>
          <p class="mrow-desc">${esc(it.desc)}${statusChip(it)}</p>
          <button class="mrow-add" type="button" data-open="${it.id}" aria-label="${esc(fullName(it))} – testreszabás és kosárba"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 3v14M3 10h14"/></svg></button></li>`;
      }).join('') : `<li class="empty">${c.id === 'ital' ? '' : 'Nincs találat.'}</li>`;
      const sub = { tal: 'Csirke, borjú vagy mix · dupla hús +1200 Ft', pita: 'Csirke, borjú vagy mix · dupla hús +800 Ft', tortilla: 'Csirke, borjú vagy mix · dupla hús +800 Ft', koret: 'Külön adagban', desszert: 'Pisztáciás · csokis', ital: '+ 50 Ft visszaváltási díj' }[c.id] || '';
      return `<section class="mcat" data-reveal><div class="mcat-side"><div><span class="mcat-n">${num}</span><h3>${esc(c.name)}</h3><p>${sub}</p></div></div><ul class="mrows">${rows}</ul></section>`;
    }).join('');
    listEl.innerHTML = html || `<p class="empty">Nincs találat erre: „${esc(state.q)}”. Próbáld így: tál, feta, baklava.</p>`;
    // újrarajzoláskor nincs görgetéshez kötött beúszás (az láthatatlanul hagyta a szakaszokat) – azonnal látszik, rövid áttűnéssel
    if (menuReady) $$('.mcat', listEl).forEach(el => { el.style.opacity = 1; el.style.transform = 'none'; });
  }
  let menuReady = false;
  /* Kategóriaváltás után a lista eleje a ragadós kategóriasáv alá kerül (különben a rövidebb lista „elfogy” a látogató alól). */
  function toListTop() {
    // a sáv ragadós helye (CSS top + magasság), nem a pillanatnyi – a megrövidült lista alatt a sáv maga is kicsúszhat a képből
    const want = (parseFloat(getComputedStyle(catsEl).top) || 0) + catsEl.offsetHeight + 4, top = listEl.getBoundingClientRect().top;
    if (top < want - 1 || top > innerHeight * .6) scrollTo({ top: Math.max(0, scrollY + top - want), behavior: 'instant' });
  }
  catsEl.addEventListener('click', e => {
    const b = e.target.closest('[data-cat]'); if (!b) return;
    state.cat = b.dataset.cat; $$('[data-cat]', catsEl).forEach(x => x.setAttribute('aria-selected', x === b)); renderMenu();
    if (catsEl.scrollWidth > catsEl.clientWidth) { const l = b.offsetLeft, r = l + b.offsetWidth; if (l < catsEl.scrollLeft + 20 || r > catsEl.scrollLeft + catsEl.clientWidth - 40) catsEl.scrollTo({ left: Math.max(0, l - (catsEl.clientWidth - b.offsetWidth) / 2), behavior: reduce ? 'auto' : 'smooth' }); }
    if (!reduce && window.Motion) Motion.animate(listEl, { opacity: [.35, 1] }, { duration: .18 });
    if (e.isTrusted) toListTop();
  });
  $$('[data-meat]').forEach(b => b.addEventListener('click', () => {
    state.meat = b.dataset.meat; $$('[data-meat]').forEach(x => x.setAttribute('aria-checked', x === b)); renderMenu();
  }));
  let st; $('[data-search]').addEventListener('input', e => { clearTimeout(st); st = setTimeout(() => { state.q = e.target.value; renderMenu(); }, 120); });
  $$('[data-goto-cat]').forEach(a => a.addEventListener('click', e => {
    const b = $(`[data-cat="${a.dataset.gotoCat}"]`, catsEl); if (!b) return;
    e.preventDefault(); b.click();
    document.getElementById('etlap').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
  }));
  listEl.addEventListener('click', e => { const b = e.target.closest('[data-open]'); if (b) openProduct(b.dataset.open, b); });

  /* ---------- Modal segédek ---------- */
  let lastFocus = null;
  function openLayer(el) {
    lastFocus = document.activeElement; el.hidden = false; document.body.style.overflow = 'hidden';
    const tt = $('.toast'); if (tt && !tt.hidden) { clearTimeout(toastT); tt.hidden = true; }
    const card = el.querySelector('.modal-card,.drawer-card') || el;
    $$('.modal-card,.dr-body', el).forEach(x => x.scrollTop = 0);
    if (!reduce && window.Motion) {
      Motion.animate(el.querySelector('.modal-bg') || el, { opacity: [0, 1] }, { duration: .25 });
      const isDrawer = el.classList.contains('drawer'), mobile = innerWidth <= 760;
      Motion.animate(card, isDrawer ? { transform: ['translateX(40px)', 'translateX(0px)'], opacity: [0, 1] } : { transform: [mobile ? 'translateY(40px) scale(1)' : 'translateY(16px) scale(.98)', 'translateY(0px) scale(1)'], opacity: [0, 1] }, { duration: .35, easing: [.2, .7, .2, 1] });
    }
    setTimeout(() => (el.querySelector('[autofocus]') || card).focus({ preventScroll: true }), 30);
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
      if (key === 'double') return `<fieldset class="opt"><legend>Extra</legend><div class="choices"><label class="choice"><input type="checkbox" name="double" value="1"><span>Dupla hússal <small>+${ft(it.double)}</small></span></label></div></fieldset>`;
      const o = M.options[key], multi = key === 'extras';
      const chip = '';
      const def = key === 'meat' ? state.meat : key === 'side' ? 'hasab' : key === 'sauce' ? 'feher' : null;
      return `<fieldset class="opt"><legend>${esc(o.label)} ${chip}</legend>${o.note ? `<p class="opt-note">${esc(o.note)}</p>` : ''}<div class="choices">${o.choices.map(c => {
        const extra = key === 'meat' && it.prices ? ` <small>${ft(it.prices[c.id])}</small>` : c.price ? ` <small>+${ft(c.price)}</small>` : '';
        return `<label class="choice"><input type="${multi ? 'checkbox' : 'radio'}" name="${key}" value="${c.id}" ${c.id === def ? 'checked' : ''}><span>${esc(c.name)}${extra}</span></label>`;
      }).join('')}</div></fieldset>`;
    }).join('');
    const media = `<div class="pm-band"><span>${esc(cat.name)}</span></div>`;
    pmCard.innerHTML = `<div class="pm-media">${media}<button class="x" type="button" data-close aria-label="Bezárás"></button></div>
      <form class="pm-body" novalidate>
        <h2 id="pm-title">${esc(it.name)}</h2>
        <p>${esc(it.desc)} ${statusChip(it)}</p>
        ${optsHtml}
        <fieldset class="opt"><legend>Mennyiség</legend><div class="qty"><button type="button" data-q="-1" aria-label="Kevesebb">−</button><output name="qty">1</output><button type="button" data-q="1" aria-label="Több">+</button></div></fieldset>
        <fieldset class="opt"><legend><label for="pm-note">Megjegyzés</label></legend><textarea id="pm-note" class="note-in" name="note" maxlength="160" placeholder="Pl. hagyma nélkül…"></textarea></fieldset>
      </form>
      <div class="pm-foot"><span class="pm-total" data-pm-total></span><button class="btn btn-gold" type="button" data-pm-add>Kosárba</button></div>`;
    const form = $('form', pmCard);
    const read = () => {
      const fd = new FormData(form);
      return { id, meat: fd.get('meat'), double: !!fd.get('double'), qty: +form.qty.value, note: (fd.get('note') || '').trim().slice(0, 160) };
    };
    const upd = () => { const l = read(), u = unitPrice(l); $('[data-pm-total]', pmCard).innerHTML = u == null ? '<small>&nbsp;</small>' : `<small>${l.qty} db</small>${ft(u * l.qty)}`; };
    form.addEventListener('change', upd);
    form.addEventListener('click', e => { const b = e.target.closest('[data-q]'); if (!b) return; form.qty.value = Math.max(1, Math.min(20, +form.qty.value + +b.dataset.q)); upd(); });
    form.addEventListener('submit', e => e.preventDefault());
    $('[data-pm-add]', pmCard).addEventListener('click', () => { addToCart(read()); closeLayer(pm); toast(`${fullName(it)} a kosárban`); });
    upd(); openLayer(pm);
  }

  /* ---------- Kosár ---------- */
  const KEY = 'osman-kosar-v1';
  let cart = [];
  const KEY_T = KEY + '-ido', MAX_AGE = 12 * 3600e3; // 12 óra után a régi kosár nem töltődik vissza
  try {
    const t = +localStorage.getItem(KEY_T) || 0;
    cart = Date.now() - t < MAX_AGE ? JSON.parse(localStorage.getItem(KEY) || '[]').filter(l => M.items.some(i => i.id === l.id)) : [];
  } catch (_) { cart = []; }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(cart)); localStorage.setItem(KEY_T, String(Date.now())); } catch (_) { } };
  function unitPrice(l) {
    const it = M.items.find(i => i.id === l.id); const base = it.prices ? it.prices[l.meat || 'csirke'] : it.price;
    if (base == null) return null;
    return base + (l.double ? it.double || 0 : 0) + (it.deposit || 0);
  }
  const sig = l => [l.id, l.meat, l.double ? 'D' : '', l.note].join('|');
  function addToCart(l) {
    const ex = cart.find(c => sig(c) === sig(l));
    ex ? ex.qty = Math.min(20, ex.qty + l.qty) : cart.push({ ...l, key: Date.now().toString(36) + Math.random().toString(36).slice(2, 6) });
    save(); renderCart(true);
  }
  const optName = (k, v) => M.options[k]?.choices.find(c => c.id === v)?.name;
  function lineDetails(l) {
    const it = M.items.find(i => i.id === l.id), d = [];
    if (it.prices && l.meat) d.push(optName('meat', l.meat));
    if (l.double) d.push(`Dupla hússal (+${ft(it.double)})`);
    if (it.deposit) d.push(`+ ${ft(it.deposit)} visszaváltási díj`);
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
    const bbl = $('[data-bb-cart]'); if (bbl) { const bb = bbl.closest('button'); bbl.textContent = count && sub ? ft(sub) : 'Kosár'; bb.classList.toggle('is-full', !!count); bb.closest('.bbar').classList.toggle('has-cart', !!count); bb.setAttribute('aria-label', count ? `Kosár, ${count} tétel${sub ? ', ' + ft(sub) : ''}` : 'Kosár'); }
    const body = $('[data-cart-body]'), foot = $('[data-cart-foot]');
    if (!cart.length) {
      body.innerHTML = `<div class="cart-empty"><svg class="illu" viewBox="0 0 24 24"><path d="M5 7h14l-1.3 11.1a2 2 0 0 1-2 1.9H8.3a2 2 0 0 1-2-1.9L5 7Z"/><path d="M9 7V6a3 3 0 0 1 6 0v1"/></svg><p>A kosár még üres.</p><a class="btn btn-line" href="#etlap" data-close>Irány az étlap</a></div>`;
      foot.innerHTML = ''; return;
    }
    body.innerHTML = cart.map(l => {
      const it = M.items.find(i => i.id === l.id), u = unitPrice(l);
      return `<article class="ci"><h3>${esc(fullName(it))}</h3><span class="p${u == null ? ' na' : ''}">${u == null ? '' : ft(u * l.qty)}</span>
        <ul>${lineDetails(l).map(x => `<li>${esc(x)}</li>`).join('')}${u != null && l.qty > 1 ? `<li>${ft(u)} / db</li>` : ''}</ul>
        <div class="ci-act"><div class="qty"><button type="button" data-cq="-1" data-k="${l.key}" aria-label="Kevesebb: ${esc(fullName(it))}">−</button><output>${l.qty}</output><button type="button" data-cq="1" data-k="${l.key}" aria-label="Több: ${esc(fullName(it))}">+</button></div>
        <button class="ci-del" type="button" data-del="${l.key}">Törlés</button></div></article>`;
    }).join('');
    foot.innerHTML = `<div class="sum"><span>Részösszeg</span><span>${ft(sub)}</span></div>
      <div class="sum"><span>Kiszállítás Pécelen</span><span>+ ${ft(M.deliveryFee)}</span></div>
      <p class="sum-note">A kiszállítási díj csak házhozszállításnál adódik hozzá.</p>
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
  $$('[data-start-order]').forEach(b => b.addEventListener('click', () => cart.length ? openCart() : (document.getElementById('etlap').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' }), toast('Válassz az étlapról a + gombbal.'))));

  /* ---------- Bemutató rendelés ---------- */
  const co = $('#checkout'), coCard = $('.co', co);
  let mode = 'atvetel';
  const SITE = window.OSMAN_SITE || { orderMode: 'demo' };
  const live = SITE.orderMode === 'sms';
  let cust = { name: '', phone: '', address: '', note: '' };
  const gsm = t => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\u00a0\u202f]/g, ' ').replace(/[–—]/g, '-').replace(/×/g, 'x').replace(/[^\x20-\x7e\n]/g, '');
  const canSms = matchMedia('(pointer: coarse)').matches || /Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent);
  const digits = t => t.replace(/\D/g, '').length;

  /* ---------- Adataim: megjegyzett rendelési adatok (csak kérésre, csak ezen az eszközön) ---------- */
  const PKEY = 'osman-adataim-v1';
  const str = v => typeof v === 'string' ? v.slice(0, 160) : '';
  let me = null;
  try { const p = JSON.parse(localStorage.getItem(PKEY) || 'null'); if (p && typeof p === 'object') me = p; } catch (_) { me = null; }
  const meWrite = () => { try { me ? localStorage.setItem(PKEY, JSON.stringify(me)) : localStorage.removeItem(PKEY); } catch (_) { } $$('[data-me-dot]').forEach(d => d.hidden = !me); };
  if (me) { cust = { name: str(me.name), phone: str(me.phone), address: str(me.address), note: str(me.note) }; if (me.mode === 'hazhoz' || me.mode === 'atvetel') mode = me.mode; }
  let remember = !!me, editing = false;
  const phoneOk = p => /^[+0-9 ()\/-]+$/.test(p.trim()) && digits(p) >= 9 && digits(p) <= 15;
  const custOk = () => !!(cust.name.trim() && phoneOk(cust.phone) && (mode !== 'hazhoz' || cust.address.trim()));
  const rememberCust = () => {
    if (remember) me = { ...(me || {}), name: cust.name.trim(), phone: cust.phone.trim(), address: cust.address.trim(), note: cust.note.trim(), mode };
    else me = null;
    meWrite();
  };
  const lastLines = () => (me && Array.isArray(me.last) ? me.last : []).filter(l => l && M.items.some(i => i.id === l.id))
    .map(l => ({ id: l.id, meat: typeof l.meat === 'string' ? l.meat : null, double: !!l.double, qty: Math.max(1, Math.min(20, +l.qty || 1)), note: str(l.note) }))
    .filter(l => unitPrice(l) != null);
  const rememberOrder = () => { if (!me) return; me.last = cart.map(l => ({ id: l.id, meat: l.meat, double: !!l.double, qty: l.qty, note: l.note || '' })); meWrite(); };
  const lineText = l => { const it = M.items.find(i => i.id === l.id); return `${l.qty}× ${fullName(it)}${it.prices && l.meat ? ' (' + optName('meat', l.meat) + (l.double ? ', dupla hús' : '') + ')' : ''}`; };
  const meLayer = $('#me'), meCard = $('.co', meLayer);
  function openMe() {
    const v = me ? { name: str(me.name), phone: str(me.phone), address: str(me.address), note: str(me.note) } : { ...cust };
    const last = lastLines();
    meCard.innerHTML = `<div class="co-h"><h2 id="me-title">Adataim</h2><button class="x" type="button" data-close aria-label="Bezárás"></button></div>
      <div class="co-b">
        <p class="co-info">${me ? 'Ezekkel töltjük ki a rendelésedet, nem kell újra beírnod.' : 'Add meg egyszer, és rendeléskor nem kell újra beírnod.'} Az adataid csak ezen az eszközön, a böngésződben maradnak meg – nincs regisztráció, nincs jelszó.</p>
        <form class="co-form" data-me-form novalidate>
          <label>Név<input name="name" autocomplete="name" required value="${esc(v.name)}"></label>
          <label>Telefonszám<input name="phone" type="tel" autocomplete="tel" required value="${esc(v.phone)}" placeholder="+36 30 123 4567"></label>
          <label>Szállítási cím (házhozszállításhoz)<input name="address" autocomplete="street-address" value="${esc(v.address)}" placeholder="Pécel, utca, házszám"></label>
          <label>Megjegyzés a futárnak<input name="note" value="${esc(v.note)}" placeholder="pl. kapucsengő, emelet"></label>
        </form>
        <div class="co-acts">${me ? '<button class="btn btn-line" type="button" data-me-del>Mentett adataim törlése</button>' : '<span></span>'}<button class="btn btn-gold" type="button" data-me-save>Mentés</button></div>
        ${last.length ? `<div class="me-sec"><h3>Legutóbbi rendelésem</h3><ul class="me-last">${last.map(l => `<li>${esc(lineText(l))}${l.note ? `<br><small>${esc(l.note)}</small>` : ''}</li>`).join('')}</ul>
          <button class="btn btn-gold" type="button" data-me-again>Ugyanezt kérem</button></div>` : ''}
        <p class="co-info" style="margin:22px 0 0">Közös használatú gépen ne mentsd az adataidat. <a href="adatkezeles.html">Adatkezelés</a></p>
      </div>`;
    if (meLayer.hidden) openLayer(meLayer); else meCard.focus();
  }
  meLayer.addEventListener('click', e => {
    if (e.target.closest('[data-me-save]')) {
      const f = $('[data-me-form]', meLayer), g = n => f.elements[n].value.trim().slice(0, 160);
      const v = { name: g('name'), phone: g('phone'), address: g('address'), note: g('note') };
      if (!v.name || !phoneOk(v.phone)) { toast('Add meg a neved és a telefonszámod (pl. +36 30 123 4567).'); return; }
      me = { ...(me || {}), ...v, mode: me?.mode || (v.address ? 'hazhoz' : 'atvetel') };
      cust = { ...v }; mode = me.mode; remember = true; editing = false; meWrite();
      closeLayer(meLayer); toast('Adataid mentve ezen az eszközön');
    }
    if (e.target.closest('[data-me-del]')) {
      me = null; remember = false; cust = { name: '', phone: '', address: '', note: '' }; meWrite();
      closeLayer(meLayer); toast('A mentett adataidat töröltük erről az eszközről');
    }
    if (e.target.closest('[data-me-again]')) {
      const ls = lastLines(); ls.forEach(l => addToCart(l));
      closeLayer(meLayer); openCart(); toast('A legutóbbi rendelésed a kosárban');
    }
  });
  $$('[data-open-me]').forEach(b => b.addEventListener('click', openMe));
  meWrite();
  function orderText() {
    const { sub } = totals(), fee = mode === 'hazhoz' ? M.deliveryFee : 0;
    const lines = cart.map(l => { const it = M.items.find(i => i.id === l.id), u = unitPrice(l); return `${l.qty}x ${fullName(it)}${l.meat && it.prices ? ' (' + optName('meat', l.meat) + (l.double ? ', dupla hús' : '') + ')' : ''}${l.note ? ' – ' + l.note : ''}${u != null ? ' – ' + ft(u * l.qty) : ''}`; });
    return gsm(['Rendeles (weboldal)', ...lines, ...(fee ? [`Kiszállítás: ${ft(fee)}`] : []), `Összesen: ${ft(sub + fee)}`, `Átvétel: ${mode === 'hazhoz' ? 'házhozszállítás' : 'személyesen'}`,
      `Név: ${cust.name}`, `Telefon: ${cust.phone}`, ...(mode === 'hazhoz' ? [`Cím: ${cust.address}`] : []), ...(cust.note ? [`Megjegyzés: ${cust.note}`] : [])].join('\n'));
  }
  function openCheckout(step = 1) {
    const { sub } = totals(), fee = mode === 'hazhoz' ? M.deliveryFee : 0;
    const steps = `<ol class="steps" aria-label="Lépés ${step} / 3">${[1, 2, 3].map(i => `<li class="${i <= step ? 'on' : ''}"></li>`).join('')}</ol>`;
    let b = '';
    if (step === 1) b = `<h3>Hogyan veszed át?</h3>
      <div class="mode" role="radiogroup">
        <label><input type="radio" name="mode" value="atvetel" ${mode === 'atvetel' ? 'checked' : ''}><span><b>Személyes átvétel</b><small>2119 Pécel, Rákos utca 1.</small></span></label>
        <label><input type="radio" name="mode" value="hazhoz" ${mode === 'hazhoz' ? 'checked' : ''}><span><b>Házhozszállítás</b><small>Pécel egész területén · ${ft(M.deliveryFee)}</small></span></label>
      </div>
      ${me && !editing && custOk() ? `<div class="co-me"><div><small>Mentett adataid</small><b>${esc(cust.name)}</b><span>${esc(cust.phone)}${mode === 'hazhoz' ? ' · ' + esc(cust.address) : ''}${cust.note ? ' · ' + esc(cust.note) : ''}</span></div><button class="btn btn-line" type="button" data-co-edit>Módosítás</button></div>` : `<div class="co-form">
        <label>Név<input name="name" autocomplete="name" required value="${esc(cust.name)}"></label>
        <label>Telefonszám<input name="phone" type="tel" autocomplete="tel" required value="${esc(cust.phone)}"></label>
        <label class="co-addr" ${mode === 'hazhoz' ? '' : 'hidden'}>Szállítási cím<input name="address" autocomplete="street-address" value="${esc(cust.address)}"></label>
        <label>Megjegyzés<input name="note" value="${esc(cust.note)}" placeholder="pl. kapucsengő, emelet"></label>
        <label class="co-rem"><input type="checkbox" name="remember" ${remember ? 'checked' : ''}><span>Adataim megjegyzése ezen az eszközön – legközelebb nem kell újra beírni</span></label>
      </div>`}
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-back>Vissza a kosárhoz</button><button class="btn btn-gold" type="button" data-co-next="2">Összesítés</button></div>`;
    if (step === 2) b = `<h3>Rendelés-összesítés</h3>
      <ul class="co-list">${cart.map(l => { const it = M.items.find(i => i.id === l.id), u = unitPrice(l); return `<li><span>${l.qty}× ${esc(fullName(it))}<small>${esc(lineDetails(l).join(' · '))}</small></span><b>${u == null ? '' : ft(u * l.qty)}</b></li>`; }).join('')}</ul>
      <div class="sum"><span>Átvétel</span><span>${mode === 'hazhoz' ? 'Házhozszállítás' : 'Személyes átvétel'}</span></div>
      ${`<div class="sum"><span>Név / telefon</span><span>${esc(cust.name)} · ${esc(cust.phone)}</span></div>${mode === 'hazhoz' ? `<div class="sum"><span>Cím</span><span>${esc(cust.address)}</span></div>` : ''}`}
      ${fee ? `<div class="sum"><span>Kiszállítás Pécelen</span><span>${ft(fee)}</span></div>` : ''}
      <div class="sum total"><span>Végösszeg</span><span>${ft(sub + fee)}</span></div>
      ${openState() === false ? '<p class="co-warn">Most zárva vagyunk – a rendelést nyitás után tudjuk teljesíteni.</p>' : ''}
      <p class="co-info">Fizetés átvételkor.</p>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-next="1">Vissza</button>${!live
        ? `<button class="btn btn-gold" type="button" data-co-next="3">Rendelés leadása</button>`
        : canSms ? `<a class="btn btn-gold" data-sms href="sms:${SITE.orderPhone}?&body=${encodeURIComponent(orderText())}">Rendelés elküldése SMS-ben</a>`
        : `<button class="btn btn-gold" type="button" data-co-copy>Rendelés másolása</button>`}</div>
      ${live ? (canSms ? `<p class="co-info">Az SMS a saját telefonodról megy az Osman Kebabnak. Inkább telefonálnál? <a href="tel:${SITE.orderPhone}">Hívj minket.</a></p>`
        : `<p class="co-info">Számítógépről nem küldhető SMS. Hívj minket: <a href="tel:${SITE.orderPhone}">+36 30 095 3880</a>, vagy másold ki a rendelést, és küldd el SMS-ben a telefonodról erre a számra.</p>`) : ''}`;
    if (step === 3) b = live
      ? `<div class="demo-box" role="status"><b>Elküldted az SMS-t?</b>Ha az SMS elment, megkaptuk a rendelést. Ha bizonytalan vagy, hívj: +36 30 095 3880</div>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-clear>Kosár ürítése</button><a class="btn btn-gold" href="tel:${SITE.orderPhone}">Hívás</a></div>`
      : `<div class="demo-box" role="alert"><b>Ez egy bemutató rendelés.</b>Az éles oldalon a rendelés innen az üzlet rendeléskezelő felületére érkezik. Most semmi nem kerül továbbításra.</div>
      <div class="co-acts"><button class="btn btn-line" type="button" data-co-clear>Kosár ürítése</button><a class="btn btn-gold" href="tel:+36300953880">Hívás: +36 30 095 3880</a></div>`;
    coCard.innerHTML = `<div class="co-h"><h2 id="co-title">Rendelés</h2><button class="x" type="button" data-close aria-label="Bezárás"></button></div>${steps}<div class="co-b">${b}</div>`;
    if (co.hidden) openLayer(co); else { co.querySelector('.modal-card').scrollTop = 0; coCard.focus({ preventScroll: true }); }
  }
  co.addEventListener('input', e => { if (e.target.name in cust) cust[e.target.name] = e.target.value.slice(0, 160); });
  co.addEventListener('click', e => {
    const n = e.target.closest('[data-co-next]');
    if (n && +n.dataset.coNext === 2) {
      if (!custOk()) { e.stopImmediatePropagation(); editing = true; toast(mode === 'hazhoz' ? 'Add meg a neved, a telefonszámod (pl. +36 30 123 4567) és a címet.' : 'Add meg a neved és a telefonszámod (pl. +36 30 123 4567).'); if (!$('.co-form', co)) openCheckout(1); return; }
      if ($('.co-form', co) || me) { rememberCust(); editing = false; }
    }
    if (e.target.closest('[data-sms]')) { rememberOrder(); setTimeout(() => openCheckout(3), 400); }
    if (n && +n.dataset.coNext === 3) rememberOrder();
    if (e.target.closest('[data-co-edit]')) { editing = true; openCheckout(1); }
  }, true);
  co.addEventListener('change', e => {
    if (e.target.name === 'remember') remember = e.target.checked;
    if (e.target.name !== 'mode') return;
    mode = e.target.value;
    if ($('.co-me', co) || !$('.co-form', co)) { openCheckout(1); $(`input[name="mode"][value="${mode}"]`, co)?.focus(); return; }
    const a = $('.co-addr', co); if (a) a.hidden = mode !== 'hazhoz';
  });
  co.addEventListener('click', e => {
    const n = e.target.closest('[data-co-next]');
    if (n) openCheckout(+n.dataset.coNext);
    if (e.target.closest('[data-co-back]')) { closeLayer(co); openCart(); }
    if (e.target.closest('[data-co-copy]')) {
      const t = orderText(), ok = () => toast('A rendelés a vágólapon');
      navigator.clipboard?.writeText(t).then(ok, () => prompt('Másold ki a rendelést:', t)) ?? prompt('Másold ki a rendelést:', t);
    }
    if (e.target.closest('[data-co-clear]')) { cart = []; save(); renderCart(); closeLayer(co); toast('A kosár kiürítve'); }
  });

  /* ---------- Mozgás (Motion) ---------- */
  function reveal(root = document) {
    const els = $$('[data-reveal]', root);
    if (reduce || !window.Motion) { els.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; }); return; }
    els.forEach(el => Motion.inView(el, () => { Motion.animate(el, { opacity: [0, 1], transform: ['translateY(12px)', 'translateY(0px)'] }, { duration: .5, easing: [.2, .7, .2, 1] }); }, { margin: '0px 0px -8% 0px' }));
  }
  function intro() {
    const hero = $$('[data-hero]'), pictureEl = $('[data-hero-img] picture') || document.createElement('i');
    if (reduce || !window.Motion) { hero.forEach(e => { e.style.opacity = 1; e.style.transform = 'none'; }); pictureEl.style.clipPath = 'none'; reveal(); return; }
    const { animate, stagger } = Motion;
    // 1) a boltív felfelé „kinyílik” a fotóra (a kép nagy része azonnal látszik → jó LCP)  2) a szöveg lépcsőzetesen beúszik  3) a nyárs aranyvonala lefut
    animate(hero, { opacity: [0, 1], transform: ['translateY(14px)', 'translateY(0px)'] }, { delay: stagger(.09, { start: .25 }), duration: .7, easing: [.2, .7, .2, 1] });
    // fotósáv: lassú parallaxis a görgetéssel (csak transform, nincs scroll-hijacking)
    const band = $('[data-parallax]');
    if (band && Motion.scroll) Motion.scroll(animate(band, { transform: ['translateY(-6%)', 'translateY(6%)'] }, { easing: 'linear' }), { target: band.parentElement, offset: ['start end', 'end start'] });
    $$('.sec-h, .sweet-copy, .tray, .about-copy, .timeline li, .g, .rev-head, .rev-scores, .rev-themes, .deliv-grid > *, .con-grid > *').forEach(e => e.setAttribute('data-reveal', ''));
    reveal();
  }

  if (SITE.live) { const d = $('.ft-demo'); if (d) d.remove(); }
  /* Mai nyitvatartás a rendelési kártyán (Europe/Budapest) */
  const todayEl = $('[data-today]');
  if (!B.hours.confirmed && !SITE.live) { const hn = $('[data-hours-note]'); if (hn) hn.hidden = false; }
  if (todayEl && B.hours.confirmed) {
    todayEl.hidden = false;
    const wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[new Intl.DateTimeFormat('en-GB', { timeZone: B.hours.timezone, weekday: 'short' }).format(new Date())];
    const r = B.hours.weekly[wd] || [];
    todayEl.textContent = r.length ? `Ma: ${r.map(x => x.join(' – ')).join(', ')}` : 'Ma zárva';
  }
  renderMenu(); menuReady = true; renderCart();
  const start = () => intro();
  if (window.Motion) start(); else addEventListener('load', start);
})();
