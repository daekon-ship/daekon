/* HONOSÍTÁS A-tól Z-ig – látványterv V1.1 | DAEKON
   Bemutató: semmilyen adatot nem küld, nem tárol, nem naplóz; nincs követőkód.
   A CSP (connect-src 'none', form-action 'none') és a JS nélkül zárolt mezők
   JavaScript-hiba esetén is kizárják az adatküldést. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const D = window.HAZ || {};
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const M = window.Motion;
  const motionOk = !!(M && !reduce);
  if (motionOk) root.classList.add("motion-ok");
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* ---------- 1. Központi adatok ---------- */
  const ICONS = {
    honositas: '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 14l2 2 4-4"/>',
    forgalomba: '<rect x="2.5" y="7" width="19" height="10" rx="1.5"/><path d="M6 7v10"/><path d="M9.5 12h8"/>',
    regado: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9.5 14.5l5-5"/><circle cx="9.5" cy="9.5" r=".9"/><circle cx="14.5" cy="14.5" r=".9"/>',
    muszaki: '<path d="M4 16a8 8 0 1 1 16 0"/><path d="M12 16l4-5"/><path d="M4 16h2M18 16h2M12 8V6"/>',
    eredetiseg: '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/><path d="M8 10.5h5"/>',
    kormanyablak: '<path d="M3 10l9-6 9 6"/><path d="M5 10v9M9.5 10v9M14.5 10v9M19 10v9"/><path d="M3 20h18"/>',
    kereskedelem: '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M18 12v3M21 12v2"/>',
    teljes: '<path d="M4 18h16"/><path d="M6 18l4-12h4l4 12"/><path d="M12 8v2M12 13v2"/>',
    vamolas: '<path d="M3 9l9-5 9 5v10H3z"/><path d="M8 19v-6h8v6"/><path d="M8 16h8"/>',
    atiras: '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
    rendszam: '<rect x="2.5" y="7" width="19" height="10" rx="1.5"/><path d="M6 7v10"/><path d="M15 10l-4 4M11 10l4 4"/>'
  };
  const icon = (id) => `<svg viewBox="0 0 24 24" aria-hidden="true">${ICONS[id] || ICONS.honositas}</svg>`;
  const list = $("#svc-list");
  if (list && Array.isArray(D.services)) {
    list.innerHTML = D.services.map((s, i) =>
      `<li class="svc__item${s.lead ? " svc__item--lead" : ""}"><span class="svc__ico">${icon(s.id)}</span><span class="mono svc__n">${String(i + 1).padStart(2, "0")}</span>` +
      `<h3>${esc(s.title)}${s.lead ? ' <span class="svc__badge">Fő szolgáltatás</span>' : ""}</h3><div class="svc__body"><p>${esc(s.text)}</p>` +
      (Array.isArray(s.tags) ? `<ul class="svc__tags">${s.tags.map((t) => `<li>${esc(t)}</li>`).join("")}</ul>` : "") + `</div></li>`
    ).join("");
  }
  if (D.servicesConfirmed) $$('[data-unconfirmed="szolgaltatas"]').forEach((n) => n.remove());
  if (D.email) $$(".js-email").forEach((a) => { a.href = "mailto:" + D.email; a.textContent = D.email; });
  const phoneDd = $("#phone-dd");
  if (phoneDd && D.phone) phoneDd.innerHTML = `<a href="tel:${esc(D.phone.replace(/[^\d+]/g, ""))}">${esc(D.phone)}</a>`;

  /* Logókoncepció kipróbálása: index.html?logo=1…5 (csak bemutató) */
  const LOGOS = { 1: "import", 2: "negyzetes-tabla", 3: "rendszam-szovedjegy", 4: "ut", 5: "pontsor", 6: "ekezet", 7: "h-tabla", 8: "okmany", 9: "atlepes", 10: "emblema" };
  const lp = new URLSearchParams(location.search).get("logo");
  if (LOGOS[lp]) {
    const nn = String(lp).padStart(2, "0"); const f = `arculat/v2/logo-${nn}-${LOGOS[lp]}-sotet.svg`;
    $$(".brand").forEach((b) => { b.innerHTML = `<img class="brand__img" src="${f}" alt="HONOSÍTÁS A-tól Z-ig">`; });
    const fb = $(".ftr__logo"); if (fb) fb.outerHTML = `<img class="brand__img brand__img--ftr" src="${f}" alt="">`;
    const ic = $('link[rel="icon"]'); if (ic) ic.href = `arculat/v2/jel-${nn}-${LOGOS[lp]}.svg`;
    $$('a[href^="#"]').forEach((a) => { if (a.closest(".brand")) a.href = "?logo=" + lp + "#fooldal"; });
  }

  /* ---------- 2. Fejléc, mobilmenü, aktív menüpont ---------- */
  const burger = $("#burger"), nav = $("#nav"), hdrEl = $("#hdr");
  const setMenu = (open) => {
    if (open) nav.style.top = Math.max(0, hdrEl.getBoundingClientRect().bottom) + "px";
    burger.setAttribute("aria-expanded", String(open));
    $(".sr", burger).textContent = open ? "Menü bezárása" : "Menü megnyitása";
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
  };
  burger.addEventListener("click", () => setMenu(burger.getAttribute("aria-expanded") !== "true"));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav.classList.contains("is-open")) { setMenu(false); burger.focus(); }
  });
  matchMedia("(min-width: 1101px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

  const links = $$('.nav a[href^="#"]');
  const secs = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
  const io = new IntersectionObserver((ents) => {
    ents.forEach((en) => {
      if (!en.isIntersecting) return;
      links.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + en.target.id));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  secs.forEach((s) => io.observe(s));

  /* Mobil hívássáv: mindig látható (a CSS kezeli, nincs görgetésfüggő elrejtés). */
  document.body.classList.add("mbar-on");

  /* ---------- 3. Dokumentumlista: EGT / harmadik ország ---------- */
  const segBtns = $$(".seg button");
  const flash = (li) => { li.classList.remove("is-new"); void li.offsetWidth; li.classList.add("is-new"); };
  const setOrigin = (btn) => {
    segBtns.forEach((b) => { const on = b === btn; b.setAttribute("aria-checked", String(on)); b.tabIndex = on ? 0 : -1; });
    const non = btn.dataset.origin === "non";
    $$(".only-non").forEach((li) => { li.hidden = !non; if (non) flash(li); });
    $$(".only-egt").forEach((li) => { li.hidden = non; if (!non) flash(li); });
  };
  segBtns.forEach((b, i) => {
    b.tabIndex = b.getAttribute("aria-checked") === "true" ? 0 : -1;
    b.addEventListener("click", () => setOrigin(b));
    b.addEventListener("keydown", (e) => {
      if (!["ArrowRight", "ArrowLeft", "ArrowDown", "ArrowUp"].includes(e.key)) return;
      e.preventDefault();
      const n = segBtns[(i + (e.key === "ArrowRight" || e.key === "ArrowDown" ? 1 : segBtns.length - 1)) % segBtns.length];
      setOrigin(n); n.focus();
    });
  });

  /* ---------- 7. Mozgás (Motion) ---------- */
  const route = $(".route__list");
  if (!motionOk) { if (route) route.style.setProperty("--p", 1); return; }
  const { animate, inView, scroll, stagger } = M;
  const ease = [.22, .8, .24, 1];

  /* 7a. Nyitóblokk: az autó és a külföldi rendszám azonnal látszik; a fénycsík egyszer végigfut,
     a címkék előtűnnek, a magyar rendszám „ráfordul” – kb. 1,5 s alatt kész. */
  animate([".hero .eyebrow", ".hero__title", ".hero__lead", ".hero__ctas", ".hero__facts"].map((s) => $(s)).filter(Boolean),
    { opacity: [0, 1], transform: ["translateY(12px)", "translateY(0px)"] }, { duration: .55, delay: stagger(.06), ease });
  /* Térkép: a háttér előtűnik, Magyarország „kiemelkedik”, az útvonalak sorban kirajzolódnak, majd
     egy fénypont felváltva végigfut rajtuk – a külföldi rendszám országjele ehhez igazodik. */
  const map = $(".map");
  if (map) {
    const base = $(".map__base"), huG = $(".map__hu"), rts = $$(".rt"), chips = $$(".cc"), lbl = $(".map__hu-label"), pin = $(".map__pin");
    animate(base, { opacity: [0, 1] }, { duration: 1.1 });
    animate(huG, { opacity: [0, 1], transform: ["translateY(16px)", "translateY(0px)"] }, { duration: .9, delay: .15, ease });
    if (lbl) animate(lbl, { opacity: [0, 1] }, { duration: .5, delay: .7 });
    if (pin) { pin.style.opacity = "0"; animate(pin, { opacity: [0, 1] }, { duration: .4, delay: .6 }); }
    rts.forEach((g, i) => {
      const rev = g.querySelector(".rt__rev"), head = g.querySelector(".rt__head"), o = g.querySelector(".rt__o");
      const chip = chips[i], d = .55 + i * .11;
      rev.style.strokeDashoffset = "1";
      const wa = rev.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 1050, delay: d * 1000, easing: "cubic-bezier(.45,.05,.25,1)", fill: "forwards" });
      wa.onfinish = () => { rev.style.strokeDashoffset = "0"; };
      head.setAttribute("opacity", "0"); animate(head, { opacity: [0, 1] }, { duration: .3, delay: d + .95 });
      if (o) { o.setAttribute("opacity", "0"); animate(o, { opacity: [0, 1] }, { duration: .3, delay: d }); }
      if (chip) chip.animate([{ opacity: 0, scale: .6 }, { opacity: 1, scale: 1 }], { duration: 400, delay: d * 1000, easing: "cubic-bezier(.22,.8,.24,1)", fill: "backwards" });
    });
    const NS = "http://www.w3.org/2000/svg", band = $(".plate--eu .plate__band b"), euTxt = $(".plate--eu");
    const pk = document.createElementNS(NS, "circle"); pk.setAttribute("r", "4.5"); pk.setAttribute("class", "pk"); pk.setAttribute("opacity", "0");
    $(".map__routes").appendChild(pk);
    let k = 0, timer = 0, running = false;
    const step = () => {
      const g = rts[k % rts.length], path = g.querySelector(".rt__line"), code = g.dataset.code;
      rts.forEach((r) => r.classList.toggle("is-on", r === g));
      chips.forEach((c) => c.classList.toggle("is-on", c.dataset.code === code));
      if (band && code.length <= 2 && code !== "CH") {
        animate(euTxt, { transform: ["scale(.86) rotateX(0deg)", "scale(.86) rotateX(90deg)", "scale(.86) rotateX(0deg)"] }, { duration: .5 });
        setTimeout(() => { band.textContent = code; }, 250);
      }
      const L = path.getTotalLength();
      animate(0, 1, { duration: 1.5, ease: [.5, 0, .3, 1], onUpdate: (t) => {
        const p = path.getPointAtLength(t * L); pk.setAttribute("cx", p.x); pk.setAttribute("cy", p.y);
        pk.setAttribute("opacity", t < .06 ? t / .06 : t > .94 ? (1 - t) / .06 : 1);
      } }).then(() => {
        animate($(".map__hu-glow"), { opacity: [.5, .95, .5] }, { duration: 1.1 });
        if (shine) animate(shine, { transform: ["translateX(-120%)", "translateX(380%)"], opacity: [1, 1, 0] }, { duration: .8, ease: [.4, 0, .2, 1] });
      });
      k++;
    };
    const start = () => { if (running) return; running = true; timer = setInterval(step, 2800); };
    const stop = () => { running = false; clearInterval(timer); };
    setTimeout(() => { step(); start(); }, 2300);
    inView(".hero", () => { if (k) start(); return () => stop(); });
    document.addEventListener("visibilitychange", () => (document.hidden ? stop() : start()));
  }
  /* Az autó a térkép előtt balról begurul, a fénycsík végigfut rajta, a fényszóró felkapcsol. */
  const car = $(".hero__car");
  if (car) animate(car, { opacity: [0, 1], transform: ["translateX(-70px)", "translateX(0px)"] }, { duration: 1.2, delay: .35, ease: [.16, .84, .3, 1] });
  const scan = $(".car__scan");
  if (scan) animate(scan, { x: [0, 1320], opacity: [0, 1, 1, 0] }, { duration: 1.3, delay: 1.2, ease: [.45, 0, .2, 1] });
  const beam = $(".car__beam");
  if (beam) { beam.setAttribute("opacity", "0"); animate(beam, { opacity: [0, 1] }, { duration: .8, delay: 1.3 }); }
  const hu = $(".plate--hu"), arrow = $(".plate-swap__arrow"), shine = $(".plate__shine");
  if (hu) animate(hu, { opacity: [0, 1], transform: ["perspective(400px) rotateX(70deg)", "perspective(400px) rotateX(0deg)"] }, { duration: .55, delay: .55, ease });
  if (arrow) animate(arrow, { opacity: [0, 1], transform: ["translateX(-6px)", "translateX(0px)"] }, { duration: .35, delay: .4 });
  if (shine) animate(shine, { transform: ["translateX(-120%)", "translateX(380%)"], opacity: [1, 1, 0] }, { duration: .9, delay: 1.05, ease: [.4, 0, .2, 1] });

  /* 7b. Szekciók finom beúszása (egyszer, görgetésre) */
  const groups = [
    [".situ__list li"], [".svc .sec-head", ".svc__item"], [".route .sec-head"], [".docs .sec-head", ".seg", ".seg__note", ".checklist li:not([hidden])", ".regado"],
    [".about__art", ".about__copy"], [".faq .sec-head", ".faq details"], [".contact__copy", ".contact__list"]
  ];
  groups.forEach((sels) => {
    const els = sels.flatMap((s) => $$(s));
    if (!els.length) return;
    els.forEach((e) => e.setAttribute("data-reveal", ""));
    inView(els[0].closest("section") || els[0], () => {
      animate(els, { opacity: [0, 1], transform: ["translateY(16px)", "translateY(0px)"] }, { duration: .6, delay: stagger(.05), ease });
    }, { margin: "0px 0px -10% 0px" });
  });

  /* 7c. Útvonal: a kék vonal a görgetéssel együtt halad végig az öt lépésen */
  if (route) {
    route.style.setProperty("--p", 0);
    scroll((p) => route.style.setProperty("--p", Math.min(1, Math.max(0, p)).toFixed(3)), { target: route, offset: ["start 80%", "end 55%"] });
    const stops = $$(".stop", route);
    stops.forEach((s) => s.setAttribute("data-reveal", ""));
    inView(route, () => animate(stops, { opacity: [0, 1], transform: ["translateY(14px)", "translateY(0px)"] }, { duration: .55, delay: stagger(.1), ease }), { margin: "0px 0px -15% 0px" });
  }
})();
