/* Szekeres Cukrászda – látványterv | DAEKON (6. kör)
   A cukrászda saját filmje végig az oldalon: minden blokkban más részlet fut némítva, ismétlődve.
   Adatot nem küld sehová. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const saveData = !!(navigator.connection && navigator.connection.saveData);
  const M = window.Motion;
  const VIDEO_ID = "BLIJmcK_5Ms";
  const SEG = 14; // másodperc: ennyi ideig fut egy részlet, utána elölről
  if (!M || reduce) root.classList.remove("js-motion");

  /* Logó: ha a külső kép nem tölt be, szöveges név jelenik meg */
  $$(".brand__logo").forEach((img) => {
    const fail = () => img.parentElement.classList.add("no-logo");
    if (img.complete && img.naturalWidth === 0) fail(); else img.addEventListener("error", fail, { once: true });
  });

  /* Fejléc, mobil sáv */
  const hdr = $("#hdr"), mbar = $("#mbar");
  const onScroll = () => { hdr.classList.toggle("is-solid", scrollY > 10); mbar.classList.toggle("is-on", scrollY > innerHeight * 0.6); };
  addEventListener("scroll", onScroll, { passive: true }); onScroll();

  /* Mobilmenü */
  const burger = $("#burger"), nav = $("#nav");
  const setMenu = (open) => {
    burger.setAttribute("aria-expanded", String(open));
    $(".sr", burger).textContent = open ? "Menü bezárása" : "Menü megnyitása";
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("menu-open", open);
  };
  burger.addEventListener("click", () => setMenu(burger.getAttribute("aria-expanded") !== "true"));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  matchMedia("(min-width: 821px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

  /* Aktív menüpont */
  const links = $$(".nav ul a");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((ents) => ents.forEach((en) => {
      if (en.isIntersecting) links.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + en.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    links.forEach((a) => { const s = $(a.getAttribute("href")); s && io.observe(s); });
  }

  /* ---------- Film-hátterek: YouTube IFrame API, részletismétlés ---------- */
  const players = [];
  let paused = false, apiReq = null;
  const loadAPI = () => apiReq || (apiReq = new Promise((res) => {
    if (window.YT && YT.Player) return res();
    const prev = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = () => { prev && prev(); res(); };
    const s = document.createElement("script"); s.src = "https://www.youtube.com/iframe_api"; s.async = true;
    document.head.appendChild(s);
  }));

  const makePlayer = (box) => {
    if (box.dataset.ready) return; box.dataset.ready = "1";
    const frac = parseFloat(box.dataset.yt) || 0;
    const el = document.createElement("div"); box.appendChild(el);
    const rec = { box, start: 0, p: null, visible: true, seg: parseFloat(box.dataset.seg) || SEG, hq: box.classList.contains("vbg--hq") };
    const startAt = () => {
      const d = rec.p.getDuration() || 0;
      rec.start = d ? Math.max(0, Math.min(d - rec.seg - 1, d * frac)) : 0;
      rec.p.seekTo(rec.start, true);
    };
    rec.p = new YT.Player(el, {
      host: "https://www.youtube-nocookie.com",
      videoId: VIDEO_ID,
      playerVars: { vq: "hd2160", autoplay: 1, mute: 1, controls: 0, playsinline: 1, rel: 0, modestbranding: 1, iv_load_policy: 3, disablekb: 1, fs: 0, cc_load_policy: 0, origin: location.origin },
      events: {
        onReady: (e) => { e.target.mute(); startAt(); if (!paused && rec.visible) e.target.playVideo(); },
        onStateChange: (e) => {
          if (e.data === YT.PlayerState.PLAYING) {
            if (!rec.start && frac) startAt();
            // Nyitókép: csak akkor tűnik fel, ha már legalább HD minőségben fut (vagy 3,5 mp után)
            if (rec.hq && !rec.shown) {
              const t0 = Date.now();
              const wait = () => {
                let q = ""; try { q = rec.p.getPlaybackQuality(); } catch (_) {}
                if (/hd1080|hd1440|hd2160|highres/.test(q) || Date.now() - t0 > 3500) { rec.shown = true; box.classList.add("is-on"); }
                else setTimeout(wait, 250);
              };
              wait();
            } else setTimeout(() => box.classList.add("is-on"), 400);
            $("#vToggle").hidden = false;
          }
          if (e.data === YT.PlayerState.ENDED) { rec.p.seekTo(rec.start, true); rec.p.playVideo(); }
        }
      }
    });
    rec.p.getIframe && setTimeout(() => { const f = rec.p.getIframe(); f && f.setAttribute("tabindex", "-1"); f && (f.title = "Szekeres Cukrászda – filmrészlet (némítva)"); }, 0);
    players.push(rec);
  };
  // Részletismétlés: ha a lejátszás túlmegy a részleten, vissza az elejére
  setInterval(() => players.forEach((r) => {
    try { if (r.p.getPlayerState && r.p.getPlayerState() === 1 && r.p.getCurrentTime() > r.start + r.seg) r.p.seekTo(r.start, true); } catch (_) {}
  }), 500);

  if (!reduce && !saveData && "IntersectionObserver" in window) {
    const vio = new IntersectionObserver((ents) => ents.forEach((en) => {
      const box = en.target;
      if (en.isIntersecting && !box.dataset.ready) loadAPI().then(() => makePlayer(box));
      const r = players.find((x) => x.box === box);
      if (r) {
        r.visible = en.isIntersecting;
        try { if (en.isIntersecting && !paused) r.p.playVideo(); else r.p.pauseVideo(); } catch (_) {}
      }
    }), { rootMargin: "200px 0px" });
    $$(".vbg[data-yt]").forEach((b) => vio.observe(b));
  }

  const vt = $("#vToggle");
  vt.addEventListener("click", () => {
    paused = !paused;
    vt.setAttribute("aria-pressed", String(paused));
    vt.textContent = paused ? "Videók indítása" : "Videók megállítása";
    players.forEach((r) => { try { paused ? r.p.pauseVideo() : r.visible && r.p.playVideo(); } catch (_) {} });
  });

  /* ---------- Teljes film hanggal, teljes képernyős ablakban ---------- */
  const modal = $("#filmModal"), box = $("#filmBox");
  let lastFocus = null;
  const openFilm = () => {
    lastFocus = document.activeElement;
    players.forEach((r) => { try { r.p.pauseVideo(); } catch (_) {} });
    const f = document.createElement("iframe");
    f.src = `https://www.youtube-nocookie.com/embed/${VIDEO_ID}?autoplay=1&rel=0&modestbranding=1&playsinline=1`;
    f.title = "Szekeres Cukrászda – a teljes film";
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    box.replaceChildren(f);
    modal.hidden = false; document.body.style.overflow = "hidden";
    $("#filmClose").focus();
    if (M && !reduce) M.animate(modal, { opacity: [0, 1] }, { duration: 0.35 });
  };
  const closeFilm = () => {
    box.replaceChildren(); modal.hidden = true; document.body.style.overflow = "";
    if (!paused) players.forEach((r) => { try { r.visible && r.p.playVideo(); } catch (_) {} });
    lastFocus && lastFocus.focus();
  };
  $$("[data-film]").forEach((b) => b.addEventListener("click", openFilm));
  $("#filmClose").addEventListener("click", closeFilm);
  modal.addEventListener("click", (e) => { if (e.target === modal) closeFilm(); });
  addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    if (!modal.hidden) closeFilm();
    else if (nav.classList.contains("is-open")) { setMenu(false); burger.focus(); }
  });

  /* Térkép csak kattintásra (adatvédelem) */
  $("#mapLoad").addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1648.2602918636726!2d18.68475372616867!3d45.9905835186685!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4742d6b2be222a5b%3A0x693b8305a47849ac!2sSzekeres%20Cukr%C3%A1szda!5e0!3m2!1shu!2shu!4v1763197922245!5m2!1shu!2shu";
    f.title = "Szekeres Cukrászda a Google Térképen";
    f.referrerPolicy = "no-referrer-when-downgrade";
    $("#map").replaceChildren(f);
  });

  /* Nyitómozdulat: a felirat a film fölött úszik be */
  if (M && !reduce) {
    M.animate($$(".hero [data-hero]"), { opacity: [0, 1], transform: ["translateY(12px)", "translateY(0px)"] }, { duration: 0.9, delay: M.stagger(0.12, { startDelay: 0.3 }), ease: [0.22, 0.61, 0.36, 1] });
    setTimeout(() => $$("[data-hero]").forEach((el) => { if (getComputedStyle(el).opacity === "0") el.style.opacity = 1; }), 3000);
  }
})();
