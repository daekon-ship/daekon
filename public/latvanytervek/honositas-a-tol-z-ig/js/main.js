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

  /* Mobil CTA-sáv: a nyitóblokk után jelenik meg; az ajánlatkérőnél és a láblécnél eltűnik. */
  const mbar = $("#mbar"), hero = $(".hero"), quote = $("#ajanlat"), ftr = $(".ftr");
  const vis = { hero: true, quote: false, ftr: false };
  const mio = new IntersectionObserver((ents) => {
    ents.forEach((en) => {
      if (en.target === hero) vis.hero = en.isIntersecting;
      if (en.target === quote) vis.quote = en.isIntersecting;
      if (en.target === ftr) vis.ftr = en.isIntersecting;
    });
    const on = !vis.hero && !vis.quote && !vis.ftr;
    mbar.classList.toggle("is-on", on);
    document.body.classList.toggle("mbar-on", on);
  }, { threshold: 0 });
  [hero, quote, ftr].forEach((n) => n && mio.observe(n));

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

  /* ---------- 4. Közös űrlapsegédek ---------- */
  const thisYear = new Date().getFullYear();
  const val = (id) => (($("#" + id) || {}).value || "").trim();
  const digits = (t) => t.replace(/\D/g, "").length;
  const phoneOk = (t) => /^[+\d\s()\-/]+$/.test(t) && digits(t) >= 8 && digits(t) <= 15;
  const mailOk = (e) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e);
  $$("input[aria-describedby], select[aria-describedby]").forEach((f) => (f.dataset.desc = f.getAttribute("aria-describedby")));
  const setErr = (field, id, msg) => {
    const e = $("#" + id);
    if (e) e.textContent = msg || "";
    if (field) {
      field.setAttribute("aria-invalid", msg ? "true" : "false");
      const base = (field.dataset.desc || "").split(" ").filter(Boolean);
      const ids = msg ? [id, ...base] : base;
      if (ids.length) field.setAttribute("aria-describedby", ids.join(" ")); else field.removeAttribute("aria-describedby");
    }
    return !msg;
  };
  /* A mezők JavaScript nélkül le vannak tiltva; csak a sikeres indulás után oldjuk fel őket. */
  const unlock = (f) => $$(".js-lock", f).forEach((fs) => (fs.disabled = false));

  /* ---------- 5. Ajánlatkérő V3 (demó) – az ügytípus dönti el, mely mezők jelennek meg ---------- */
  const form = $("#qf");
  if (form) {
    const steps = $$(".qf__step", form);
    const prog = $$(".qf__prog li", form);
    const bar = $(".qf__bar i", form);
    const next = $("#qf-next"), back = $("#qf-back"), status = $("#qf-status"), done = $("#qf-done");
    const names = ["Ügy", "Részletek", "Kapcsolat", "Összegzés"];
    const UGY = { honositas: "Külföldi autó honosítása, forgalomba helyezése", vamolas: "Vámolás", atiras: "Átírás",
      rendszam: "Rendszámpótlás vagy -csere", eredetiseg: "Eredetiségvizsgálat", tanacs: "Még nem tudom, tanácsot kérek" };
    const IMPORT = ["honositas", "vamolas"];
    const resz = $("#resz-box"), kat = $("#kat");
    const ugy = () => ($('input[name="ugy"]:checked', form) || {}).value || "";
    const shown = (el) => { const b = el.closest("[data-show-for], [data-hide-for]"); return !b || !b.hidden; };
    let cur = 1;

    /* Mezők láthatósága: data-show-for = ügytípusok, data-hide-for = járműkategória (pl. utánfutó) */
    const applyFields = () => {
      const u = ugy(), k = kat.value;
      $$("[data-show-for], [data-hide-for]", form).forEach((box) => {
        const okU = !box.dataset.showFor || box.dataset.showFor.split("|").includes(u);
        const okK = !box.dataset.hideFor || !box.dataset.hideFor.split("|").includes(k);
        const hide = !(okU && okK);
        if (hide && !box.hidden) {
          $$("input:not([type=radio]):not([type=checkbox]), select", box).forEach((f) => { f.value = ""; f.setAttribute("aria-invalid", "false"); });
          $$("input[type=checkbox]", box).forEach((c) => (c.checked = false));
          $$('input[type=radio][name="kor"], input[type=radio][name="rok"]', box).forEach((r) => (r.checked = false));
          $$(".err", box).forEach((e) => (e.textContent = ""));
        }
        box.hidden = hide;
      });
      const kor = ($('input[name="kor"]:checked', form) || {}).value;
      resz.hidden = !(u === "honositas" && kor === "resz");
      if (resz.hidden) { $$('input[name="resz"]', form).forEach((c) => (c.checked = false)); setErr(null, "resz-err", ""); }
      $$(".req-imp", form).forEach((s) => (s.hidden = !IMPORT.includes(u)));
    };
    kat.addEventListener("change", applyFields);
    $$('input[name="ugy"], input[name="kor"]', form).forEach((r) => r.addEventListener("change", applyFields));

    const groupErr = (name, id, msg) => {
      setErr(null, id, msg);
      $$(`input[name="${name}"]`, form).forEach((i) => i.setAttribute("aria-invalid", msg ? "true" : "false"));
      return !msg;
    };
    const rules = {
      1: () => groupErr("ugy", "ugy-err", ugy() ? "" : "Kérjük, válassza ki, miben segíthetünk."),
      2: () => {
        const u = ugy(), r = [];
        if (u === "honositas") {
          const k = $('input[name="kor"]:checked', form);
          r.push(groupErr("kor", "kor-err", k ? "" : "Kérjük, válasszon: teljes körű ügyintézés vagy egyes lépések."));
          if (k && k.value === "resz") r.push(groupErr("resz", "resz-err", $$('input[name="resz"]:checked', form).length ? "" : "Jelöljön meg legalább egy lépést."));
        }
        if (u === "rendszam") r.push(groupErr("rok", "rok-err", $('input[name="rok"]:checked', form) ? "" : "Kérjük, jelölje meg, mi történt a rendszámtáblával."));
        r.push(setErr(kat, "kat-err", kat.value ? "" : "Kérjük, válassza ki a jármű kategóriáját."));
        r.push(setErr($("#mm"), "mm-err", val("mm").length >= 2 ? "" : "Kérjük, adja meg a márkát és a modellt."));
        if (IMPORT.includes(u)) r.push(setErr($("#orsz"), "orsz-err", val("orsz").length >= 2 ? "" : "Kérjük, adja meg, melyik országból érkezett a jármű."));
        const y = val("ev");
        r.push(setErr($("#ev"), "ev-err", !y || (/^\d{4}$/.test(y) && +y >= 1900 && +y <= thisYear + 1) ? "" : `Négy számjeggyel adja meg az évet (legfeljebb ${thisYear + 1}), vagy hagyja üresen.`));
        if (shown($("#kw"))) {
          const k = val("kw").replace(",", ".");
          r.push(setErr($("#kw"), "kw-err", !k || (/^\d{1,4}(\.\d)?$/.test(k) && +k >= 1 && +k <= 2000) ? "" : "Számmal adja meg, kW-ban (pl. 85 vagy 85,5), vagy hagyja üresen."));
        }
        return r.every(Boolean);
      },
      3: () => {
        const r = [];
        r.push(setErr($("#nev"), "nev-err", val("nev").length >= 2 ? "" : "Kérjük, adja meg a nevét."));
        const t = val("tel"), e = val("em");
        r.push(setErr($("#tel"), "tel-err", !t || phoneOk(t) ? "" : "A telefonszám formátuma nem megfelelő (pl. +36 30 123 4567)."));
        r.push(setErr($("#em"), "em-err", !e || mailOk(e) ? "" : "Az e-mail-cím formátuma nem megfelelő."));
        const any = !!(t || e);
        $("#contact-err").textContent = any ? "" : "Kérjük, adjon meg legalább egy elérhetőséget: telefonszámot vagy e-mail-címet.";
        if (!any) { $("#tel").setAttribute("aria-invalid", "true"); $("#em").setAttribute("aria-invalid", "true"); }
        r.push(any);
        return r.every(Boolean);
      }
    };

    const buildSummary = () => {
      const u = ugy();
      const kor = ($('input[name="kor"]:checked', form) || {}).value;
      const rows = [["Ügy", UGY[u] || "–"]];
      if (u === "honositas") rows.push(["Ügyintézés", kor === "teljes" ? "Teljes körű" : "Egyes lépések: " + $$('input[name="resz"]:checked', form).map((i) => i.value).join(", ")]);
      if (u === "rendszam") rows.push(["Mi történt", ($('input[name="rok"]:checked', form) || {}).value || "–"]);
      rows.push(["Járműkategória", val("kat")], ["Márka és modell", val("mm")]);
      if (shown($("#rsz"))) rows.push(["Magyar rendszám", val("rsz") || "nincs megadva"]);
      if (shown($("#orsz"))) rows.push(["Származási ország", val("orsz") || "nincs megadva"]);
      rows.push(["Évjárat", val("ev") || "nincs megadva"]);
      if (shown($("#uz"))) rows.push(["Üzemanyag", val("uz") || "nincs megadva"]);
      if (shown($("#kw"))) rows.push(["Teljesítmény", val("kw") ? val("kw") + " kW" : "nincs megadva"]);
      if (u === "honositas") rows.push(["Külföldi műszaki", ($('input[name="muszaki"]:checked', form) || {}).value || "–"]);
      rows.push(["Megjegyzés", val("megj") || "–"], ["Név", val("nev")], ["Telefon", val("tel") || "–"], ["E-mail", val("em") || "–"]);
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
      next.textContent = n === 3 ? "Összegzés" : n === 4 ? "Ajánlatkérés elküldése (demó)" : "Tovább";
      status.textContent = `${n}. lépés a 4-ből: ${names[n - 1]}`;
      const step = steps[n - 1];
      if (motionOk) M.animate(step, { opacity: [0, 1], transform: ["translateY(10px)", "translateY(0px)"] }, { duration: .3, ease: [.22, .8, .24, 1] });
      if (focus) {
        if (form.getBoundingClientRect().top < 60) form.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
        const first = n === 4 ? step : $("input:checked, input:not([type=radio]):not([type=checkbox]), select, textarea, input[type=radio]", step);
        if (first) first.focus({ preventScroll: true });
      }
    };

    const clearAll = () => {
      form.reset();
      $("#qf-sum").innerHTML = "";
      $$("[aria-invalid]", form).forEach((f) => f.setAttribute("aria-invalid", "false"));
      $$(".err", form).forEach((e) => (e.textContent = ""));
      applyFields();
    };
    const go = () => {
      if (cur <= 3) {
        if (!rules[cur]()) {
          const f = $('[aria-invalid="true"]', steps[cur - 1]); if (f) f.focus();
          status.textContent = "Kérjük, javítsa a megjelölt mezőket.";
          return;
        }
        if (cur === 3) buildSummary();
        show(cur + 1);
      } else {
        clearAll();
        steps.forEach((s) => (s.hidden = true));
        $(".qf__nav", form).hidden = true; $(".qf__prog", form).hidden = true; $(".qf__bar", form).hidden = true;
        done.hidden = false; done.focus();
        status.textContent = "Bemutató: az ajánlatkérés nem került elküldésre, az adatokat töröltük.";
      }
    };
    next.addEventListener("click", go);
    back.addEventListener("click", () => show(Math.max(1, cur - 1)));
    form.addEventListener("submit", (e) => { e.preventDefault(); go(); });
    form.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && e.target.matches("input:not([type=checkbox]):not([type=radio])")) { e.preventDefault(); go(); }
    });
    form.addEventListener("input", (e) => {
      const f = e.target;
      if (f.id && f.getAttribute("aria-invalid") === "true" && $("#" + f.id + "-err")) setErr(f, f.id + "-err", "");
      if (f.id === "tel" || f.id === "em") {
        $("#contact-err").textContent = "";
        ["tel", "em"].forEach((id) => { if (!$("#" + id + "-err").textContent) $("#" + id).setAttribute("aria-invalid", "false"); });
      }
      if (["ugy", "kor", "resz", "rok"].includes(f.name)) groupErr(f.name, f.name + "-err", "");
    });
    $("#qf-restart").addEventListener("click", () => {
      done.hidden = true;
      $(".qf__nav", form).hidden = false; $(".qf__prog", form).hidden = false; $(".qf__bar", form).hidden = false;
      show(1);
    });
    applyFields();
    show(1, false);
    unlock(form);
  }

  /* ---------- 6. Visszahíváskérés (demó) ---------- */
  const cb = $("#cb-form");
  if (cb) {
    cb.addEventListener("submit", (e) => {
      e.preventDefault();
      const n = $("#cb-nev"), t = $("#cb-tel");
      const badN = n.value.trim().length < 2, badT = !phoneOk(t.value.trim());
      const msg = badN ? "Kérjük, adja meg a nevét." : badT ? "Kérjük, adjon meg érvényes telefonszámot (pl. +36 30 123 4567)." : "";
      $("#cb-err").textContent = msg;
      n.setAttribute("aria-invalid", String(badN));
      t.setAttribute("aria-invalid", String(!badN && badT));
      if (msg) { ($('[aria-invalid="true"]', cb) || n).focus(); return; }
      cb.reset();
      cb.hidden = true;
      const ok = $("#cb-ok"); ok.hidden = false; ok.focus();
    });
    cb.addEventListener("input", () => { $("#cb-err").textContent = ""; $$("input", cb).forEach((i) => i.setAttribute("aria-invalid", "false")); });
    unlock(cb);
  }

  /* ---------- 7. Mozgás (Motion) ---------- */
  const route = $(".route__list");
  if (!motionOk) { if (route) route.style.setProperty("--p", 1); return; }
  const { animate, inView, scroll, stagger } = M;
  const ease = [.22, .8, .24, 1];

  /* 7a. Nyitóblokk: az autó és a külföldi rendszám azonnal látszik; a fénycsík egyszer végigfut,
     a címkék előtűnnek, a magyar rendszám „ráfordul” – kb. 1,5 s alatt kész. */
  animate([".hero .eyebrow", ".hero__title", ".hero__lead", ".hero__ctas", ".hero__facts"].map((s) => $(s)).filter(Boolean),
    { opacity: [0, 1], transform: ["translateY(12px)", "translateY(0px)"] }, { duration: .55, delay: stagger(.06), ease });
  const tags = $$(".car .tag");
  tags.forEach((t) => t.setAttribute("opacity", "0"));
  animate(tags, { opacity: [0, 1] }, { duration: .45, delay: stagger(.15, { start: .35 }) });
  const scan = $(".car__scan");
  if (scan) animate(scan, { x: [0, 1320], opacity: [0, 1, 1, 0] }, { duration: 1.3, delay: .15, ease: [.45, 0, .2, 1] });
  const beam = $(".car__beam");
  if (beam) { beam.setAttribute("opacity", "0"); animate(beam, { opacity: [0, 1] }, { duration: .8, delay: .5 }); }
  const hu = $(".plate--hu"), arrow = $(".plate-swap__arrow"), shine = $(".plate__shine");
  if (hu) animate(hu, { opacity: [0, 1], transform: ["perspective(400px) rotateX(70deg)", "perspective(400px) rotateX(0deg)"] }, { duration: .55, delay: .55, ease });
  if (arrow) animate(arrow, { opacity: [0, 1], transform: ["translateX(-6px)", "translateX(0px)"] }, { duration: .35, delay: .4 });
  if (shine) animate(shine, { transform: ["translateX(-120%)", "translateX(260%)"] }, { duration: .9, delay: 1.05, ease: [.4, 0, .2, 1] });

  /* 7b. Szekciók finom beúszása (egyszer, görgetésre) */
  const groups = [
    [".situ__list li"], [".svc .sec-head", ".svc__item"], [".route .sec-head"], [".docs .sec-head", ".seg", ".seg__note", ".checklist li:not([hidden])", ".regado"],
    [".about__art", ".about__copy"], [".quote__head", ".qf", ".cb"], [".faq .sec-head", ".faq details"], [".contact__copy", ".contact__list"]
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
