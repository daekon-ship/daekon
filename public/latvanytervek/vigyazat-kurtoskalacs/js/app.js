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
  M.animate($$('[data-hero]'), {opacity:[0,1], y:[18,0]}, {delay:M.stagger(.08, {startDelay:.1}), duration:.75, ease});
  M.animate($$('.hk'), {opacity:[0,1], y:[60,0]}, {delay:M.stagger(.12, {startDelay:.35}), duration:.9, ease});
  M.inView('[data-rv]', e => { const el = e.target || e; M.animate(el, {opacity:[0,1], y:[18,0]}, {duration:.75, ease}); }, {amount:0, margin:'0px 0px -10% 0px'});
  M.inView('.fgrid', () => { M.animate($$('.fc__media .k'), {y:[40,0], opacity:[0,1]}, {delay:M.stagger(.08), duration:.8, ease}); }, {amount:.15});
  M.inView('.vfree', () => { M.animate($$('.vfree li'), {opacity:[0,1], scale:[.9,1]}, {delay:M.stagger(.1), duration:.5, ease}); }, {amount:.3});
  /* biztonsági háló: ha bármi miatt nem futna le a beúszás, 2,5 mp múlva minden látható */
  setTimeout(() => $$('[data-rv],[data-hero],.hk,.fc__media .k,.vfree li').forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight && +getComputedStyle(el).opacity < .05) { el.style.opacity = 1; el.style.transform = 'none'; } }), 2500);
}

/* next market day (keddenként) */
(function(){
  const t = new Date(); t.setHours(0,0,0,0);
  const d = new Date(t); const add = (2 - d.getDay() + 7) % 7; d.setDate(d.getDate() + add);
  if ($('#nextDay')) $('#nextDay').textContent = d.getDate();
  if ($('#nextMon')) $('#nextMon').textContent = MON_S[d.getMonth()];
  $('#nextTitle').textContent = add === 0 ? 'Ma piacnap van!' : (add === 1 ? 'Holnap piacnap' : 'Kedden a piacon');
  $('#nextText').textContent = add === 0 ? 'Albertirsa, a piacon' : `Legközelebb: ${MONTHS[d.getMonth()]} ${d.getDate()}., Albertirsa`;
})();

/* ---------- mobile sticky bar: hide over booking form, contact & when typing ---------- */
const mbar = $('#mbar'), heroCtas = $('.hero__ctas');
const hideZones = new Set();
const updBar = () => { const pastHero = heroCtas.getBoundingClientRect().bottom < 0; mbar.classList.toggle('is-hidden', !pastHero || hideZones.size > 0); };
const mio = new IntersectionObserver(es => { es.forEach(e => e.isIntersecting ? hideZones.add(e.target) : hideZones.delete(e.target)); updBar(); }, {threshold:0});
[$('#bookPanel'), $('.contact__ctas'), $('.ftr'), $('.ev__ctas'), $('.ownerbar')].forEach(el => el && mio.observe(el));
addEventListener('scroll', updBar, {passive:true}); updBar();

/* ---------- data (demo, localStorage) ---------- */
const KEY = 'vk-latvanyterv-v2';
const today = new Date(); today.setHours(0,0,0,0);
/* db.marks: a tulaj által foglaltnak jelölt napok; db.reqs: beérkezett kérések */
function seed(){
  const sats = []; const d = new Date(today); d.setDate(d.getDate()+1);
  while (sats.length < 8) { if (d.getDay() === 6) sats.push(iso(d)); d.setDate(d.getDate()+1); }
  return {
    marks: {[sats[1]]:'booked', [sats[4]]:'booked'},
    reqs: [{id:'m1', minta:true, status:'new', date:sats[6], type:'Céges nap', place:'Monor', guests:'50–100 fő', name:'Minta Kft.', phone:'+36 20 000 0000', note:'Áram van, a parkolóba be tud állni a kocsi.', created:Date.now()-36e5*3}]
  };
}
let db;
try { db = JSON.parse(localStorage.getItem(KEY)) || seed(); } catch(e) { db = seed(); }
if (!db.marks || !db.reqs) db = seed();
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(db)); } catch(e) {} };
save();

/* ---------- calendar ---------- */
function statusFor(day){
  if (db.marks[day] === 'booked') return {status:'booked'};
  if (db.reqs.some(r => r.date === day && r.status === 'new')) return {status:'pending'};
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
    <h3>Bökj rá egy napra</h3>
    <p>A szabad napok közül választhatsz. Utána pár adat, és egy gombnyomással fel is hívhatsz minket. A telefonban ezeket beszéljük meg:</p>
    <ul>
      <li><svg><use href="#i-check"/></svg><span>hol lesz a rendezvény, és be tud-e állni a kocsi</span></li>
      <li><svg><use href="#i-check"/></svg><span>nagyjából hány vendég jön</span></li>
      <li><svg><use href="#i-check"/></svg><span>mikortól meddig süssünk</span></li>
      <li><svg><use href="#i-check"/></svg><span>melyik ízek legyenek</span></li>
    </ul>
    <p class="note"><svg><use href="#i-phone"/></svg><span>Sürgős? <a href="tel:+36703829426">Hívj minket</a></span></p></div>`;
}
function renderForm(){
  const d = new Date(selected+'T12:00'); const b = statusFor(selected);
  const warn = b?.status === 'pending' ? `<p class="note" style="color:#7A4E10"><svg><use href="#i-info"/></svg><span>Erre a napra már érdeklődött valaki. Küldd el nyugodtan, megbeszéljük.</span></p>` : '';
  const tue = d.getDay() === 2 ? `<p class="note"><svg><use href="#i-info"/></svg><span>Kedden napközben a piacon vagyunk, erre a napra esti rendezvényt tudunk vállalni.</span></p>` : '';
  panel.innerHTML = `
  <div class="form__date"><div class="d"><b>${d.getDate()}</b><small>${MON_S[d.getMonth()]}</small></div><div><h3>${esc(fmtLong(selected))}</h3><p>Ez a nap még szabad</p></div></div>
  ${warn}${tue}
  <form id="bf" novalidate>
    <fieldset class="fs"><legend>Milyen alkalom?</legend><div class="chips">${TYPES.map(t=>`<button type="button" class="chip" data-type="${esc(t)}" aria-pressed="${form.type===t}">${esc(t)}</button>`).join('')}</div></fieldset>
    <div class="row">
      <label class="fld"><span class="lbl">Hol lesz? (település)</span><input name="place" autocomplete="address-level2" placeholder="pl. Albertirsa" value="${esc(form.place||'')}"></label>
      <label class="fld"><span class="lbl">Hány vendég?</span><select name="guests">${['Még nem tudom','50 fő alatt','50–100 fő','100–150 fő','150–300 fő','300+ fő'].map(o=>`<option ${form.guests===o?'selected':''}>${o}</option>`).join('')}</select></label>
    </div>
    <div class="row">
      <label class="fld" id="fName"><span class="lbl">Neved</span><input name="name" autocomplete="name" required value="${esc(form.name||'')}"><span class="err">Írd be a neved.</span></label>
      <label class="fld" id="fPhone"><span class="lbl">Telefonszámod</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="+36 …" value="${esc(form.phone||'')}"><span class="err">Adj meg egy telefonszámot.</span></label>
    </div>
    <label class="fld" style="margin-top:14px"><span class="lbl">Megjegyzés (nem kötelező)</span><textarea name="note" placeholder="pl. udvari lagzi, este 10-től kellene">${esc(form.note||'')}</textarea></label>
    <div class="form__foot">
      <button class="btn btn--red" type="submit"><svg><use href="#i-arrow"/></svg>Lefoglalom a napot</button>
      <p class="form__fine">A következő lépésben egy gombnyomással fel is hívhatsz minket. Fizetni most nem kell.</p>
    </div>
  </form>`;
  if (canMove) M.animate(panel.children, {opacity:[0,1], y:[10,0]}, {delay:M.stagger(.04), duration:.35});
  const f = $('#bf');
  f.addEventListener('click', e => {
    const t = e.target.closest('[data-type]');
    if (t) { form.type = t.dataset.type; $$('[data-type]', f).forEach(x => x.setAttribute('aria-pressed', x === t)); }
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
    const rec = {id:'r'+Date.now(), status:'new', date:selected, type:form.type || 'Rendezvény', place:form.place?.trim() || '–', guests:form.guests || 'Még nem tudom', name:form.name.trim(), phone:form.phone.trim(), note:(form.note||'').trim(), created:Date.now(), mine:true};
    db.reqs.unshift(rec);
    const day = selected; selected = null; save(); renderCal(); done(day, rec); renderOwner();
  });
}
function done(day, r){
  panel.innerHTML = `<div class="done">
    <div class="done__ic"><svg><use href="#i-check"/></svg></div>
    <h3>Félretettük neked a napot</h3>
    <p>${esc(fmtLong(day))} – ${esc(r.type)}${r.place !== '–' ? ', ' + esc(r.place) : ''}. Most már csak egy rövid telefon kell, és mindent megbeszélünk.</p>
    <a class="btn btn--red done__call" href="tel:+36703829426"><svg><use href="#i-phone"/></svg>Felhívom most</a>
    <p class="done__alt">Most nem jó? Nem baj: a kérésed megjött hozzánk e-mailben, és mi hívunk vissza a ${esc(r.phone)} számon.</p>
    <button class="btn btn--line btn--sm" type="button" id="newReq">Másik napot nézek</button>
    <p class="note"><svg><use href="#i-info"/></svg><span>Bemutató: most nem megy ki e-mail, az adatok csak a te böngésződben maradnak. A tulajdonosi nézetben megnézheted, mit lát a tulaj.</span></p></div>`;
  if (canMove) M.animate('.done__ic', {scale:[.5,1], opacity:[0,1]}, {type:'spring', bounce:.35, duration:.6});
  $('#newReq').addEventListener('click', () => { selected = null; renderCal(); emptyPanel(); });
}

/* ---------- owner view: napok jelölése + beérkezett kérések ---------- */
const ow = $('#owner'); let lastFocus = null;
let oView = new Date(minMonth);
function renderAdminCal(){
  $('#aTitle').textContent = `${oView.getFullYear()}. ${MONTHS[oView.getMonth()]}`;
  $('#aPrev').disabled = oView <= minMonth; $('#aNext').disabled = oView >= maxMonth;
  const lead = (new Date(oView).getDay()+6)%7, dim = new Date(oView.getFullYear(), oView.getMonth()+1, 0).getDate();
  let h = '';
  for (let i=0;i<lead;i++) h += '<span class="day is-empty" aria-hidden="true"></span>';
  for (let n=1;n<=dim;n++){
    const d = new Date(oView.getFullYear(), oView.getMonth(), n), k = iso(d), past = d < today;
    const st = statusFor(k)?.status; const cls = ['day'];
    if (st === 'booked') cls.push('is-booked'); else if (st === 'pending') cls.push('is-pending');
    if (+d === +today) cls.push('is-today');
    h += `<button type="button" class="${cls.join(' ')}" data-a="${k}" ${past?'disabled':''} aria-pressed="${st==='booked'}" aria-label="${esc(fmtLong(k))}: ${st==='booked'?'foglalt':'szabad'} – koppints a váltáshoz">${n}${st==='pending'?'<i></i>':''}</button>`;
  }
  $('#aGrid').innerHTML = h;
}
function mailPreview(r){
  return `<details class="req__mail"><summary>Így jön meg e-mailben</summary><div><small>Tárgy</small><b>Új foglalás: ${esc(fmtLong(r.date).split(',')[0])} – ${esc(r.type)}</b><p>${esc(r.name)} lefoglalná ezt a napot: ${esc(fmtLong(r.date))}.<br>Alkalom: ${esc(r.type)} · Helyszín: ${esc(r.place)} · Vendégek: ${esc(r.guests)}<br>Telefon: ${esc(r.phone)}${r.note?'<br>Megjegyzés: '+esc(r.note):''}</p></div></details>`;
}
function renderOwner(){
  renderAdminCal();
  const list = db.reqs.filter(r => new Date(r.date+'T12:00') >= today);
  const nNew = list.filter(r => r.status === 'new').length;
  $('#reqCount').textContent = nNew ? `${nNew} új` : 'nincs új';
  $('#reqList').innerHTML = list.length ? list.map(r => {
    const st = r.status === 'new' ? '<span class="st st--pend">Új – hívd vissza</span>' : r.status === 'booked' ? '<span class="st st--ok">Lefoglalva</span>' : '<span class="st st--no">Nem vállaltad</span>';
    const tag = r.minta ? '<span class="st st--minta">Minta</span>' : (r.mine ? '<span class="st st--mine">A te próbád</span>' : '');
    const tel = r.phone.replace(/[^\d+]/g,'');
    const act = r.status === 'new' ? `<div class="req__act">
        <a class="btn btn--red btn--sm" href="tel:${esc(tel)}"><svg><use href="#i-phone"/></svg>Visszahívom</a>
        <button class="btn btn--ink btn--sm" data-acc="${esc(r.id)}"><svg><use href="#i-check"/></svg>Lefoglalom</button>
        <button class="btn btn--sm btn--ghost" data-dec="${esc(r.id)}">Nem vállalom</button></div>` : '';
    return `<article class="req" data-k="${esc(r.id)}"><div class="req__h"><h3>${esc(fmtLong(r.date))}</h3><div class="req__tags">${tag}${st}</div></div>
      <div class="req__meta"><div><span>Alkalom</span><b>${esc(r.type)}</b></div><div><span>Helyszín</span><b>${esc(r.place)}</b></div><div><span>Vendégek</span><b>${esc(r.guests)}</b></div></div>
      <p class="req__msg"><b>${esc(r.name)}</b> · ${esc(r.phone)}${r.note ? ' – „'+esc(r.note)+'”' : ''}</p>${act}${mailPreview(r)}</article>`;
  }).join('') : '<p class="req__none">Még nincs kérés. Küldj egyet a naptárból, és itt megjelenik.</p>';
}
$('#aGrid').addEventListener('click', e => {
  const b = e.target.closest('[data-a]'); if (!b || b.disabled) return;
  const k = b.dataset.a;
  if (db.marks[k] === 'booked') delete db.marks[k]; else db.marks[k] = 'booked';
  save(); renderCal(); renderOwner();
  const nb = $(`[data-a="${k}"]`); if (canMove && nb) M.animate(nb, {scale:[.86,1]}, {type:'spring', bounce:.4, duration:.4});
});
$('#aPrev').addEventListener('click', () => { if (oView > minMonth) { oView.setMonth(oView.getMonth()-1); renderAdminCal(); } });
$('#aNext').addEventListener('click', () => { if (oView < maxMonth) { oView.setMonth(oView.getMonth()+1); renderAdminCal(); } });
$('#reqList').addEventListener('click', e => {
  const a = e.target.closest('[data-acc]'), d = e.target.closest('[data-dec]');
  if (!a && !d) return;
  const r = db.reqs.find(x => x.id === (a||d).dataset[a ? 'acc' : 'dec']); if (!r) return;
  r.status = a ? 'booked' : 'declined';
  if (a) db.marks[r.date] = 'booked';
  save(); renderCal(); renderOwner();
  const card = $(`.req[data-k="${CSS.escape(r.id)}"]`);
  if (canMove && card) M.animate(card, {backgroundColor:['#E2F0E7','#FFFFFF']}, {duration:1.2});
});
function openOwner(){
  lastFocus = document.activeElement; renderOwner(); ow.classList.add('is-open'); document.body.style.overflow = 'hidden';
  if (canMove) { M.animate('.ow__panel', {x:['100%','0%']}, {duration:.45, ease:[.22,1,.36,1]}); M.animate('.ow__bg', {opacity:[0,1]}, {duration:.3}); }
  $('.ow__x').focus();
}
function closeOwner(){ ow.classList.remove('is-open'); document.body.style.overflow = ''; lastFocus?.focus?.(); }
$('#openOwner').addEventListener('click', openOwner);
$$('[data-close]', ow).forEach(b => b.addEventListener('click', closeOwner));
addEventListener('keydown', e => { if (e.key === 'Escape') { if (ow.classList.contains('is-open')) closeOwner(); if (mnav.classList.contains('is-open')) setMenu(false); } });

renderCal(); emptyPanel();
})();
