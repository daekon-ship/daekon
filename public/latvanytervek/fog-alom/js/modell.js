/*
 * Fog-Alom – nyitókép: rétegenként felépülő vonalas modell (korona + felépítmény + implantátum).
 * Saját, függőség nélküli SVG-rajzoló. Szintvonalakból áll, mint egy szkennelt felület metszetei.
 *  - setProgress(0..1): alulról felfelé rajzolja ki a rétegeket (a Motion hajtja, lásd motion.js)
 *  - lassú forgás a függőleges tengely körül, csak ha látszik és a lap aktív; egérrel enyhe döntés
 *  - prefers-reduced-motion: egyetlen, teljes, álló kép
 */
(function () {
  'use strict';
  var svg = document.getElementById('modell');
  if (!svg) return;
  var NS = 'http://www.w3.org/2000/svg';
  var gV = document.getElementById('modellVonal'), gR = document.getElementById('modellRacs');
  var CX = 300, CY = 300, S = 170;            // vetítési középpont és lépték
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TAU = Math.PI * 2, SEG = 72;

  /* Halvány mérőrács a háttérben */
  for (var gx = 60; gx <= 540; gx += 40) { var l = document.createElementNS(NS, 'line'); l.setAttribute('x1', gx); l.setAttribute('x2', gx); l.setAttribute('y1', 20); l.setAttribute('y2', 700); gR.appendChild(l); }
  for (var gy = 20; gy <= 700; gy += 40) { var l2 = document.createElementNS(NS, 'line'); l2.setAttribute('x1', 40); l2.setAttribute('x2', 560); l2.setAttribute('y1', gy); l2.setAttribute('y2', gy); gR.appendChild(l2); }

  /* --- Geometria: gyűrűk (zárt metszetek) és a csavarmenet --- */
  function smooth(a, b, x) { var t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  var HZ = 1.12;                       // a korona magassági nyújtása
  function crownR(th, z) {             // a korona metszetének sugara adott szögnél és magasságban
    var bulge = 0.86 + 0.14 * Math.sin(Math.min(1, z / 0.86) * Math.PI * 0.72);
    var top = smooth(0.55, 0.86, z);
    var lobe = 1 + 0.07 * top * Math.cos(4 * (th - Math.PI / 4)) + 0.025 * Math.cos(2 * th);
    var k = bulge * lobe * (1 - 0.12 * top);
    return [0.98 * k * Math.cos(th), 0.84 * k * Math.sin(th)];
  }
  function circle(r, n, z) { var o = []; for (var i = 0; i < n; i++) { var t = TAU * i / n; o.push([r * Math.cos(t), r * Math.sin(t)]); } return { z: z, pts: o }; }
  var crownRings = [], NK = 12;
  for (var i = 0; i < NK; i++) {
    var z = 0.86 * i / (NK - 1), pts = [];
    for (var k = 0; k < SEG; k++) pts.push(crownR(TAU * k / SEG, z));
    crownRings.push({ z: z * HZ, pts: pts });
  }
  var cuspRings = [], cusps = [0.97, 0.945, 0.93, 0.955];
  for (var c = 0; c < 4; c++) {
    var ang = Math.PI / 4 + c * Math.PI / 2, ccx = 0.46 * Math.cos(ang), ccy = 0.46 * 0.84 * Math.sin(ang);
    for (var j = 0; j < 3; j++) {
      var u = (j + 1) / 4, zz = 0.86 + (cusps[c] - 0.86) * u, rr = 0.34 * Math.sqrt(1 - u), cp = [];
      for (var k2 = 0; k2 < 36; k2++) { var t2 = TAU * k2 / 36; cp.push([ccx + rr * Math.cos(t2), ccy + rr * 0.9 * Math.sin(t2)]); }
      cuspRings.push({ z: zz * HZ, pts: cp });
    }
  }
  // Hosszanti vonalak (meridiánok) – ettől lesz térbeli háló a metszetekből
  var MER = 12, meridians = [];
  for (var m = 0; m < MER; m++) {
    var thm = TAU * m / MER + 0.13, line = [];
    for (var q = 0; q <= 40; q++) { var zq = 0.86 * q / 40, pq = crownR(thm, zq); line.push([pq[0], pq[1], zq * HZ]); }
    meridians.push(line);
  }
  // Felépítmény: kúpos csonk, 3 metszet + 6 alkotó
  var abTop = -0.14, abBot = -0.50, abRt = 0.27, abRb = 0.33;
  var abut = [circle(abRb, 48, abBot), circle((abRt + abRb) / 2, 48, (abTop + abBot) / 2), circle(abRt, 48, abTop)];
  var abLines = [];
  for (var a = 0; a < 6; a++) { var ta = TAU * a / 6 + 0.3; abLines.push([[abRb * Math.cos(ta), abRb * Math.sin(ta), abBot], [abRt * Math.cos(ta), abRt * Math.sin(ta), abTop]]); }
  // Implantátum: perem + csavarmenet + csúcs
  var implTop = -0.68, implBot = -1.74;
  var implRings = [circle(0.20, 40, implBot + 0.02), circle(0.36, 48, implTop - 0.05), circle(0.36, 48, implTop)];
  var turns = 8, HS = turns * 40, helix = [];
  for (var h = 0; h <= HS; h++) {
    var uh = h / HS, zh = implTop - 0.09 - uh * (implTop - implBot - 0.16);
    var rh = 0.38 - 0.16 * smooth(0.72, 1, uh);
    helix.push([rh * Math.cos(uh * turns * TAU), rh * Math.sin(uh * turns * TAU), zh]);
  }
  helix.reverse();  // alulról felfelé épül

  // Rajzolási sorrend alulról felfelé (a felépülés iránya)
  var order = [{ kind: 'ring', r: implRings[0] }, { kind: 'poly', p: helix, cls: 'h' }, { kind: 'ring', r: implRings[1] }, { kind: 'ring', r: implRings[2] }];
  abut.forEach(function (r) { order.push({ kind: 'ring', r: r }); });
  order.push({ kind: 'group', list: abLines });
  crownRings.forEach(function (r) { order.push({ kind: 'ring', r: r }); });
  cuspRings.forEach(function (r) { order.push({ kind: 'ring', r: r }); });
  order.push({ kind: 'group', list: meridians, weight: 3 });

  /* --- Vetítés --- */
  var rot = 0.55, tilt = 0.40, tiltT = 0.40, progress = reduce ? 1 : 0;
  function proj(x, y, z) {
    var c = Math.cos(rot), s = Math.sin(rot);
    var xr = x * c - y * s, yr = x * s + y * c;   // yr > 0 → hátsó oldal
    return [CX + xr * S, CY - z * S * Math.cos(tilt) - yr * S * Math.sin(tilt) * 0.62, yr];
  }
  function ringPaths(pts, z, frac) {
    var n = pts.length, lim = Math.max(0, Math.round(n * frac)), f = '', b = '', prevBack = null, p0;
    for (var i = 0; i <= lim && i <= n; i++) {
      var pt = pts[i % n], p = proj(pt[0], pt[1], z), back = p[2] > 0;
      if (i === 0) { p0 = p; prevBack = back; (back ? (b += 'M') : (f += 'M')); if (back) b += p[0].toFixed(1) + ' ' + p[1].toFixed(1); else f += p[0].toFixed(1) + ' ' + p[1].toFixed(1); continue; }
      var seg = p[0].toFixed(1) + ' ' + p[1].toFixed(1);
      if (back === prevBack) { if (back) b += 'L' + seg; else f += 'L' + seg; }
      else { // váltás: az előző pontból indítunk új szakaszt a másik csoportban
        var q = proj(pts[(i - 1) % n][0], pts[(i - 1) % n][1], z), qs = q[0].toFixed(1) + ' ' + q[1].toFixed(1);
        if (back) b += 'M' + qs + 'L' + seg; else f += 'M' + qs + 'L' + seg;
      }
      prevBack = back;
    }
    return [f, b];
  }

  var pf = document.createElementNS(NS, 'path'), pb = document.createElementNS(NS, 'path'), ph = document.createElementNS(NS, 'path'), phb = document.createElementNS(NS, 'path');
  pb.setAttribute('class', 'b'); phb.setAttribute('class', 'hb'); pf.setAttribute('class', 'f'); ph.setAttribute('class', 'h');
  gV.appendChild(pb); gV.appendChild(phb); gV.appendChild(ph); gV.appendChild(pf);

  function polyPaths(pts, frac, out) {
    var lim = Math.round((pts.length - 1) * frac), prev = null;
    for (var k = 0; k <= lim; k++) {
      var p = proj(pts[k][0], pts[k][1], pts[k][2]), back = p[2] > 0, s = p[0].toFixed(1) + ' ' + p[1].toFixed(1);
      if (prev === null || back !== prev.back) out[back ? 1 : 0] += 'M' + (prev ? prev.s : s) + 'L' + s;
      else out[back ? 1 : 0] += 'L' + s;
      prev = { back: back, s: s };
    }
  }
  var weights = order.map(function (o) { return o.weight || 1; }), wsum = weights.reduce(function (a, b) { return a + b; }, 0);
  function render() {
    var F = ['', ''], H = ['', ''];
    var shown = progress * wsum, acc = 0;
    for (var i = 0; i < order.length; i++) {
      var frac = Math.min(1, Math.max(0, (shown - acc) / weights[i])); acc += weights[i];
      if (frac <= 0) break;
      var o = order[i];
      if (o.kind === 'ring') { var r = ringPaths(o.r.pts, o.r.z, frac); F[0] += r[0]; F[1] += r[1]; }
      else if (o.kind === 'poly') polyPaths(o.p, frac, H);
      else o.list.forEach(function (pl) { polyPaths(pl, frac, F); });
    }
    pf.setAttribute('d', F[0] || 'M0 0'); pb.setAttribute('d', F[1] || 'M0 0');
    ph.setAttribute('d', H[0] || 'M0 0'); phb.setAttribute('d', H[1] || 'M0 0');
  }

  /* --- Mozgás: forgás csak láthatóan, aktív lapon --- */
  var visible = true, raf = 0, last = 0;
  function loop(t) {
    raf = 0;
    if (!visible || document.hidden) return;
    var dt = last ? Math.min(0.05, (t - last) / 1000) : 0; last = t;
    rot += dt * 0.16;
    tilt += (tiltT - tilt) * Math.min(1, dt * 3);
    render();
    raf = requestAnimationFrame(loop);
  }
  function start() { if (!reduce && !raf) { last = 0; raf = requestAnimationFrame(loop); } }
  if (!reduce) {
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; if (visible) start(); }, { rootMargin: '80px' }).observe(svg);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) start(); });
    if (window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
      document.querySelector('.hero').addEventListener('pointermove', function (e) {
        var r = svg.getBoundingClientRect(); var ny = (e.clientY - (r.top + r.height / 2)) / r.height;
        tiltT = 0.40 + Math.max(-0.5, Math.min(0.5, ny)) * 0.22;
      }, { passive: true });
    }
  }
  render();

  window.FAModell = {
    setProgress: function (p) { progress = p; if (reduce || !raf) render(); },
    start: start
  };
  // Ha a Motion nem tölt be, a modell teljes állapotban induljon
  setTimeout(function () { if (!window.Motion && progress === 0) { progress = 1; start(); render(); } }, 2600);
})();
