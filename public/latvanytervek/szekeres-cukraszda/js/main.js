/* Szekeres Cukrászda – látványterv | DAEKON (5. kör). Adatot nem küld sehová. */
(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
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
    hdr.classList.toggle("is-solid", scrollY > 10);
    mbar.classList.toggle("is-on", scrollY > innerHeight * 0.5);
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

  /* Kirakatablak: kattintásra a cukrászda saját filmje (youtube-nocookie) */
  $("#filmPlay").addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = `https://www.youtube-nocookie.com/embed/${VIDEO_ID}?autoplay=1&rel=0&modestbranding=1&playsinline=1`;
    f.title = "Film a Szekeres Cukrászdáról";
    f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
    f.allowFullscreen = true;
    f.referrerPolicy = "strict-origin-when-cross-origin";
    $("#filmPlayer").replaceChildren(f);
    f.focus();
  });

  /* Térkép csak kattintásra (adatvédelem) */
  $("#mapLoad").addEventListener("click", () => {
    const f = document.createElement("iframe");
    f.src = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d1648.2602918636726!2d18.68475372616867!3d45.9905835186685!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x4742d6b2be222a5b%3A0x693b8305a47849ac!2sSzekeres%20Cukr%C3%A1szda!5e0!3m2!1shu!2shu!4v1763197922245!5m2!1shu!2shu";
    f.title = "Szekeres Cukrászda a Google Térképen";
    f.referrerPolicy = "no-referrer-when-downgrade";
    $("#map").replaceChildren(f);
  });

  /* Egyetlen, összehangolt nyitómozdulat: lehúzzák a napellenzőt, kiírják a cégtáblát, megjelenik a kirakat */
  if (M && !reduce) {
    const ease = [0.22, 0.61, 0.36, 1];
    M.animate(".front .awning", { transform: ["scaleY(0)", "scaleY(1)"] }, { duration: 0.9, ease: [0.34, 1.25, 0.64, 1], delay: 0.1 });
    M.animate($$(".sign [data-hero]"), { opacity: [0, 1], transform: ["translateY(10px)", "translateY(0px)"] }, { duration: 0.8, delay: M.stagger(0.1, { startDelay: 0.55 }), ease });
    M.animate(".window[data-hero]", { opacity: [0, 1], transform: ["translateY(24px)", "translateY(0px)"] }, { duration: 1, delay: 1, ease });
    setTimeout(() => $$("[data-hero]").forEach((el) => { if (getComputedStyle(el).opacity === "0") el.style.opacity = 1; }), 3000);
  }
})();
