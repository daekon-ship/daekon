/* Szekeres Cukrászda – látványterv V2 („Kirakat”) | DAEKON
   A cukrászda filmje csak a kezdőlapon fut, végig, hanggal (első érintésre).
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
  if (!M || reduce) root.classList.remove("js-motion");

  /* Logó: ha a külső kép nem tölt be, szöveges név jelenik meg */
  $$(".brand__logo").forEach((img) => {
    const fail = () => img.parentElement.classList.add("no-logo");
    if (img.complete && img.naturalWidth === 0) fail(); else img.addEventListener("error", fail, { once: true });
  });

  /* Fejléc, mobil sáv */
  const hdr = $("#hdr"), mbar = $("#mbar");
  const onScroll = () => {
    hdr.classList.toggle("is-solid", scrollY > 10); mbar.classList.toggle("is-on", scrollY > innerHeight * 0.6);
    const f = document.querySelector(".sndfloat"); if (f && !f.hidden) f.classList.toggle("is-on", scrollY > innerHeight * 0.6);
  };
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
  addEventListener("keydown", (e) => { if (e.key === "Escape" && nav.classList.contains("is-open")) { setMenu(false); burger.focus(); } });
  matchMedia("(min-width: 821px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

  /* Aktív menüpont */
  const links = $$(".nav ul a");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((ents) => ents.forEach((en) => {
      if (en.isIntersecting) links.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === "#" + en.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    links.forEach((a) => { const s = $(a.getAttribute("href")); s && io.observe(s); });
  }

  /* ---------- Kezdőlap: a cukrászda filmje, végig, ismétlődve, hanggal ----------
     A böngészők nem engedik a hangos automatikus lejátszást: a film némítva indul,
     és a látogató első érintésére / kattintására / billentyűjére bekapcsol a hang. */
  const heroBox = $(".hero .vbg");
  const soundBtn = $("#soundBtn"), vt = $("#vToggle"), hctl = $("#hctl");
  const VOL = 20; // halk háttérhang (0–100)
  const sndBtns = $$("[data-snd]"), sndFloat = $(".sndfloat");
  let player = null, ready = false, userMuted = false, paused = false, soundOn = false, wantSound = false, decided = false;
  const gate = $("#gate");
  // Az előző verzió szerint: a film 6%-ánál kezdődő, 40 mp-es részlet ismétlődik (benne a film vágásaival)
  const FRAC = parseFloat(heroBox && heroBox.dataset.yt) || 0, SEGLEN = parseFloat(heroBox && heroBox.dataset.seg) || 40;
  let segStart = 0;
  // Érintőképernyő (telefon, tablet): itt a hangos automatikus indítás sosem sikerül, a kísérlet csak akadást
  // és a YouTube saját gombjait mutatná. Ezért a film azonnal, csendben fut a választó mögött.
  const touch = matchMedia("(hover:none) and (pointer:coarse)").matches;
  // A YouTube töltésjelzője / lejátszás-gombja soha ne látsszon: töltés közben a film elhalványul
  let fadeT = 0, looping = false;
  const showFilm = () => { clearTimeout(fadeT); heroBox.classList.add("is-on"); };
  const hideFilmSoon = (ms) => { clearTimeout(fadeT); fadeT = setTimeout(() => heroBox.classList.remove("is-on"), ms); };
  const toStart = () => { try { player.seekTo(segStart, true); } catch (_) {} };
  const calcStart = () => {
    let d = 0; try { d = player.getDuration() || 0; } catch (_) {}
    if (d) segStart = Math.max(0, Math.min(d - SEGLEN - 1, d * FRAC));
    return d;
  };

  const setSoundUI = () => {
    soundBtn.setAttribute("aria-pressed", String(soundOn));
    soundBtn.setAttribute("aria-label", soundOn ? "Hang kikapcsolása" : "Hang bekapcsolása");
    const tip = document.getElementById("hctlTip"); if (tip) tip.classList.toggle("is-gone", soundOn || userMuted);
    sndBtns.forEach((b) => { b.setAttribute("aria-pressed", String(soundOn)); b.setAttribute("aria-label", soundOn ? "Zene kikapcsolása" : "Zene bekapcsolása"); });
  };
  // Hang bekapcsolása halkan (VOL). Csak valódi felhasználói mozdulatból (kattintás, érintés felengedése, billentyű) működik.
  // Utána ellenőrizzük, hogy tényleg szól-e; ha a böngésző nem engedte, a következő mozdulatnál újrapróbáljuk.
  const unmute = () => {
    if (!ready) return;
    try { player.unMute(); player.setVolume(VOL); if (!paused) player.playVideo(); } catch (_) {}
    setTimeout(() => {
      let muted = true, state = -1;
      try { muted = player.isMuted(); state = player.getPlayerState(); } catch (_) {}
      if (!muted && state === 1) { soundOn = true; }
      else {
        soundOn = false;
        // Ha a böngésző a hangos lejátszás miatt megállította, némítva fusson tovább
        try { if (state !== 1 && !paused) { player.mute(); player.playVideo(); } } catch (_) {}
      }
      setSoundUI();
    }, 700);
  };
  const mute = () => { if (!ready) return; try { player.mute(); } catch (_) {} soundOn = false; setSoundUI(); };
  // A film indítása a látogató választása szerint (felhasználói mozdulatból hívva → hanggal is indulhat)
  const startFilm = (withSound) => {
    decided = true; wantSound = withSound;
    if (!ready) return; // betöltés után az onReady elindítja
    paused = false; vt.setAttribute("aria-pressed", "false");
    try {
      if (withSound) { userMuted = false; player.unMute(); player.setVolume(VOL); }
      else { userMuted = true; player.mute(); }
      let cur = -1; try { cur = player.getPlayerState(); } catch (_) {}
      if (cur !== 1) toStart(); // ha már fut (telefonon csendben), nem ugrunk vissza: nincs akadás
      player.playVideo();
    } catch (_) {}
    setTimeout(() => {
      let st = -1, m = true; try { st = player.getPlayerState(); m = player.isMuted(); } catch (_) {}
      soundOn = withSound && st === 1 && !m;
      // Ha a böngésző hanggal mégsem engedte (pl. iPhone + YouTube), némítva fusson, a hanggomb marad
      if (st !== 1) { try { player.mute(); player.playVideo(); } catch (_) {} }
      setSoundUI();
    }, 800);
  };
  const showGate = () => {
    if (!gate || decided) return;
    gate.hidden = false; // nem modális: a nyitókép és az oldal közben is használható
  };
  const closeGate = () => { if (!gate || gate.hidden) return; gate.classList.add("is-leaving"); setTimeout(() => { gate.hidden = true; gate.classList.remove("is-leaving"); }, 500); };
  if (gate) {
    $("#gateSound").addEventListener("click", () => { closeGate(); startFilm(true); });
    $("#gateMute").addEventListener("click", () => { closeGate(); startFilm(false); });
    gate.addEventListener("keydown", (e) => { if (e.key === "Escape") { closeGate(); startFilm(false); } });
  }
  const loadAPI = () => new Promise((res) => {
    if (window.YT && YT.Player) return res();
    window.onYouTubeIframeAPIReady = res;
    const s = document.createElement("script"); s.src = "https://www.youtube.com/iframe_api"; s.async = true;
    document.head.appendChild(s);
  });

  const heroEl = $(".hero");
  // Tartalék: ha a film nem töltődik be (letiltott YouTube, hálózat, adatkímélés), a nyitókép
  // a háttérfotóra (ha van, .has-poster) vagy egy rövidebb, nyugodt zöld felületre vált
  const noFilm = () => { if (!heroEl) return; heroEl.classList.add("no-film"); if (gate) gate.hidden = true; if (hctl) hctl.hidden = true; };
  if (heroBox && heroBox.dataset.poster) { heroBox.style.setProperty("--poster", `url("${heroBox.dataset.poster}")`); heroEl.classList.add("has-poster"); }
  if (!heroBox || saveData) noFilm();
  if (heroBox && !saveData) {
    setTimeout(() => { if (!ready) noFilm(); }, 8000);
    loadAPI().then(() => {
      const el = document.createElement("div"); heroBox.appendChild(el);
      player = new YT.Player(el, {
        host: "https://www.youtube-nocookie.com",
        videoId: VIDEO_ID,
        playerVars: { autoplay: 0, mute: 0, controls: 0, playsinline: 1, rel: 0, modestbranding: 1, iv_load_policy: 3, disablekb: 1, fs: 0, origin: location.origin },
        events: {
          // Lejátszási hiba (pl. letiltott beágyazás): a zöld háttér marad, a vezérlők eltűnnek
          onError: () => { ready = false; heroBox.classList.remove("is-on"); noFilm(); },
          onReady: (e) => {
            ready = true; heroEl.classList.remove("no-film");
            const f = e.target.getIframe(); f.setAttribute("tabindex", "-1"); f.title = "Szekeres Cukrászda – film";
            calcStart();
            hctl.hidden = false; sndBtns.forEach((b) => (b.hidden = false)); mbar.classList.add("has-snd");
            if (decided) { startFilm(wantSound); return; }
            if (reduce) { showGate(); return; }
            if (touch) { e.target.mute(); toStart(); e.target.playVideo(); showGate(); return; }
            // 1. kísérlet: rögtön hanggal (ahol a böngésző engedi, pl. visszatérő látogató Chrome-ban)
            e.target.unMute(); e.target.setVolume(VOL); toStart(); e.target.playVideo();
            setTimeout(() => {
              if (decided) return;
              let ok = false; try { ok = player.getPlayerState() === 1 && !player.isMuted(); } catch (_) {}
              if (ok) { decided = true; soundOn = true; setSoundUI(); }
              else { try { player.pauseVideo(); } catch (_) {} showGate(); }
            }, 1600);
          },
          onStateChange: (e) => {
            if (e.data === YT.PlayerState.PLAYING) { looping = false; clearTimeout(fadeT); fadeT = setTimeout(showFilm, 300); }
            // töltés vagy nem kért megállás: elhalványul, hogy a YouTube felülete ne látsszon
            else if (e.data === 3 || (e.data === YT.PlayerState.PAUSED && !paused) || e.data === -1) hideFilmSoon(looping ? 0 : 250);
            if (e.data === YT.PlayerState.PLAYING && !segStart && FRAC && calcStart()) toStart();
            if (e.data === YT.PlayerState.ENDED) { toStart(); player.playVideo(); }
          }
        }
      });
    });

    setInterval(() => {
      if (!ready) return;
      try {
        // A részlet vége előtt finoman elhalványul, visszaugrik, és újra előtűnik: nincs látható akadás
        if (!looping && player.getPlayerState() === 1 && player.getCurrentTime() > segStart + SEGLEN - 0.8) {
          looping = true; heroBox.classList.remove("is-on");
          setTimeout(() => { toStart(); setTimeout(() => { looping = false; }, 1500); }, 650);
        }
      } catch (_) {}
    }, 400);

    // Első felhasználói mozdulatra bekapcsol a hang (ha nem némította le saját maga)
    const firstGesture = (e) => {
      if (e.target.closest && (e.target.closest("#soundBtn") || e.target.closest("#vToggle") || e.target.closest("[data-snd]"))) return;
      if (e.type === "keydown" && e.key === "Escape" && !gate.hidden) { closeGate(); startFilm(false); return; }
      if (e.type === "keydown" && ["Escape", "Tab", "Shift", "Alt", "Control", "Meta"].includes(e.key)) return;
      if (e.target.closest && e.target.closest("#gate")) return;
      // Ha a választó látszik, de a látogató máshová kattint: zenével indul (ezt kérte az ügyfél), a választó eltűnik
      if (!gate.hidden) { if (e.type === "touchend") return; /* görgetés nem választás */ closeGate(); startFilm(true); return; }
      if (decided && !reduce && !userMuted && !soundOn) unmute();
    };
    // Csak a böngésző által „engedélynek” számító események: kattintás, érintés vége, billentyű
    ["click", "touchend", "keydown"].forEach((t) => addEventListener(t, firstGesture, { passive: true, capture: true }));

    const toggleSound = () => {
      if (soundOn) { userMuted = true; mute(); } else { userMuted = false; paused = false; vt.setAttribute("aria-pressed", "false"); vt.setAttribute("aria-label", "Film megállítása"); unmute(); }
    };
    soundBtn.addEventListener("click", toggleSound);
    sndBtns.forEach((b) => b.addEventListener("click", toggleSound));
    vt.addEventListener("click", () => {
      if (!ready) return;
      paused = !paused;
      try { paused ? player.pauseVideo() : player.playVideo(); } catch (_) {}
      vt.setAttribute("aria-pressed", String(paused));
      vt.setAttribute("aria-label", paused ? "Film indítása" : "Film megállítása");
    });
    // Ha némítva fut és kiment a képből: szünet (hanggal tovább szól görgetés közben is)
    if ("IntersectionObserver" in window) new IntersectionObserver(([en]) => {
      if (!ready || !decided || paused || soundOn) return;
      try { en.isIntersecting ? player.playVideo() : player.pauseVideo(); } catch (_) {}
    }).observe(heroBox);
  } else if (soundBtn) {
    // Adatkímélő mód: nincs háttérfilm, a gomb a YouTube-on nyitja meg
    soundBtn.addEventListener("click", () => open(`https://www.youtube.com/watch?v=${VIDEO_ID}`, "_blank", "noopener"));
    hctl.hidden = false; vt.hidden = true;
  }

  /* Térkép csak kattintásra (adatvédelem) */
  $("#mapLoad").addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1648.2602918636726!2d18.68475372616867!3d45.9905835186685!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4742d6b2be222a5b%3A0x693b8305a47849ac!2sSzekeres%20Cukr%C3%A1szda!5e0!3m2!1shu!2shu!4v1763197922245!5m2!1shu!2shu";
    f.title = "Szekeres Cukrászda a Google Térképen";
    f.referrerPolicy = "no-referrer-when-downgrade";
    $("#map").replaceChildren(f);
  });

  /* Görgetéses megjelenés: pultkártya, évszám-szalag, nemzedékek – egyszer, visszafogottan */
  if (M && !reduce) {
    const ease = [0.22, 0.61, 0.36, 1];
    $$("[data-rv]").forEach((el) => M.inView(el, () => {
      M.animate(el, { opacity: [0, 1], transform: ["translateY(18px)", "translateY(0px)"] }, { duration: 0.8, ease });
    }, { amount: 0.15 }));
    $$("[data-rv-kids]").forEach((el) => M.inView(el, () => {
      M.animate([...el.children], { opacity: [0, 1], transform: ["translateY(14px)", "translateY(0px)"] }, { duration: 0.7, delay: M.stagger(0.12), ease });
    }, { amount: 0.1 }));
    const tl = $(".tl");
    if (tl) {
      tl.style.setProperty("--tl", 0);
      [...tl.children].forEach((li) => (li.style.opacity = 0));
      M.inView(tl, () => {
        M.animate(0, 1, { duration: 1.4, ease, onUpdate: (v) => tl.style.setProperty("--tl", v) });
        M.animate([...tl.children], { opacity: [0, 1], transform: ["translateY(8px)", "translateY(0px)"] }, { duration: 0.5, delay: M.stagger(0.1, { startDelay: 0.15 }), ease });
      }, { amount: 0.3 });
    }
    // Biztonsági háló: ami 4 mp után is láthatatlan és a képen van, megjelenik
    setTimeout(() => $$("[data-rv],[data-rv-kids] > *,.tl > li").forEach((el) => { if (getComputedStyle(el).opacity === "0" && el.getBoundingClientRect().top < innerHeight) el.style.opacity = 1; }), 4000);
  }

  /* Nyitómozdulat: a felirat a film fölött úszik be */
  if (M && !reduce) {
    M.animate($$(".hero [data-hero]"), { opacity: [0, 1], transform: ["translateY(12px)", "translateY(0px)"] }, { duration: 0.9, delay: M.stagger(0.12, { startDelay: 0.3 }), ease: [0.22, 0.61, 0.36, 1] });
    setTimeout(() => $$("[data-hero]").forEach((el) => { if (getComputedStyle(el).opacity === "0") el.style.opacity = 1; }), 3000);
  }
})();
