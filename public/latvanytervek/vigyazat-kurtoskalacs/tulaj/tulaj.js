/* Vigyázat Kürtöskalács – tulajdonosi felület (DAEKON látványterv).
   Látványterv: a jelszó és az adatok a böngészőben vannak; éles oldalon szerveroldali belépés és adatbázis kell. */
(function(){
'use strict';
const M = window.Motion || null;
const canMove = !!(M && !matchMedia('(prefers-reduced-motion: reduce)').matches);
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const esc = v => String(v ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pad = n => String(n).padStart(2,'0');
const iso = d => `${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const MONTHS = ['január','február','március','április','május','június','július','augusztus','szeptember','október','november','december'];
const DAYS = ['vasárnap','hétfő','kedd','szerda','csütörtök','péntek','szombat'];
const fmtLong = s => { const d = new Date(s+'T12:00'); return `${d.getFullYear()}. ${MONTHS[d.getMonth()]} ${d.getDate()}., ${DAYS[d.getDay()]}`; };
const fmtShort = s => { const d = new Date(s+'T12:00'); return `${MONTHS[d.getMonth()]} ${d.getDate()}.`; };
const ago = t => { const m = Math.round((Date.now()-t)/6e4); return m < 1 ? 'most' : m < 60 ? `${m} perce` : m < 1440 ? `${Math.round(m/60)} órája` : `${Math.round(m/1440)} napja`; };

/* ugyanaz az adat, mint a nyilvános oldalon */
const KEY = 'vk-latvanyterv-v3';
const today = new Date(); today.setHours(0,0,0,0);
function seed(){
  const sats = []; const d = new Date(today); d.setDate(d.getDate()+1);
  while (sats.length < 8) { if (d.getDay() === 6) sats.push(iso(d)); d.setDate(d.getDate()+1); }
  return {
    marks: {[sats[0]]:'booked', [sats[2]]:'booked', [sats[5]]:'booked'},
    reqs: [{id:'m1', minta:true, status:'new', date:sats[6], type:'Céges nap', place:'Monor', guests:'50–100 fő', name:'Minta Kft.', phone:'+36 20 000 0000', note:'Áram van, a parkolóba be tud állni a kocsi.', created:Date.now()-36e5*3}]
  };
}
let db;
const load = () => { try { db = JSON.parse(localStorage.getItem(KEY)) || seed(); } catch(e) { db = seed(); } if (!db.marks || !db.reqs) db = seed(); };
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(db)); } catch(e) {} };
load(); save();

/* ---------- belépés (látványterv: jelszó = kurtos) ---------- */
const SKEY = 'vk-tulaj-belepve';
const login = $('#login'), app = $('#app');
function showApp(){ login.hidden = true; app.hidden = false; render(); if (canMove) M.animate('.amain > *', {opacity:[0,1], y:[14,0]}, {delay:M.stagger(.08), duration:.5}); }
$('#loginForm').addEventListener('submit', e => {
  e.preventDefault();
  const v = e.target.pw.value.trim().toLowerCase();
  if (v === 'kurtos') { try { sessionStorage.setItem(SKEY,'1'); } catch(_) {} showApp(); }
  else { $('#fPw').classList.add('has-err'); e.target.pw.select(); if (canMove) M.animate('.login__box', {x:[0,-8,8,-5,5,0]}, {duration:.4}); }
});
$('#loginForm').addEventListener('input', () => $('#fPw').classList.remove('has-err'));
$('#logout').addEventListener('click', () => { try { sessionStorage.removeItem(SKEY); } catch(_) {} app.hidden = true; login.hidden = false; $('#loginForm').reset(); });

/* ---------- toast ---------- */
let tt; const toast = msg => { const t = $('#toast'); t.textContent = msg; t.classList.add('is-on'); clearTimeout(tt); tt = setTimeout(() => t.classList.remove('is-on'), 2600); };

/* ---------- statisztika ---------- */
const st = day => db.marks[day] === 'booked' ? 'booked' : (db.reqs.some(r => r.date === day && r.status === 'new') ? 'pending' : null);
function renderStats(){
  const h = new Date().getHours();
  const n = new Date(); $('#hello').innerHTML = `${h < 10 ? 'Jó reggelt!' : h < 18 ? 'Jó napot!' : 'Jó estét!'}<small>${n.getFullYear()}. ${MONTHS[n.getMonth()]} ${n.getDate()}., ${DAYS[n.getDay()]}</small>`;
  const upcoming = db.reqs.filter(r => new Date(r.date+'T12:00') >= today);
  $('#sNew').textContent = upcoming.filter(r => r.status === 'new').length;
  const in30 = new Date(today); in30.setDate(in30.getDate()+30);
  const bookedDays = Object.keys(db.marks).filter(k => db.marks[k] === 'booked' && new Date(k+'T12:00') >= today).sort();
  $('#sBooked').textContent = bookedDays.filter(k => new Date(k+'T12:00') <= in30).length;
  $('#sNext').textContent = bookedDays[0] ? (()=>{const d=new Date(bookedDays[0]+'T12:00');return `${MONTHS[d.getMonth()].slice(0,3)}. ${d.getDate()}.`;})() : '–';
}

/* ---------- kérések ---------- */
let filter = 'new';
$$('.tab').forEach(t => t.addEventListener('click', () => { filter = t.dataset.f; $$('.tab').forEach(x => x.setAttribute('aria-pressed', x === t)); renderReqs(); }));
function mailPreview(r){
  return `<details class="req__mail"><summary>E-mail, amit erről kaptál</summary><div><small>Tárgy</small><b>Új foglalás: ${esc(fmtShort(r.date))} – ${esc(r.type)}</b><p>${esc(r.name)} lefoglalná ezt a napot: ${esc(fmtLong(r.date))}.<br>Alkalom: ${esc(r.type)} · Helyszín: ${esc(r.place)} · Vendégek: ${esc(r.guests)}<br>Telefon: ${esc(r.phone)}${r.note?'<br>Megjegyzés: '+esc(r.note):''}</p></div></details>`;
}
function renderReqs(){
  let list = db.reqs.filter(r => new Date(r.date+'T12:00') >= today);
  if (filter !== 'all') list = list.filter(r => r.status === filter);
  list.sort((a,b) => filter === 'new' ? b.created - a.created : a.date.localeCompare(b.date));
  const empty = {new:'Nincs új kérés. Ha valaki foglal az oldalon, itt jelenik meg, és e-mailt is kapsz róla.', booked:'Még nincs lefoglalt kérés.', all:'Még nem jött kérés.'}[filter];
  $('#reqList').innerHTML = list.length ? list.map(r => {
    const badge = r.status === 'new' ? '<span class="st st--pend">Új</span>' : r.status === 'booked' ? '<span class="st st--ok">Lefoglalva</span>' : '<span class="st st--no">Nem vállaltad</span>';
    const tag = r.minta ? '<span class="st st--minta">Példa</span>' : '';
    const tel = r.phone.replace(/[^\d+]/g,'');
    const act = r.status === 'new' ? `<div class="req__act">
        <a class="btn btn--red btn--sm" href="tel:${esc(tel)}"><svg><use href="#i-phone"/></svg>Visszahívom</a>
        <button class="btn btn--ink btn--sm" data-acc="${esc(r.id)}"><svg><use href="#i-check"/></svg>Lefoglalom</button>
        <button class="req__no" data-dec="${esc(r.id)}">Nem vállalom</button></div>`
      : `<div class="req__act"><a class="btn btn--line btn--sm" href="tel:${esc(tel)}"><svg><use href="#i-phone"/></svg>Hívás</a>${r.status==='booked'?`<button class="btn btn--sm btn--ghost" data-undo="${esc(r.id)}">Foglalás törlése</button>`:''}</div>`;
    return `<article class="req" data-k="${esc(r.id)}"><div class="req__h"><h3>${esc(fmtLong(r.date))}</h3><div class="req__tags">${tag}${badge}</div></div>
      <div class="req__meta"><div><span>Alkalom</span><b>${esc(r.type)}</b></div><div><span>Helyszín</span><b>${esc(r.place)}</b></div><div><span>Vendégek</span><b>${esc(r.guests)}</b></div></div>
      <p class="req__msg"><b>${esc(r.name)}</b> · ${esc(r.phone)} · <span class="req__ago">${esc(ago(r.created))}</span>${r.note ? '<br>„'+esc(r.note)+'”' : ''}</p>${act}${mailPreview(r)}</article>`;
  }).join('') : `<p class="req__none">${empty}</p>`;
}
$('#reqList').addEventListener('click', e => {
  const a = e.target.closest('[data-acc]'), d = e.target.closest('[data-dec]'), u = e.target.closest('[data-undo]');
  const el = a || d || u; if (!el) return;
  const r = db.reqs.find(x => x.id === (a ? el.dataset.acc : d ? el.dataset.dec : el.dataset.undo)); if (!r) return;
  if (a) { r.status = 'booked'; db.marks[r.date] = 'booked'; toast(`Lefoglalva: ${fmtShort(r.date)}. A weboldalon már foglaltnak látszik.`); }
  if (d) { r.status = 'declined'; toast('Rendben, nem vállalod.'); }
  if (u) { r.status = 'new'; delete db.marks[r.date]; toast('Foglalás törölve, a nap újra szabad.'); }
  save(); render();
});

/* ---------- naptár ---------- */
const minMonth = new Date(today.getFullYear(), today.getMonth(), 1), maxMonth = new Date(today.getFullYear(), today.getMonth()+12, 1);
let view = new Date(minMonth);
function renderCal(){
  $('#aTitle').textContent = `${view.getFullYear()}. ${MONTHS[view.getMonth()]}`;
  $('#aPrev').disabled = view <= minMonth; $('#aNext').disabled = view >= maxMonth;
  const lead = (new Date(view).getDay()+6)%7, dim = new Date(view.getFullYear(), view.getMonth()+1, 0).getDate();
  let h = '';
  for (let i=0;i<lead;i++) h += '<span class="day is-empty" aria-hidden="true"></span>';
  for (let n=1;n<=dim;n++){
    const d = new Date(view.getFullYear(), view.getMonth(), n), k = iso(d), past = d < today, s = st(k), cls = ['day'];
    if (s === 'booked') cls.push('is-booked'); else if (s === 'pending') cls.push('is-pending');
    if (+d === +today) cls.push('is-today');
    h += `<button type="button" class="${cls.join(' ')}" data-a="${k}" ${past?'disabled':''} aria-pressed="${s==='booked'}" aria-label="${esc(fmtLong(k))}: ${s==='booked'?'foglalt':'szabad'}">${n}${s==='pending'?'<i></i>':''}</button>`;
  }
  $('#aGrid').innerHTML = h;
}
$('#aGrid').addEventListener('click', e => {
  const b = e.target.closest('[data-a]'); if (!b || b.disabled) return;
  const k = b.dataset.a;
  if (db.marks[k] === 'booked') { delete db.marks[k]; toast(`${fmtShort(k)} újra szabad.`); } else { db.marks[k] = 'booked'; toast(`${fmtShort(k)} foglaltnak jelölve.`); }
  save(); render();
  const nb = $(`[data-a="${k}"]`); if (canMove && nb) M.animate(nb, {scale:[.86,1]}, {type:'spring', bounce:.4, duration:.4});
});
$('#aPrev').addEventListener('click', () => { if (view > minMonth) { view.setMonth(view.getMonth()-1); renderCal(); } });
$('#aNext').addEventListener('click', () => { if (view < maxMonth) { view.setMonth(view.getMonth()+1); renderCal(); } });

function render(){ renderStats(); renderReqs(); renderCal(); }
/* ha a másik fülön (weboldal) új foglalás jön, frissüljön */
addEventListener('storage', e => { if (e.key === KEY) { load(); render(); toast('Új foglalás érkezett.'); } });

let logged = false; try { logged = sessionStorage.getItem(SKEY) === '1'; } catch(_) {}
if (logged) showApp(); else { login.hidden = false; $('#loginForm').pw.focus(); }
})();
