/* Uziel Ltd. látványterv – interakciók. Build nélküli, függőség: Motion 11 (window.Motion). */
(function () {
  "use strict";
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };

  /* ---------- i18n (EN az alap HTML, HU a js/i18n-hu.js-ből) ---------- */
  var HU = window.UZIEL_HU || {};
  var EN = {
    "meta.title": doc.title,
    "meta.desc": $('meta[name="description"]').content,
    "meta.ogTitle": $('meta[property="og:title"]').content,
    "meta.ogDesc": $('meta[property="og:description"]').content,
    "menu.open": "Open menu",
    "menu.close": "Close menu",
    "form.err": "Please complete the fields marked in red.",
    "form.ok": "Thank you. This is a demo: no data has been sent. On the live site your quote request would be submitted here."
  };
  $$("[data-i18n]").forEach(function (el) { el._en = el.textContent; });
  $$("[data-i18n-html]").forEach(function (el) { el._enHtml = el.innerHTML; });
  $$("[data-i18n-attr]").forEach(function (el) {
    el._enAttr = {};
    el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
      var a = pair.split(":")[0]; el._enAttr[a] = el.getAttribute(a);
    });
  });
  var lang = "en";
  function t(key) { return lang === "hu" ? (HU[key] || EN[key] || "") : (EN[key] || ""); }
  function setLang(l, persist) {
    lang = l === "hu" ? "hu" : "en";
    root.lang = lang;
    $$("[data-i18n]").forEach(function (el) {
      var v = lang === "hu" ? HU[el.getAttribute("data-i18n")] : el._en;
      if (v != null) el.textContent = v;
    });
    $$("[data-i18n-html]").forEach(function (el) {
      var v = lang === "hu" ? HU[el.getAttribute("data-i18n-html")] : el._enHtml;
      if (v != null) el.innerHTML = v;
    });
    $$("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var p = pair.split(":"), a = p[0], k = p[1];
        var v = lang === "hu" ? HU[k] : el._enAttr[a];
        if (v != null) el.setAttribute(a, v);
      });
    });
    doc.title = t("meta.title");
    $('meta[name="description"]').content = t("meta.desc");
    $('meta[property="og:title"]').content = t("meta.ogTitle");
    $('meta[property="og:description"]').content = t("meta.ogDesc");
    $('meta[property="og:locale"]').content = lang === "hu" ? "hu_HU" : "en_GB";
    $$(".lang button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.lang === lang)); });
    syncMenuLabel();
    if (persist) {
      try { localStorage.setItem("uziel-lang", lang); } catch (e) {}
      var u = new URL(location.href);
      if (lang === "hu") u.searchParams.set("lang", "hu"); else u.searchParams.delete("lang");
      history.replaceState(null, "", u.pathname + u.search + u.hash);
    }
  }
  $$(".lang button").forEach(function (b) { b.addEventListener("click", function () { setLang(b.dataset.lang, true); }); });

  /* ---------- mobile menu ---------- */
  var header = $(".site-header"), nav = $("#main-nav"), toggle = $(".menu-toggle");
  function syncMenuLabel() {
    if (toggle) toggle.setAttribute("aria-label", t(toggle.getAttribute("aria-expanded") === "true" ? "menu.close" : "menu.open"));
  }
  function setMenu(open) {
    toggle.setAttribute("aria-expanded", String(open));
    nav.classList.toggle("open", open);
    doc.body.style.overflow = open ? "hidden" : "";
    doc.body.classList.toggle("menu-open", open);
    syncMenuLabel();
  }
  toggle.addEventListener("click", function () { setMenu(toggle.getAttribute("aria-expanded") !== "true"); });
  nav.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
  doc.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); toggle.focus(); } });
  window.addEventListener("resize", function () { if (window.innerWidth > 1024 && nav.classList.contains("open")) setMenu(false); });
  window.addEventListener("scroll", function () { header.classList.toggle("scrolled", window.scrollY > 30); }, { passive: true });

  /* ---------- image fallback (Commons thumb → Special:FilePath → hide) ---------- */
  function guard(img) {
    img.addEventListener("error", function () {
      var fb = img.getAttribute("data-fallback");
      if (fb && !img._fb) { img._fb = 1; img.removeAttribute("srcset"); img.src = fb; }
      else img.classList.add("is-broken");
    });
    if (img.complete && img.naturalWidth === 0 && img.getAttribute("src")) img.dispatchEvent(new Event("error"));
  }
  $$("img[data-fallback]").forEach(guard);

  /* ---------- hero: slow crossfade between three scenes ---------- */
  var slides = $$(".hero-slide"), dots = $$(".scenes li"), credit = $(".hero-credit-text");
  var cur = 0, timer = null, loaded = false;
  function loadRest() {
    if (loaded) return; loaded = true;
    $$("img[data-lazy-hero]").forEach(function (img) {
      $$("source[data-srcset]", img.parentNode).forEach(function (so) { so.srcset = so.getAttribute("data-srcset"); });
      img.src = img.getAttribute("data-src");
    });
  }
  function show(i) {
    cur = (i + slides.length) % slides.length;
    slides.forEach(function (s, k) { s.classList.toggle("is-active", k === cur); });
    dots.forEach(function (d, k) { d.classList.remove("is-active"); if (k === cur) { void d.offsetWidth; d.classList.add("is-active"); } });
    if (credit) credit.textContent = slides[cur].getAttribute("data-credit");
  }
  function schedule() { clearInterval(timer); if (!reduce) timer = setInterval(function () { if (!doc.hidden) show(cur + 1); }, 7000); }
  dots.forEach(function (d, k) { $("button", d).addEventListener("click", function () { loadRest(); show(k); schedule(); }); });
  window.addEventListener("load", function () {
    var go = function () { loadRest(); schedule(); };
    if ("requestIdleCallback" in window) requestIdleCallback(go, { timeout: 2500 }); else setTimeout(go, 1200);
  });


  /* ---------- services accordion ---------- */
  $$(".acc-item").forEach(function (item) {
    var btn = $("button", item), panel = $(".acc-panel", item);
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") !== "true";
      btn.setAttribute("aria-expanded", String(open));
      item.classList.toggle("is-open", open);
      var M = window.Motion;
      if (open) {
        panel.hidden = false;
        if (M && !reduce) M.animate(panel, { height: [0, panel.scrollHeight + "px"], opacity: [0, 1] }, { duration: 0.45, ease: [0.22, 0.7, 0.12, 1] }).finished.then(function () { panel.style.height = ""; });
      } else if (M && !reduce) {
        M.animate(panel, { height: [panel.scrollHeight + "px", 0], opacity: [1, 0] }, { duration: 0.35, ease: [0.22, 0.7, 0.12, 1] }).finished.then(function () { panel.hidden = true; panel.style.height = ""; });
      } else panel.hidden = true;
    });
  });

  /* ---------- cross-section tabs ---------- */
  var tabs = $$(".xsec-tabs [role=tab]");
  function selectTab(tab) {
    tabs.forEach(function (x) {
      var on = x === tab;
      x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1;
      $("#" + x.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (tab, i) {
    tab.addEventListener("click", function () { selectTab(tab); });
    tab.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        var n = tabs[(i + (e.key === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length]; selectTab(n); n.focus();
      }
    });
  });
  // simplified carcass profile (drawn once)
  var teeth = $("#teeth");
  if (teeth) {
    var ns = "http://www.w3.org/2000/svg", n = 36, d = "";
    for (var i = 0; i < n; i++) {
      var a0 = (i / n) * Math.PI * 2, a1 = ((i + 0.5) / n) * Math.PI * 2;
      var r0 = 66, r1 = 80;
      d += "M" + (Math.cos(a0) * r0).toFixed(1) + " " + (Math.sin(a0) * r0).toFixed(1) +
        " L" + (Math.cos(a0) * r1).toFixed(1) + " " + (Math.sin(a0) * r1).toFixed(1) +
        " A" + r1 + " " + r1 + " 0 0 1 " + (Math.cos(a1) * r1).toFixed(1) + " " + (Math.sin(a1) * r1).toFixed(1) +
        " L" + (Math.cos(a1) * r0).toFixed(1) + " " + (Math.sin(a1) * r0).toFixed(1) + " ";
    }
    var p = doc.createElementNS(ns, "path"); p.setAttribute("d", d); teeth.appendChild(p);
  }

  /* ---------- nav + service index scroll-spy ---------- */
  if ("IntersectionObserver" in window) {
    var navLinks = $$(".main-nav a[href^='#']");
    var secIO = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        var map = { field: "services", home: "" }; var id = (e.target.id in map) ? map[e.target.id] : e.target.id;
        navLinks.forEach(function (a) { a.classList.toggle("is-current", a.getAttribute("href") === "#" + id); });
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    $$("main > section[id]").forEach(function (s) { secIO.observe(s); });


  }

  /* ---------- reveal + hero intro with Motion ---------- */
  function motionReady() {
    var M = window.Motion;
    if (!M || reduce) { root.classList.add("motion-off"); return; }
    M.animate(".hero-inner > *", { opacity: [0, 1], y: [14, 0] }, { duration: 0.9, delay: M.stagger(0.09), ease: [0.2, 0.7, 0.1, 1] });
    M.inView(".reveal", function (info) { var el = info.target || info;
      M.animate(el, { opacity: [0, 1], y: [14, 0] }, { duration: 0.8, ease: [0.2, 0.7, 0.1, 1] });
    }, { margin: "0px 0px -8% 0px" });
    if (M.scroll) {
      var bimg = $(".band-media img"), band = $(".band");
      if (bimg && band) M.scroll(M.animate(bimg, { y: ["-8%", "8%"] }, { ease: "linear" }), { target: band, offset: ["start end", "end start"] });
    }
    M.inView(".flow", function (info) { var el = info.target || info;
      M.animate($$("li", el), { opacity: [0, 1], x: [-10, 0] }, { duration: 0.6, delay: M.stagger(0.08) });
    }, { amount: 0.3 });

    M.inView(".xsec", function (info) { var el = info.target || info;
      M.animate($$(".mk", el), { opacity: [0, 1], scale: [0.6, 1] }, { duration: 0.5, delay: M.stagger(0.18, { startDelay: 0.3 }) });
    }, { amount: 0.3 });
  }
  if (window.Motion) motionReady(); else window.addEventListener("load", motionReady);
  setTimeout(function () { if (!window.Motion) root.classList.add("motion-off"); }, 3000);

  /* ---------- hide mobile action bar while the enquiry form is on screen ---------- */
  if ("IntersectionObserver" in window) {
    new IntersectionObserver(function (es) { doc.body.classList.toggle("form-visible", es[0].isIntersecting); }, { threshold: 0.15 }).observe($("#rfq"));
  }

  /* ---------- demo form ---------- */
  var form = $("#rfq"), status = $(".f-status", form);
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = [];
    $$("input,select,textarea", form).forEach(function (f) {
      var ok = f.checkValidity() && String(f.value).trim() !== "";
      f.classList.toggle("is-invalid", !ok); f.setAttribute("aria-invalid", String(!ok));
      if (!ok) bad.push(f);
    });
    if (bad.length) { status.className = "f-status err"; status.textContent = t("form.err"); bad[0].focus(); return; }
    status.className = "f-status ok"; status.textContent = t("form.ok"); form.reset();
  });

  /* ---------- start language ---------- */
  var q = new URLSearchParams(location.search).get("lang"), saved = null;
  try { saved = localStorage.getItem("uziel-lang"); } catch (e) {}
  setLang(q || saved || "en", false);
})();
