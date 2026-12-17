/* Vigyázat Kürtöskalács – látványterv (DAEKON). Bemutató: minden adat a böngészőben marad. */
(function(){
'use strict';
const M = window.Motion || null;
const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const canMove = !!(M && !reduce);
if (canMove) document.documentElement.classList.add('js-motion');
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad = n => String(n).padStart(2,'0');
const iso = d => `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const MONTHS = ['január','február','március','április','május','június','július','augusztus','szeptember','október','november','december'];
const MON_S = ['jan','febr','márc','ápr','máj','jún','júl','aug','szept','okt','nov','dec'];
const DAYS = ['vasárnap','hétfő','kedd','szerda','csütörtök','péntek','szombat'];
const fmtLong = s => { const d = new Date(s+'T12:00'); return `${d.getFullYear()}. ${MONTHS[d.getMonth()]} ${d.getDate()}., ${DAYS[d.getDay()]}`; };
const $y = $('#yr'); if ($y) $y.textContent = new Date().getFullYear();

/* ---------- header, menu ---------- */
const hdr = $('.hdr');
const onScroll = () => hdr.classList.toggle('is-scrolled', scrollY > 8);
addEventListener('scroll', onScroll, {passive:true}); onScroll();
const burger = $('.burger'), mnav = $('#mnav');
const setMenu = open => { mnav.classList.toggle('is-open', open); burger.setAttribute('aria-expanded', open); document.body.style.overflow = open ? 'hidden' : '';
  if (open) { $('.mnav__x').focus(); if (canMove) M.animate($$('#mnav nav a'), {opacity:[0,1], y:[14,0]}, {delay:M.stagger(.05), duration:.4}); } else burger.focus(); };
burger.addEventListener('click', () => setMenu(true));
$('.mnav__x').addEventListener('click', () => setMenu(false));
$$('#mnav a').forEach(a => a.addEventListener('click', () => setMenu(false)));
const navLinks = $$('.hdr__nav a');
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) navLinks.forEach(a => a.classList.toggle('is-on', a.getAttribute('href') === '#'+e.target.id)); }), {rootMargin:'-45% 0px -50% 0px'});
['izek','vegan','rendezveny','foglalas','kerdesek'].forEach(id => { const el = document.getElementById(id); if (el) io.observe(el); });

/* ---------- motion: hero + reveals ---------- */
if (canMove) {
  const ease = [.22,1,.36,1];
  M.animate($$('[data-hero]'), {opacity:[0,1], y:[18,0]}, {delay:M.stagger(.08, {startDelay:.15}), duration:.75, ease});
  M.animate('.hero__main', {clipPath:['inset(100% 0 0 0 round 999px 999px 18px 18px)','inset(0% 0 0 0 round 999px 999px 18px 18px)']}, {duration:1.1, ease:[.7,0,.2,1]});
  M.animate('.hero__main img', {scale:[1.15,1]}, {duration:1.8, ease});
  M.animate('.hero__side', {opacity:[0,1], y:[40,0]}, {delay:.75, duration:.8, ease});
  M.animate('.sticker', {opacity:[0,1], scale:[.4,1]}, {delay:1, type:'spring', stiffness:260, damping:14});
  M.inView('[data-rv]', e => { const el = e.target || e; M.animate(el, {opacity:[0,1], y:[18,0]}, {duration:.75, ease}); }, {amount:0, margin:'0px 0px -10% 0px'});
  M.inView('.ev__pts', () => { M.animate($$('.pt'), {opacity:[0,1], y:[24,0]}, {delay:M.stagger(.1), duration:.6, ease}); }, {amount:.2});
  M.inView('.occ', () => { M.animate($$('.occ li'), {opacity:[0,1], scale:[.85,1]}, {delay:M.stagger(.04), duration:.4}); }, {amount:.3});
  /* lassú parallax a két rendezvény-/vegán fotón (csak transform) */
  if (M.scroll && innerWidth > 880) {
    try {
      M.scroll(M.animate('.hero__side', {y:[0,-60]}, {ease:'linear'}), {target:$('.hero'), offset:['start start','end start']});
      M.scroll(M.animate('.vegan__b', {y:[60,-40]}, {ease:'linear'}), {target:$('.vegan'), offset:['start end','end start']});
      M.scroll(M.animate('.ev__photo img', {scale:[1.12,1]}, {ease:'linear'}), {target:$('.ev__photo'), offset:['start end','end end']});
    } catch(_) {}
  }
  /* biztonsági háló: ha bármi miatt nem futna le a beúszás, 2,5 mp múlva minden látható */
  setTimeout(() => $$('[data-rv],[data-hero],.pt,.occ li').forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight && +getComputedStyle(el).opacity < .05) { el.style.opacity = 1; el.style.transform = 'none'; } }), 2500);
}

/* ---------- étlap: íz kiválasztása (hover / kattintás / billentyű) ---------- */
(function(){
  const items = $$('.mi'), phs = $$('.stage__ph'), tag = $('#stageTag');
  if (!items.length) return;
  const pick = k => {
    items.forEach((li,i) => { const on = li.dataset.k === k; li.classList.toggle('is-on', on); li.querySelector('.mi__btn').setAttribute('aria-pressed', on); if (on) tag.textContent = `0${i+1} · ${li.querySelector('b').textContent}`; });
    phs.forEach(p => p.classList.toggle('is-on', p.dataset.k === k));
    if (canMove) M.animate(tag, {opacity:[0,1], y:[8,0]}, {duration:.35});
  };
  const fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
  items.forEach(li => {
    const b = li.querySelector('.mi__btn');
    b.addEventListener('click', () => { pick(li.dataset.k); const sr = $('.stage').getBoundingClientRect(); if (innerWidth <= 880 && (sr.bottom < 120 || sr.top > innerHeight)) $('.stage').scrollIntoView({behavior: reduce ? 'auto' : 'smooth', block:'center'}); });
    if (fine) b.addEventListener('mouseenter', () => pick(li.dataset.k));
    b.addEventListener('focus', () => pick(li.dataset.k));
  });
})();

/* next market day (keddenként) */
(function(){
  const t = new Date(); t.setHours(0,0,0,0);
  const d = new Date(t); const add = (2 - d.getDay() + 7) % 7; d.setDate(d.getDate() + add);
  $('#nextDay').textContent = d.getDate();
  $('#nextMon').textContent = MON_S[d.getMonth()];
  $('#nextTitle').textContent = add === 0 ? 'Ma piacnap van' : (add === 1 ? 'Holnap piacnap' : 'Legközelebb a piacon');
  $('#nextText').textContent = `${DAYS[d.getDay()]}, az albertirsai piacon.`;
})();

/* ---------- mobile sticky bar: hide over booking form, contact & when typing ---------- */
const mbar = $('#mbar'), heroCtas = $('.hero__ctas');
const hideZones = new Set();
const updBar = () => { const pastHero = heroCtas.getBoundingClientRect().bottom < 0; mbar.classList.toggle('is-hidden', !pastHero || hideZones.size > 0); };
const mio = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? hideZones.add(e.target) : hideZones.delete(e.target)); updBar(); }, {threshold:0});
[$('#bookPanel'), $('.contact__ctas'), $('.ftr')].forEach(el => el && mio.observe(el));
addEventListener('scroll', updBar, {passive:true}); updBar();

/* ---------- data (demo, localStorage) ---------- */
const KEY = 'vk-latvanyterv-v1';
const today = new Date(); today.setHours(0,0,0,0);
function seed(){
  // Minta foglalások a következő hetekből – csak a naptár állapotait mutatják.
  const sats = []; const d = new Date(today); d.setDate(d.getDate()+1);
  while (sats.length < 8) { if (d.getDay() === 6) sats.push(iso(d)); d.setDate(d.getDate()+1); }
  const out = {};
  out[sats[1]] = {status:'booked', minta:true, type:'Lagzi', place:'Pilis', guests:'100–150 fő', name:'Minta Anna', phone:'+36 30 000 0000', time:'22:00', len:'3 óra', note:'', created:Date.now()-864e5*6};
  out[sats[4]] = {status:'booked', minta:true, type:'Falunap', place:'Ceglédbercel', guests:'300+ fő', name:'Minta Önkormányzat', phone:'+36 53 000 000', time:'10:00', len:'egész nap', note:'', created:Date.now()-864e5*9};
  out[sats[6]] = {status:'pending', minta:true, type:'Céges nap', place:'Monor', guests:'50–100 fő', name:'Minta Kft.', phone:'+36 20 000 0000', time:'14:00', len:'4 óra', note:'Áram van, a parkolóba be tud állni a kocsi.', created:Date.now()-36e5*3};
  return out;
}
let db;
try { db = JSON.parse(localStorage.getItem(KEY)) || seed(); } catch(e) { db = seed(); }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(db)); } catch(e) {} };
save();

/* ---------- calendar ---------- */
function statusFor(day){
  const rs = Object.entries(db).filter(([k,v]) => (v.date || k) === day);
  if (rs.some(([,v]) => v.status === 'booked')) return {status:'booked'};
  if (rs.some(([,v]) => v.status === 'pending')) return {status:'pending'};
  return null;
}
const grid = $('#calGrid'), title = $('#calTitle'), prev = $('#calPrev'), next = $('#calNext'), panel = $('#bookPanel');
const minMonth = new Date(today.getFullYear(), today.getMonth(), 1);
const maxMonth = new Date(today.getFullYear(), today.getMonth()+12, 1);
let view = new Date(minMonth), selected = null, dir = 0;

function renderCal(){
  title.textContent = `${view.getFullYear()}. ${MONTHS[view.getMonth()]}`;
  prev.disabled = view <= minMonth; next.disabled = view >= maxMonth;
  const first = new Date(view), lead = (first.getDay()+6)%7, dim = new Date(view.getFullYear(), view.getMonth()+1, 0).getDate();
  let h = '';
  for (let i=0;i<lead;i++) h += '<span class="day is-empty" aria-hidden="true"></span>';
  for (let n=1;n<=dim;n++){
    const d = new Date(view.getFullYear(), view.getMonth(), n), k = iso(d), b = statusFor(k);
    const past = d < today, tue = d.getDay() === 2;
    const cls = ['day']; let lab = `${fmtLong(k)}`;
    if (tue) { cls.push('is-market'); lab += ', kedd: piacnap'; }
    if (b?.status === 'booked') { cls.push('is-booked'); lab += ', foglalt'; }
    else if (b?.status === 'pending') { cls.push('is-pending'); lab += ', egyeztetés alatt'; }
    else if (!past) lab += ', szabad';
    if (+d === +today) cls.push('is-today');
    if (selected === k) cls.push('is-sel');
    const dis = past || b?.status === 'booked';
    h += `<button type="button" class="${cls.join(' ')}" data-d="${k}" ${dis?'disabled':''} aria-label="${esc(lab)}" aria-pressed="${selected===k}">${n}${(tue||b)?'<i></i>':''}</button>`;
  }
  grid.innerHTML = h;
  if (canMove && dir) M.animate(grid, {opacity:[0,1], x:[dir*24,0]}, {duration:.35, ease:'easeOut'});
  dir = 0;
}
prev.addEventListener('click', () => { if (view > minMonth) { view.setMonth(view.getMonth()-1); dir = -1; renderCal(); } });
next.addEventListener('click', () => { if (view < maxMonth) { view.setMonth(view.getMonth()+1); dir = 1; renderCal(); } });
grid.addEventListener('click', e => { const b = e.target.closest('.day[data-d]'); if (!b || b.disabled) return; selected = b.dataset.d; renderCal(); renderForm();
  if (innerWidth < 1080) panel.scrollIntoView({behavior: reduce?'auto':'smooth', block:'start'}); });

/* ---------- booking panel ---------- */
const TYPES = ['Lagzi, eljegyzés','Céges nap','Falunap, fesztivál','Születésnap','Iskola, óvoda','Vásár','Egyéb'];
let form = {type:'', call:'Bármikor'};
function emptyPanel(){
  panel.innerHTML = `<div class="form__empty">
    <p class="kicker">1. lépés</p>
    <h3>Válassz egy napot a naptárban</h3>
    <p>Utána pár mezőben leírod, milyen alkalom lesz. Amit a visszahíváskor megbeszélünk:</p>
    <ul>
      <li><svg><use href="#i-check"/></svg><span>hol lesz a rendezvény, és be tud-e állni a kocsi</span></li>
      <li><svg><use href="#i-check"/></svg><span>nagyjából hány vendég jön</span></li>
      <li><svg><use href="#i-check"/></svg><span>mikortól meddig süssünk</span></li>
      <li><svg><use href="#i-check"/></svg><span>melyik ízek legyenek</span></li>
    </ul>
    <p class="note"><svg><use href="#i-phone"/></svg><span>Sürgős? Hívj: <a href="tel:+36703829426">+36 70 382 9426</a></span></p></div>`;
}
function renderForm(){
  const d = new Date(selected+'T12:00'); const b = statusFor(selected);
  const warn = b?.status === 'pending' ? `<p class="note" style="color:#7A4E10"><svg><use href="#i-info"/></svg><span>Erre a napra már van egy egyeztetés alatt álló kérés. Küldd el nyugodtan, visszahívunk.</span></p>` : '';
  const tue = d.getDay() === 2 ? `<p class="note"><svg><use href="#i-info"/></svg><span>Kedd: napközben a piacon vagyunk – esti rendezvényt érdemes kérni, vagy egyeztessük telefonon.</span></p>` : '';
  panel.innerHTML = `
  <div class="form__date"><div class="d"><b>${d.getDate()}</b><small>${MON_S[d.getMonth()]}</small></div><div><h3>${esc(fmtLong(selected))}</h3><p>Rendezvénykérés – nem végleges foglalás</p></div></div>
  ${warn}${tue}
  <form id="bf" novalidate>
    <fieldset class="fs"><legend>Milyen alkalom?</legend><div class="chips">${TYPES.map(t=>`<button type="button" class="chip" data-type="${esc(t)}" aria-pressed="${form.type===t}">${esc(t)}</button>`).join('')}</div></fieldset>
    <div class="row">
      <label class="fld"><span class="lbl">Helyszín (település)</span><input name="place" autocomplete="address-level2" placeholder="pl. Albertirsa" value="${esc(form.place||'')}"></label>
      <label class="fld"><span class="lbl">Várható vendégszám</span><select name="guests">${['Még nem tudom','50 fő alatt','50–100 fő','100–150 fő','150–300 fő','300+ fő'].map(o=>`<option ${form.guests===o?'selected':''}>${o}</option>`).join('')}</select></label>
    </div>
    <div class="row">
      <label class="fld"><span class="lbl">Mikortól kellene a kürtős?</span><select name="time">${['Még nem tudom','Délelőtt','Kora délután','Késő délután','Este','Éjfél körül'].map(o=>`<option ${form.time===o?'selected':''}>${o}</option>`).join('')}</select></label>
      <label class="fld"><span class="lbl">Mennyi ideig?</span><select name="len">${['Még nem tudom','1–2 óra','3–4 óra','Fél nap','Egész nap'].map(o=>`<option ${form.len===o?'selected':''}>${o}</option>`).join('')}</select></label>
    </div>
    <div class="row">
      <label class="fld" id="fName"><span class="lbl">Neved</span><input name="name" autocomplete="name" required value="${esc(form.name||'')}"><span class="err">Kérlek, add meg a neved.</span></label>
      <label class="fld" id="fPhone"><span class="lbl">Telefonszámod</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+36 …" value="${esc(form.phone||'')}"><span class="err">Ezen hívunk vissza – adj meg egy érvényes számot.</span></label>
    </div>
    <fieldset class="fs"><legend>Mikor hívhatunk?</legend><div class="chips">${['Bármikor','Délelőtt','Délután','Este'].map(t=>`<button type="button" class="chip" data-call="${t}" aria-pressed="${form.call===t}">${t}</button>`).join('')}</div></fieldset>
    <label class="fld" style="margin-top:16px"><span class="lbl">Megjegyzés (nem kötelező)</span><textarea name="note" placeholder="pl. udvari lagzi, áram van, a kapun be tud állni a kocsi">${esc(form.note||'')}</textarea></label>
    <div class="form__foot">
      <button class="btn btn--red" type="submit"><svg><use href="#i-arrow"/></svg>Kérés elküldése</button>
      <p class="form__fine">A kérés nem foglal le semmit és nem kötelez semmire. A számodat csak a visszahíváshoz használjuk.</p>
    </div>
  </form>`;
  if (canMove) M.animate(panel.children, {opacity:[0,1], y:[10,0]}, {delay:M.stagger(.04), duration:.35});
  const f = $('#bf');
  f.addEventListener('click', e => {
    const t = e.target.closest('[data-type]'), c = e.target.closest('[data-call]');
    if (t) { form.type = t.dataset.type; $$('[data-type]', f).forEach(x => x.setAttribute('aria-pressed', x === t)); }
    if (c) { form.call = c.dataset.call; $$('[data-call]', f).forEach(x => x.setAttribute('aria-pressed', x === c)); }
  });
  f.addEventListener('input', e => { if (e.target.name) form[e.target.name] = e.target.value; e.target.closest('.fld')?.classList.remove('has-err'); });
  f.addEventListener('change', e => { if (e.target.name) form[e.target.name] = e.target.value; });
  f.addEventListener('submit', e => {
    e.preventDefault();
    const fd = new FormData(f); Object.assign(form, Object.fromEntries(fd));
    let ok = true;
    if (!form.name?.trim()) { $('#fName').classList.add('has-err'); ok = false; }
    if ((form.phone||'').replace(/\D/g,'').length < 9) { $('#fPhone').classList.add('has-err'); ok = false; }
    if (!ok) { f.querySelector('.has-err input')?.focus(); return; }
    const rec = {status:'pending', type:form.type || 'Rendezvény', place:form.place?.trim() || '–', guests:form.guests || 'Még nem tudom', time:form.time || 'Még nem tudom', len:form.len || 'Még nem tudom', name:form.name.trim(), phone:form.phone.trim(), call:form.call, note:(form.note||'').trim(), created:Date.now(), mine:true};
    const day = selected; rec.date = day;
    db[db[day] ? 'x-'+Date.now() : day] = rec;
    selected = null; save(); renderCal(); done(day, rec); renderOwner(true);
  });
}
function done(day, r){
  panel.innerHTML = `<div class="done">
    <div class="done__ic"><svg><use href="#i-check"/></svg></div>
    <h3>Megkaptuk, hamarosan hívunk</h3>
    <p>A kérésedről a tulajdonos most értesítést kapott a telefonjára. Amint tud, visszahív a megadott számon (${esc(r.phone)}). A nap addig „egyeztetés alatt” látszik.</p>
    <div class="done__sum">
      <div><span>Dátum</span><b>${esc(fmtLong(day))}</b></div>
      <div><span>Alkalom</span><b>${esc(r.type)}</b></div>
      <div><span>Helyszín</span><b>${esc(r.place)}</b></div>
      <div><span>Vendégek</span><b>${esc(r.guests)}</b></div>
    </div>
    <div class="done__actions">
      <button class="btn btn--red btn--sm" type="button" id="seeOwner"><svg><use href="#i-phone"/></svg>Nézd meg, mit lát a tulajdonos</button>
      <button class="btn btn--line btn--sm" type="button" id="newReq">Másik nap</button>
    </div>
    <p class="note"><svg><use href="#i-info"/></svg><span>Bemutató: valódi SMS/e-mail most nem megy ki, minden adat csak a te böngésződben marad.</span></p></div>`;
  if (canMove) M.animate('.done__ic', {scale:[.5,1], opacity:[0,1]}, {type:'spring', bounce:.35, duration:.6});
  $('#seeOwner').addEventListener('click', openOwner);
  $('#newReq').addEventListener('click', () => { selected = null; renderCal(); emptyPanel(); });
}

/* ---------- owner view ---------- */
const ow = $('#owner'); let lastFocus = null;
function reqs(){
  return Object.entries(db).map(([k,v]) => ({...v, date: v.date || k, key:k})).filter(r => /^\d{4}-/.test(r.date) && new Date(r.date+'T12:00') >= today).sort((a,b) => (b.status==='pending') - (a.status==='pending') || b.created - a.created);
}
function smsAccept(r){ return `Szia ${esc(r.name.split(' ').pop())}! Visszaigazoljuk: ${esc(fmtLong(r.date))}, ${esc(r.place)} – ott leszünk a kürtőskaláccsal. Kérdés esetén: +36 70 382 9426. Vigyázat Kürtöskalács`; }
function smsDecline(r){ return `Szia! Sajnos ${esc(fmtLong(r.date))} napra nem tudunk menni. Ha jó más nap is, válassz újat a naptárban, vagy hívj: +36 70 382 9426. Vigyázat Kürtöskalács`; }
function renderOwner(fresh){
  const list = reqs(); const pend = list.filter(r => r.status === 'pending');
  const now = new Date();
  $('#phTime').textContent = `${now.getHours()}:${pad(now.getMinutes())}`;
  $('#phDate').textContent = `${DAYS[now.getDay()]}, ${MONTHS[now.getMonth()]} ${now.getDate()}.`;
  $('#phNotifs').innerHTML = pend.slice(0,3).map(r => `<div class="notif"><div class="notif__h"><img src="logo/ikon.svg" alt="">SMS · Vigyázat oldal<span>${r.mine?'most':'3 órája'}</span></div><b>Új rendezvénykérés: ${esc(fmtLong(r.date).split(',')[0])}</b><p>${esc(r.type)}, ${esc(r.place)}, ${esc(r.guests)}. ${esc(r.name)} – hívd: ${esc(r.phone)}</p></div>`).join('') || '<div class="notif"><b>Nincs új kérés</b><p>Küldj egyet a naptárból, és itt megjelenik.</p></div>';
  $('#reqList').innerHTML = list.map(r => {
    const st = r.status === 'pending' ? '<span class="st st--pend">Egyeztetés alatt</span>' : r.status === 'booked' ? '<span class="st st--ok">Foglalt</span>' : '<span class="st st--no">Elutasítva</span>';
    const minta = r.minta ? '<span class="st st--minta">Minta</span>' : (r.mine ? '<span class="st st--mine">A te kérésed</span>' : '');
    const tel = r.phone.replace(/[^\d+]/g,'');
    const act = r.status === 'pending' ? `<div class="req__act">
        <a class="btn btn--line btn--sm" href="tel:${esc(tel)}"><svg><use href="#i-phone"/></svg>Hívás: ${esc(r.phone)}</a>
        <button class="btn btn--red btn--sm" data-acc="${esc(r.key)}"><svg><use href="#i-check"/></svg>Elfogadom</button>
        <button class="btn btn--sm" style="border-color:var(--line);background:#fff" data-dec="${esc(r.key)}">Nem vállalom</button></div>` : '';
    const sms = r.status === 'booked' && !r.minta ? `<div class="req__sms"><small>Az ügyfél ezt az SMS-t kapta</small>${smsAccept(r)}</div>` : r.status === 'declined' ? `<div class="req__sms is-no"><small>Az ügyfél ezt az SMS-t kapta</small>${smsDecline(r)}</div>` : '';
    return `<article class="req" data-k="${esc(r.key)}"><div class="req__h"><h3>${esc(fmtLong(r.date))}</h3><div style="display:flex;gap:6px;flex-wrap:wrap">${minta}${st}</div></div>
      <div class="req__meta"><div><span>Alkalom</span><b>${esc(r.type)}</b></div><div><span>Helyszín</span><b>${esc(r.place)}</b></div><div><span>Vendégek</span><b>${esc(r.guests)}</b></div>
      <div><span>Kezdés</span><b>${esc(r.time)}</b></div><div><span>Időtartam</span><b>${esc(r.len)}</b></div><div><span>Visszahívás</span><b>${esc(r.call || 'Bármikor')}</b></div></div>
      <p class="req__msg"><b>${esc(r.name)}</b> · ${esc(r.phone)}${r.note ? ' – „'+esc(r.note)+'”' : ''}</p>${act}${sms}</article>`;
  }).join('');
  if (fresh && canMove && ow.classList.contains('is-open')) M.animate('.notif', {opacity:[0,1], y:[-14,0]}, {delay:M.stagger(.08), duration:.45});
}
$('#reqList').addEventListener('click', e => {
  const a = e.target.closest('[data-acc]'), d = e.target.closest('[data-dec]');
  if (!a && !d) return;
  const k = (a||d).dataset[a ? 'acc' : 'dec']; const r = db[k]; if (!r) return;
  r.status = a ? 'booked' : 'declined';
  save(); renderCal(); renderOwner();
  const card = $(`.req[data-k="${CSS.escape(k)}"]`) || $('.req');
  if (canMove && card) M.animate(card, {backgroundColor:['#E2F0E7','#FFFFFF']}, {duration:1.2});
});
function openOwner(){
  lastFocus = document.activeElement; renderOwner(); ow.classList.add('is-open'); document.body.style.overflow = 'hidden';
  if (canMove) { M.animate('.ow__panel', {x:['100%','0%']}, {duration:.45, ease:[.22,1,.36,1]}); M.animate('.ow__bg', {opacity:[0,1]}, {duration:.3}); M.animate('.notif', {opacity:[0,1], y:[-14,0]}, {delay:M.stagger(.1,{startDelay:.35}), duration:.45}); }
  $('.ow__x').focus();
}
function closeOwner(){ ow.classList.remove('is-open'); document.body.style.overflow = ''; lastFocus?.focus?.(); }
$('#openOwner').addEventListener('click', openOwner);
$$('[data-close]', ow).forEach(b => b.addEventListener('click', closeOwner));
addEventListener('keydown', e => { if (e.key === 'Escape') { if (ow.classList.contains('is-open')) closeOwner(); if (mnav.classList.contains('is-open')) setMenu(false); } });

renderCal(); emptyPanel();
})();
