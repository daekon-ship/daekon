/* Szekeres Cukrászda – látványterv | DAEKON
   Minimális, függőségmentes JS + Motion (motion.dev, helyben). Adatot nem küld sehová. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const M = window.Motion;
  const VIDEO_ID = "BLIJmcK_5Ms";

  // Ha a Motion nem töltődött be, semmi ne maradjon rejtve
  if (!M || reduce) root.classList.remove("js-motion");

  /* ---------- Képek: hibatűrés (külső forrás nem elérhető → rajzolt tartalék) ---------- */
  const onBroken = (img, fn) => {
    if (img.complete && img.naturalWidth === 0) fn();
    else img.addEventListener("error", fn, { once: true });
  };
  $$(".brand__logo").forEach((img) => onBroken(img, () => img.parentElement.classList.add("no-logo")));
    
  /* ---------- Fejléc ---------- */
  const hdr = $("#hdr");
  const mbar = $("#mbar");
  const hero = $(".hero");
  const onScroll = () => {
    const y = scrollY;
    hdr.classList.toggle("is-solid", y > 40);
    mbar && mbar.classList.toggle("is-on", y > innerHeight * 0.6);
  };
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobilmenü ---------- */
  const burger = $("#burger");
  const nav = $("#nav");
  const setMenu = (open) => {
    burger.setAttribute("aria-expanded", String(open));
    burger.querySelector(".sr").textContent = open ? "Menü bezárása" : "Menü megnyitása";
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
    if (open) nav.querySelector("a").focus({ preventScroll: true });
  };
  burger.addEventListener("click", () => setMenu(burger.getAttribute("aria-expanded") !== "true"));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav.classList.contains("is-open")) { setMenu(false); burger.focus(); }
  });
  matchMedia("(min-width: 1061px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

  /* Aktív menüpont */
  const links = $$('.nav a[href^="#"]');
  const secs = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((ents) => {
      ents.forEach((en) => {
        if (!en.isIntersecting) return;
        links.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + en.target.id));
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    secs.forEach((s) => io.observe(s));
  }

  /* ---------- Betűváltozat-választó (?v=a|b|c) ---------- */
  const v = root.dataset.v || "a";
  $$(".variants a").forEach((a) => {
    a.classList.toggle("is-on", a.dataset.v === v);
    a.setAttribute("aria-current", a.dataset.v === v ? "true" : "false");
  });

  /* ---------- Bemutatkozó film: kattintásra töltődik (hanggal, vezérlőkkel) ---------- */
  const filmBtn = $("#filmPlay");
  filmBtn && filmBtn.addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = `https://www.youtube-nocookie.com/embed/${VIDEO_ID}?autoplay=1&rel=0&modestbranding=1&playsinline=1`;
    f.title = "Szekeres Cukrászda 60 – bemutatkozó film";
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    f.referrerPolicy = "strict-origin-when-cross-origin";
    $("#filmPlayer").replaceChildren(f);
    f.focus();
  });

  /* ---------- Vélemények: 8 előkészített, nem publikált hely ---------- */
  const revTrack = $("#revTrack");
  $$(".rcard", revTrack).forEach((card, i) => {
    card.setAttribute("aria-label", `${i + 1}. véleményhely – ${card.dataset.theme} (nem publikált)`);
    card.innerHTML = `
      <span class="rcard__flag">Nem publikált · ${i + 1}/8</span>
      <div class="rcard__q" aria-hidden="true">“</div>
      <p class="rcard__theme">${card.dataset.theme}</p>
      <div class="rcard__lines" aria-hidden="true"><span></span><span></span><span></span><span></span></div>
      <p class="rcard__txt">Ide a cukrászda Facebook-oldalán megjelent, az ügyfél által jóváhagyott vendégvélemény kerül.</p>
      <div class="rcard__foot">
        <span class="rcard__av" aria-hidden="true"></span>
        <p class="rcard__who"><b>Vendég neve – jóváhagyás után</b>
          <span><svg aria-hidden="true"><use href="#i-fb"/></svg>Facebook · ajánlás ellenőrzésre vár</span></p>
      </div>`;
  });
  const dots = $("#revDots");
  if (dots) {
    dots.innerHTML = "<i></i>".repeat(8);
    const di = $$("i", dots);
    const upd = () => {
      const cards = $$(".rcard", revTrack);
      const w = cards[0].getBoundingClientRect().width + 14;
      const idx = Math.min(cards.length - 1, Math.round(revTrack.scrollLeft / w));
      di.forEach((d, k) => d.classList.toggle("is-on", k === idx));
    };
    revTrack.addEventListener("scroll", upd, { passive: true });
    upd();
  }

  /* ---------- Galéria ---------- */
  // src: valódi kép (ha van) – a többi a saját fotókig rajzolt képhely
  const GALLERY = [
    { cat: "cukraszda", cap: "A cukrászda belső tere", art: "il-bolt", cls: "gi--w gi--t" },
    { cat: "torta", cap: "Ünnepi torta", art: "il-torta", cls: "gi--t" },
    { cat: "sutemeny", cap: "Szeletes sütemény", art: "il-kremes" },
    { cat: "fagylalt", cap: "Gyümölcsfagylalt", art: "il-fagyi" },
    { cat: "torta", cap: "Tortaszelet", art: "il-szelet" },
    { cat: "cukraszda", cap: "Kávé és sütemény", art: "il-kave", cls: "gi--w" },
    { cat: "sutemeny", cap: "Sütemények a pultban", art: "il-szelet" },
    { cat: "fagylalt", cap: "Fagylaltkehely", art: "il-fagyi" },
    { cat: "torta", cap: "Születésnapi torta", art: "il-torta" },
    { cat: "cukraszda", cap: "A cukrászda bejárata", art: "il-bolt" }
  ];
  const CAT = { torta: "Torták", sutemeny: "Sütemények", fagylalt: "Fagylalt", cukraszda: "A cukrászda" };
  const gal = $("#gal");
  const slotHTML = (g, big) => `
    <span class="photo-slot">
      <svg class="art" aria-hidden="true"><use href="#${g.art}"/></svg>
      ${g.src ? `<img class="real" src="${g.src}" alt="${g.cap}" loading="lazy" decoding="async" referrerpolicy="no-referrer">` : ""}
      ${g.src ? "" : `<span class="mark">Saját fotó helye<i> · ${CAT[g.cat]}</i></span>`}
    </span>`;
  gal.innerHTML = GALLERY.map((g, i) => `
    <button type="button" class="gi ${g.cls || ""}" data-cat="${g.cat}" data-i="${i}" aria-label="${g.cap} – nagyítás">
      ${slotHTML(g)}<span class="gi__cap">${g.cap}</span>
    </button>`).join("");
  $$("img.real", gal).forEach((img) => onBroken(img, () => img.remove()));

  const fbtns = $$(".filters button");
  const applyFilter = (f) => {
    fbtns.forEach((b) => { const on = b.dataset.f === f; b.classList.toggle("is-on", on); b.setAttribute("aria-pressed", String(on)); });
    const items = $$(".gi", gal);
    items.forEach((it) => it.classList.toggle("is-hidden", f !== "all" && it.dataset.cat !== f));
    if (M && !reduce) M.animate(items.filter((x) => !x.classList.contains("is-hidden")),
      { opacity: [0, 1], y: [12, 0] }, { duration: 0.45, delay: M.stagger(0.04), ease: [0.22, 0.61, 0.36, 1] });
  };
  fbtns.forEach((b) => b.addEventListener("click", () => applyFilter(b.dataset.f)));
  $$("[data-filter-link]").forEach((a) => a.addEventListener("click", () => applyFilter(a.dataset.filterLink)));

  /* Képnézegető: billentyűzet, lapozás, érintés */
  const lb = $("#lb"), lbFig = $("#lbFig");
  let cur = 0, lastFocus = null;
  const visible = () => $$(".gi:not(.is-hidden)", gal).map((b) => +b.dataset.i);
  const show = (i) => {
    cur = i; const g = GALLERY[i];
    lbFig.innerHTML = g.src
      ? `<img class="real" src="${g.src}" alt="${g.cap}" referrerpolicy="no-referrer"><figcaption>${g.cap}</figcaption>`
      : `${slotHTML(g)}<figcaption>${g.cap}</figcaption>`;
    const im = $("img.real", lbFig);
    if (im) onBroken(im, () => { lbFig.innerHTML = `${slotHTML({ ...g, src: null })}<figcaption>${g.cap}</figcaption>`; });
  };
  const step = (d) => { const v = visible(); const k = v.indexOf(cur); show(v[(k + d + v.length) % v.length]); };
  const open = (i) => {
    lastFocus = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = "hidden";
    $("#lbClose").focus();
    if (M && !reduce) M.animate(lb, { opacity: [0, 1] }, { duration: 0.3 });
  };
  const close = () => { lb.hidden = true; document.body.style.overflow = ""; lastFocus && lastFocus.focus(); };
  gal.addEventListener("click", (e) => { const b = e.target.closest(".gi"); if (b) open(+b.dataset.i); });
  $("#lbClose").addEventListener("click", close);
  $("#lbPrev").addEventListener("click", () => step(-1));
  $("#lbNext").addEventListener("click", () => step(1));
  lb.addEventListener("click", (e) => { if (e.target === lb) close(); });
  lb.addEventListener("keydown", (e) => {
    if (e.key === "Escape") close();
    if (e.key === "ArrowLeft") step(-1);
    if (e.key === "ArrowRight") step(1);
    if (e.key === "Tab") { // fókuszcsapda
      const f = $$("button", lb); const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  let tx = null;
  lbFig.addEventListener("touchstart", (e) => { tx = e.touches[0].clientX; }, { passive: true });
  lbFig.addEventListener("touchend", (e) => {
    if (tx === null) return; const dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
  });

  /* ---------- Történet: a rétegek a fejezetekkel együtt telnek meg ---------- */
  const layers = $$(".t-layer");
  const cap = $("#torteCap");
  const CAPS = ["Első réteg · 1947", "Második réteg · a tudás továbbadása", "Harmadik réteg · napjaink", "A tetején · a filozófia"];
  const setStep = (n) => {
    layers.forEach((l) => l.classList.toggle("is-on", +l.dataset.layer <= n));
    $$(".chapter").forEach((c) => c.classList.toggle("is-on", +c.dataset.step <= n));
    if (cap) cap.textContent = CAPS[n - 1] || "Három generáció – három réteg";
  };
  if ("IntersectionObserver" in window) {
    const cio = new IntersectionObserver((ents) => {
      ents.forEach((en) => { if (en.isIntersecting) setStep(+en.target.dataset.step); });
    }, { rootMargin: "-40% 0px -45% 0px" });
    $$(".chapter").forEach((c) => cio.observe(c));
  } else setStep(4);

  /* ---------- Térkép: csak kattintásra (adatvédelem) ---------- */
  $("#mapLoad").addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1648.2602918636726!2d18.68475372616867!3d45.9905835186685!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4742d6b2be222a5b%3A0x693b8305a47849ac!2sSzekeres%20Cukr%C3%A1szda!5e0!3m2!1shu!2shu!4v1763197922245!5m2!1shu!2shu";
    f.title = "Szekeres Cukrászda a Google Térképen";
    f.loading = "lazy";
    f.referrerPolicy = "no-referrer-when-downgrade";
    $("#map").replaceChildren(f);
  });

  /* ---------- Látványterv-jelölések kapcsolója ---------- */
  const mt = $("#marksToggle");
  const setMarks = (on) => {
    document.body.classList.toggle("no-marks", !on);
    mt.setAttribute("aria-pressed", String(on));
    $(".marks__t", mt).textContent = on ? "Jelölések: be" : "Jelölések: ki";
    try { localStorage.setItem("szekeres-marks", on ? "1" : "0"); } catch (_) {}
  };
  let marksOn = true;
  try { marksOn = localStorage.getItem("szekeres-marks") !== "0"; } catch (_) {}
  setMarks(marksOn);
  mt.addEventListener("click", () => setMarks(mt.getAttribute("aria-pressed") !== "true"));

  /* ---------- Motion: visszafogott belépések ---------- */
  if (M && !reduce) {
    const ease = [0.22, 0.61, 0.36, 1];
    M.animate($$("[data-hero]"), { opacity: [0, 1], y: [18, 0] }, { duration: 0.9, delay: M.stagger(0.12, { startDelay: 0.15 }), ease });
    // A rétegtorta rétegenként „épül fel”: tál → I. → II. → III. → máz és gyümölcs
    M.animate(".v-stand", { opacity: [0, 1], transform: ["translateY(10px)", "translateY(0px)"] }, { duration: 0.7, ease, delay: 0.2 });
    [1, 2, 3, 4].forEach((n, k) => {
      M.animate(`.v-l[data-l="${n}"]`, { opacity: [0, 1], transform: ["translateY(-26px)", "translateY(0px)"] }, { duration: 0.75, delay: 0.45 + k * 0.28, ease: [0.34, 1.4, 0.64, 1] });
    });
    M.animate(".vitrin__cap span", { opacity: [0, 1] }, { duration: 0.6, delay: M.stagger(0.15, { startDelay: 1.6 }) });

    $$("[data-reveal]").forEach((el, i) => {
      M.inView(el, () => {
        M.animate(el, { opacity: [0, 1], y: [24, 0] }, { duration: 0.8, delay: (i % 2) * 0.08, ease });
      }, { amount: 0.2 });
    });
    const kids = (x) => [...(x.target || x).children];
    $$(".sec__head, .film__text, .contact__card, .follow__in").forEach((el) => {
      M.inView(el, () => { M.animate(kids(el), { opacity: [0, 1], y: [14, 0] }, { duration: 0.7, delay: M.stagger(0.07), ease }); }, { amount: 0.25 });
    });
    M.inView(".trust__list", (e) => { M.animate(kids(e), { opacity: [0, 1], y: [10, 0] }, { duration: 0.6, delay: M.stagger(0.09), ease }); });
    M.inView("#revTrack", (e) => { M.animate(kids(e), { opacity: [0, 1], y: [18, 0] }, { duration: 0.6, delay: M.stagger(0.06), ease }); }, { amount: 0.15 });
    M.inView("#gal", (e) => { M.animate(kids(e), { opacity: [0, 1], y: [18, 0] }, { duration: 0.6, delay: M.stagger(0.05), ease }); }, { amount: 0.1 });
    // Finom parallaxis a nyitóképen görgetéskor
    M.scroll(M.animate(".vitrin", { transform: ["translateY(0px)", "translateY(50px)"] }, { ease: "linear" }), { target: hero, offset: ["start start", "end start"] });
    setTimeout(() => $$(".v-l, .v-stand").forEach((g) => { if (getComputedStyle(g).opacity === "0") g.style.opacity = 1; }), 3200);
    // Biztonsági háló: ha valami mégsem jelenne meg
    setTimeout(() => $$("[data-reveal]").forEach((el) => { if (getComputedStyle(el).opacity === "0" && el.getBoundingClientRect().top < innerHeight) el.style.opacity = 1, el.style.transform = "none"; }), 3000);
  }
})();
