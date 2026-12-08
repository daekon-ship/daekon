/* HONOSÍTÁS A-tól Z-ig – látványterv V1.0 | DAEKON
   Bemutató: semmilyen adatot nem küld, nem tárol, nincs követőkód. */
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

  /* ---------- 1. Központi adatok kitöltése ---------- */
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const list = $("#svc-list");
  if (list && Array.isArray(D.services)) {
    list.innerHTML = D.services.map((s, i) =>
      `<li class="svc__item"><span class="mono svc__n">${String(i + 1).padStart(2, "0")}</span><h3>${esc(s.title)}</h3><p>${esc(s.text)}</p>${D.servicesConfirmed ? "" : '<span class="pill pill--soft">Javasolt</span>'}</li>`
    ).join("");
  }
  if (D.servicesConfirmed) $$("[data-unconfirmed]").forEach((n) => n.remove());
  if (D.email) $$(".js-email").forEach((a) => { a.href = "mailto:" + D.email; a.textContent = D.email; });
  const phoneDd = $("#phone-dd");
  if (phoneDd && D.phone) phoneDd.innerHTML = `<a href="tel:${esc(D.phone.replace(/[^\d+]/g, ""))}">${esc(D.phone)}</a>`;

  /* ---------- 2. Fejléc, mobilmenü, aktív menüpont ---------- */
  const burger = $("#burger"), nav = $("#nav");
  const hdrEl = $("#hdr");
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

  /* Mobil CTA-sáv: a nyitóblokk után jelenik meg, az ajánlatkérőnél és a láblécnél eltűnik. */
  const mbar = $("#mbar"), hero = $(".hero"), quote = $("#ajanlat"), ftr = $(".ftr");
  const vis = { hero: true, quote: false, ftr: false };
  const mio = new IntersectionObserver((ents) => {
    ents.forEach((en) => {
      if (en.target === hero) vis.hero = en.isIntersecting;
      if (en.target === quote) vis.quote = en.isIntersecting;
      if (en.target === ftr) vis.ftr = en.isIntersecting;
    });
    mbar.classList.toggle("is-on", !vis.hero && !vis.quote && !vis.ftr);
  }, { threshold: 0 });
  [hero, quote, ftr].forEach((n) => n && mio.observe(n));

  /* ---------- 3. Dokumentumlista: EU / EU-n kívüli ---------- */
  const segBtns = $$(".seg button");
  const setOrigin = (btn) => {
    segBtns.forEach((b) => { const on = b === btn; b.setAttribute("aria-checked", String(on)); b.tabIndex = on ? 0 : -1; });
    const non = btn.dataset.origin === "non";
    $$(".only-non").forEach((li) => {
      li.hidden = !non;
      if (non) { li.classList.remove("is-new"); void li.offsetWidth; li.classList.add("is-new"); }
    });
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

  /* ---------- 4. Többlépéses ajánlatkérő (demó) ---------- */
  const form = $("#qf");
  if (form) {
    const steps = $$(".qf__step", form);
    const prog = $$(".qf__prog li", form);
    const bar = $(".qf__bar i", form);
    const next = $("#qf-next"), back = $("#qf-back"), status = $("#qf-status"), done = $("#qf-done");
    const names = ["Jármű", "Ügyintézés", "Kapcsolat", "Összegzés"];
    let cur = 1;
    const thisYear = new Date().getFullYear();

    const setErr = (field, id, msg) => {
      const e = $("#" + id);
      if (e) e.textContent = msg || "";
      if (field) {
        field.setAttribute("aria-invalid", msg ? "true" : "false");
        if (msg) field.setAttribute("aria-describedby", [id, field.dataset.hint].filter(Boolean).join(" "));
        else if (field.dataset.hint) field.setAttribute("aria-describedby", field.dataset.hint); else field.removeAttribute("aria-describedby");
      }
      return !msg;
    };
    $("#kw").dataset.hint = "kw-hint";
    const val = (id) => ($("#" + id).value || "").trim();

    const rules = {
      1: () => {
        const r = [];
        r.push(setErr($("#kat"), "kat-err", val("kat") ? "" : "Válassza ki a jármű kategóriáját."));
        r.push(setErr($("#mm"), "mm-err", val("mm").length >= 2 ? "" : "Adja meg a márkát és a modellt."));
        const y = val("ev");
        r.push(setErr($("#ev"), "ev-err", !y ? "Adja meg az évjáratot." : (/^\d{4}$/.test(y) && +y >= 1950 && +y <= thisYear + 1) ? "" : `Négyjegyű évszámot adjon meg (1950–${thisYear + 1}).`));
        r.push(setErr($("#orsz"), "orsz-err", val("orsz").length >= 2 ? "" : "Adja meg, melyik országból érkezett a jármű."));
        r.push(setErr($("#uz"), "uz-err", val("uz") ? "" : "Válassza ki az üzemanyagot."));
        const k = val("kw");
        r.push(setErr($("#kw"), "kw-err", !k || (/^\d{1,4}$/.test(k) && +k > 0 && +k <= 1500) ? "" : "Egész számot adjon meg kW-ban (pl. 85)."));
        return r.every(Boolean);
      },
      2: () => {
        const m = $('input[name="muszaki"]:checked', form);
        const okM = setErr(null, "muszaki-err", m ? "" : "Jelölje meg a külföldi műszaki állapotát.");
        $$('input[name="muszaki"]', form).forEach((i) => i.setAttribute("aria-invalid", m ? "false" : "true"));
        const s = $$('input[name="szolgaltatas"]:checked', form);
        const okS = setErr(null, "szolgaltatas-err", s.length ? "" : "Válasszon legalább egy szolgáltatást.");
        return okM && okS;
      },
      3: () => {
        const r = [];
        r.push(setErr($("#nev"), "nev-err", val("nev").length >= 2 ? "" : "Adja meg a nevét."));
        const t = val("tel"), digits = t.replace(/\D/g, "");
        r.push(setErr($("#tel"), "tel-err", !t ? "Adja meg a telefonszámát." : (/^[+\d\s()\-/]+$/.test(t) && digits.length >= 8 && digits.length <= 15) ? "" : "Ellenőrizze a telefonszámot (pl. +36 30 123 4567)."));
        const e = val("em");
        r.push(setErr($("#em"), "em-err", !e ? "Adja meg az e-mail-címét." : /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e) ? "" : "Ellenőrizze az e-mail-címet."));
        r.push(setErr($("#gdpr"), "gdpr-err", $("#gdpr").checked ? "" : "Az ajánlatkéréshez fogadja el az adatkezelési tájékoztatót."));
        return r.every(Boolean);
      }
    };

    const buildSummary = () => {
      const rows = [
        ["Járműkategória", val("kat")], ["Márka és modell", val("mm")], ["Évjárat", val("ev")],
        ["Származási ország", val("orsz")], ["Üzemanyag", val("uz")], ["Teljesítmény", val("kw") ? val("kw") + " kW" : "–"],
        ["Külföldi műszaki", ($('input[name="muszaki"]:checked', form) || {}).value || "–"],
        ["Kért szolgáltatás", $$('input[name="szolgaltatas"]:checked', form).map((i) => i.value).join(", ")],
        ["Megjegyzés", val("megj") || "–"], ["Név", val("nev")], ["Telefon", val("tel")], ["E-mail", val("em")]
      ];
      $("#qf-sum").innerHTML = rows.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("");
    };

    const show = (n, focus = true) => {
      cur = n;
      steps.forEach((s) => { const on = +s.dataset.step === n; s.hidden = !on; s.classList.toggle("is-on", on); });
      prog.forEach((li, i) => {
        li.classList.toggle("is-on", i + 1 === n); li.classList.toggle("is-done", i + 1 < n);
        if (i + 1 === n) li.setAttribute("aria-current", "step"); else li.removeAttribute("aria-current");
      });
      bar.style.width = (n / 4) * 100 + "%";
      back.hidden = n === 1;
      next.textContent = n === 3 ? "Összegzés megtekintése" : n === 4 ? "Ajánlatkérés elküldése (demó)" : "Tovább";
      status.textContent = `${n}. lépés a 4-ből: ${names[n - 1]}`;
      const step = steps[n - 1];
      if (motionOk) M.animate(step, { opacity: [0, 1], transform: ["translateY(10px)", "translateY(0px)"] }, { duration: .35, ease: [.22, .8, .24, 1] });
      if (focus) {
        const top = form.getBoundingClientRect().top;
        if (top < 60) form.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
        const first = n === 4 ? step : $("input, select, textarea", step);
        if (first) first.focus({ preventScroll: true });
      }
    };

    const firstInvalid = () => { const f = $('[aria-invalid="true"]', steps[cur - 1]); if (f) f.focus(); };
    const go = () => {
      if (cur <= 3) {
        if (!rules[cur]()) { firstInvalid(); status.textContent = "Kérjük, javítsa a jelzett mezőket."; return; }
        if (cur === 3) buildSummary();
        show(cur + 1);
      } else {
        /* Demó: nincs küldés, nincs tárolás – az adatok törlődnek. */
        form.reset();
        $("#qf-sum").innerHTML = "";
        steps.forEach((s) => (s.hidden = true));
        $(".qf__nav", form).hidden = true; $(".qf__prog", form).hidden = true; $(".qf__bar", form).hidden = true;
        done.hidden = false; done.focus();
        status.textContent = "Bemutató: az ajánlatkérés nem került elküldésre.";
      }
    };
    next.addEventListener("click", go);
    back.addEventListener("click", () => show(Math.max(1, cur - 1)));
    form.addEventListener("submit", (e) => { e.preventDefault(); go(); });
    form.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.matches("input:not([type=checkbox]):not([type=radio])")) { e.preventDefault(); go(); }
    });
    /* Javítás közben azonnal eltűnik a hibaüzenet */
    form.addEventListener("input", (e) => {
      const f = e.target;
      if (f.getAttribute("aria-invalid") === "true" && f.id) setErr(f, f.id === "gdpr" ? "gdpr-err" : f.id + "-err", "");
      if (f.name === "muszaki") { setErr(null, "muszaki-err", ""); $$('input[name="muszaki"]', form).forEach((i) => i.setAttribute("aria-invalid", "false")); }
      if (f.name === "szolgaltatas") setErr(null, "szolgaltatas-err", "");
    });
    $("#qf-restart").addEventListener("click", () => {
      done.hidden = true;
      $(".qf__nav", form).hidden = false; $(".qf__prog", form).hidden = false; $(".qf__bar", form).hidden = false;
      $$("[aria-invalid]", form).forEach((f) => f.setAttribute("aria-invalid", "false"));
      $$(".err", form).forEach((e) => (e.textContent = ""));
      show(1);
    });
    show(1, false);
  }

  /* ---------- 5. Mozgás (Motion) ---------- */
  const route = $(".route__list");
  if (!motionOk) { if (route) route.style.setProperty("--p", 1); return; }
  const { animate, inView, scroll, stagger } = M;
  const ease = [.22, .8, .24, 1];

  /* 5a. Nyitóblokk: szöveg → vonalrajz megrajzolása → letapogató fénycsík → adat-címkék → rendszámváltás */
  const heroEls = [".hero .eyebrow", ".hero__title", ".hero__lead", ".hero__ctas", ".hero__facts"].map((s) => $(s)).filter(Boolean);
  animate(heroEls, { opacity: [0, 1], transform: ["translateY(16px)", "translateY(0px)"] }, { duration: .7, delay: stagger(.08), ease: ease });

  const paths = $$(".car .draw");
  paths.forEach((p) => {
    const len = p.getTotalLength ? Math.ceil(p.getTotalLength()) : 1000;
    p.setAttribute("stroke-dasharray", len); p.setAttribute("stroke-dashoffset", len);
  });
  paths.forEach((p, i) => {
    const len = +p.getAttribute("stroke-dashoffset");
    animate(len, 0, { duration: 1.3, delay: .2 + i * .03, ease: [.6, 0, .2, 1], onUpdate: (v) => p.setAttribute("stroke-dashoffset", v.toFixed(1)) });
  });
  const tags = $$(".car .tag"), scan = $(".car__scan");
  tags.forEach((t) => t.setAttribute("opacity", "0"));
  const plates = $$(".plate"), arrow = $(".plate-swap__arrow");
  plates.forEach((p) => (p.style.opacity = 0)); if (arrow) arrow.style.opacity = 0;

  setTimeout(() => {
    if (scan) animate(scan, { x: [0, 1260], opacity: [0, 1, 1, 0] }, { duration: 1.5, ease: [.45, 0, .2, 1] });
    animate(tags, { opacity: [0, 1] }, { duration: .5, delay: stagger(.25, { start: .35 }) });
  }, 1200);
  setTimeout(() => {
    const [eu, hu] = plates;
    if (eu) animate(eu, { opacity: [0, 1, .55], transform: ["translateY(12px) scale(0.96)", "translateY(0px) scale(1)", "translateY(0px) scale(0.88)"] }, { duration: 1.1, ease: ease });
    if (arrow) animate(arrow, { opacity: [0, 1], transform: ["translateX(-6px)", "translateX(0px)"] }, { duration: .4, delay: .7 });
    if (hu) animate(hu, { opacity: [0, 1], transform: ["translateX(-14px) scale(0.96)", "translateX(0px) scale(1)"] }, { duration: .6, delay: .95, ease: ease });
  }, 1600);

  /* 5b. Szekciók finom beúszása (egyszer, görgetésre) */
  const groups = [
    [".situ__list li"], [".svc .sec-head", ".svc__item"], [".route .sec-head"], [".docs .sec-head", ".seg", ".checklist li:not([hidden])", ".regado"],
    [".about__photo", ".about__copy"], [".quote__head", ".qf"], [".faq .sec-head", ".faq details"], [".contact__copy", ".contact__list"]
  ];
  groups.forEach((sels) => {
    const els = sels.flatMap((s) => $$(s));
    if (!els.length) return;
    els.forEach((e) => e.setAttribute("data-reveal", ""));
    inView(els[0].closest("section") || els[0], () => {
      animate(els, { opacity: [0, 1], transform: ["translateY(18px)", "translateY(0px)"] }, { duration: .7, delay: stagger(.06), ease: ease });
    }, { margin: "0px 0px -12% 0px" });
  });

  /* 5c. Útvonal: a kék vonal a görgetéssel együtt halad végig az öt állomáson */
  if (route) {
    route.style.setProperty("--p", 0);
    scroll((p) => route.style.setProperty("--p", Math.min(1, Math.max(0, p)).toFixed(3)), { target: route, offset: ["start 80%", "end 55%"] });
    const stops = $$(".stop", route);
    stops.forEach((s) => s.setAttribute("data-reveal", ""));
    inView(route, () => animate(stops, { opacity: [0, 1], transform: ["translateY(14px)", "translateY(0px)"] }, { duration: .6, delay: stagger(.12), ease: ease }), { margin: "0px 0px -15% 0px" });
  }
})();
