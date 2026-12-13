/* Fintech Tunisia: lightweight animated backgrounds (canvas). <canvas class="fxbg" data-anim="network|constellation|flow|grid|globe|drift"> */
(function () {
  "use strict";
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var RTL = document.documentElement.dir === "rtl";
  var RED = [227, 30, 36];
  function rgba(c, a) { return "rgba(" + c[0] + "," + c[1] + "," + c[2] + "," + a + ")"; }
  var seed = 7; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }

  function setup(cv) {
    var ctx = cv.getContext("2d"), mode = cv.getAttribute("data-anim"), host = cv.parentElement;
    var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), st = {}, mouse = { x: -9999, y: -9999 }, running = false, t0 = performance.now();
    var dark = cv.getAttribute("data-tone") === "dark", light = cv.getAttribute("data-tone") === "light";
    var INK = dark || light ? [243, 241, 236] : [22, 24, 29];

    function resize() {
      var r = host.getBoundingClientRect(); W = Math.max(1, r.width); H = Math.max(1, r.height);
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); cv.style.width = W + "px"; cv.style.height = H + "px";
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); init();
    }
    function init() {
      seed = 7; st = {};
      var area = W * H;
      if (mode === "network" || mode === "constellation") {
        var n = Math.min(mode === "network" ? 90 : 46, Math.round(area / (mode === "network" ? 14000 : 22000)));
        st.p = []; for (var i = 0; i < n; i++) st.p.push({ x: rnd() * W, y: rnd() * H, vx: (rnd() - .5) * .25, vy: (rnd() - .5) * .25, r: 1 + rnd() * 1.8, hot: rnd() < .18 });
        st.pulses = [];
      } else if (mode === "flow") {
        st.lines = []; var k = Math.max(6, Math.round(H / 34));
        for (var j = 0; j < k; j++) { var y0 = H * (.15 + .7 * rnd()), y1 = H * (.2 + .6 * rnd()); st.lines.push({ y0: y0, y1: y1, c1: H * rnd(), c2: H * rnd(), dots: [rnd(), rnd(), rnd()], sp: .0012 + rnd() * .0016 }); }
      } else if (mode === "grid") {
        st.gap = W < 600 ? 22 : 26;
      } else if (mode === "globe") {
        var m = W < 700 ? 420 : 760; st.pts = [];
        for (var q = 0; q < m; q++) { var y = 1 - (q / (m - 1)) * 2, rr = Math.sqrt(1 - y * y), th = q * 2.399963; st.pts.push([Math.cos(th) * rr, y, Math.sin(th) * rr, rnd() < .06]); }
        st.arcs = []; for (var a = 0; a < 7; a++) st.arcs.push({ a: Math.floor(rnd() * m), b: Math.floor(rnd() * m), off: rnd() });
      } else if (mode === "drift") {
        var c = Math.min(110, Math.round(area / 6000)); st.p = [];
        for (var d = 0; d < c; d++) st.p.push({ x: rnd() * W, y: rnd() * H, s: .2 + rnd() * .9, r: .6 + rnd() * 1.6, a: .15 + rnd() * .5 });
      }
    }

    function frame(now) {
      var t = (now - t0) / 1000; ctx.clearRect(0, 0, W, H);
      if (mode === "network" || mode === "constellation") net(t); else if (mode === "flow") flow(t); else if (mode === "grid") grid(t); else if (mode === "globe") globe(t); else if (mode === "drift") drift(t);
    }
    function net(t) {
      var p = st.p, i, j, a, b, dx, dy, d, max = mode === "network" ? 130 : 170;
      for (i = 0; i < p.length; i++) {
        a = p[i];
        if (mode === "network") { a.x += a.vx; a.y += a.vy; } else { a.x += Math.sin(t * .3 + i) * .08; a.y += Math.cos(t * .27 + i) * .08; }
        if (a.x < -20) a.x = W + 20; if (a.x > W + 20) a.x = -20; if (a.y < -20) a.y = H + 20; if (a.y > H + 20) a.y = -20;
        dx = mouse.x - a.x; dy = mouse.y - a.y; d = Math.sqrt(dx * dx + dy * dy);
        if (d < 160) { a.x += dx * .004; a.y += dy * .004; }
      }
      for (i = 0; i < p.length; i++) for (j = i + 1; j < p.length; j++) {
        a = p[i]; b = p[j]; dx = a.x - b.x; dy = a.y - b.y; d = dx * dx + dy * dy;
        if (d < max * max) {
          d = Math.sqrt(d); ctx.strokeStyle = rgba(a.hot && b.hot ? RED : INK, (1 - d / max) * (a.hot && b.hot ? .5 : .14)); ctx.lineWidth = 1;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
          if (mode === "constellation" && st.pulses.length < 14 && rnd() < .0015) st.pulses.push({ a: a, b: b, k: 0 });
        }
      }
      for (i = 0; i < p.length; i++) { a = p[i]; ctx.fillStyle = a.hot ? rgba(RED, .85) : rgba(INK, .35); ctx.beginPath(); ctx.arc(a.x, a.y, a.r + (a.hot ? Math.sin(t * 2 + i) * .6 + .6 : 0), 0, 6.283); ctx.fill(); }
      if (st.pulses) for (i = st.pulses.length - 1; i >= 0; i--) {
        var u = st.pulses[i]; u.k += .012; if (u.k >= 1) { st.pulses.splice(i, 1); continue; }
        var x = u.a.x + (u.b.x - u.a.x) * u.k, y = u.a.y + (u.b.y - u.a.y) * u.k;
        ctx.fillStyle = rgba(RED, .9); ctx.beginPath(); ctx.arc(x, y, 2.6, 0, 6.283); ctx.fill();
        ctx.fillStyle = rgba(RED, .18); ctx.beginPath(); ctx.arc(x, y, 7, 0, 6.283); ctx.fill();
      }
    }
    function bez(L, s) { var x0 = RTL ? W + 40 : -40, x3 = RTL ? -40 : W + 40, u = 1 - s;
      var x = u * u * u * x0 + 3 * u * u * s * (x0 + (x3 - x0) * .33) + 3 * u * s * s * (x0 + (x3 - x0) * .66) + s * s * s * x3;
      var y = u * u * u * L.y0 + 3 * u * u * s * L.c1 + 3 * u * s * s * L.c2 + s * s * s * L.y1; return [x, y]; }
    function flow(t) {
      st.lines.forEach(function (L, i) {
        ctx.strokeStyle = rgba(INK, .07); ctx.lineWidth = 1; ctx.beginPath();
        for (var s = 0; s <= 1.0001; s += .02) { var q = bez(L, s); s === 0 ? ctx.moveTo(q[0], q[1]) : ctx.lineTo(q[0], q[1]); } ctx.stroke();
        L.dots.forEach(function (o, k) {
          var s0 = (o + t * L.sp * 60) % 1;
          for (var tr = 0; tr < 10; tr++) { var s1 = s0 - tr * .006; if (s1 < 0) break; var q2 = bez(L, s1);
            ctx.fillStyle = rgba(k === 0 ? RED : INK, (k === 0 ? .9 : .4) * (1 - tr / 10)); ctx.beginPath(); ctx.arc(q2[0], q2[1], (k === 0 ? 3 : 2) * (1 - tr / 14), 0, 6.283); ctx.fill(); }
        });
      });
    }
    function grid(t) {
      var g = st.gap, cx = mouse.x > -999 ? mouse.x : W * .75, cy = mouse.x > -999 ? mouse.y : H * .4;
      for (var y = g / 2; y < H; y += g) for (var x = g / 2; x < W; x += g) {
        var d = Math.sqrt((x - cx) * (x - cx) + (y - cy) * (y - cy)), w = Math.sin(d * .045 - t * 2.4) * .5 + .5, fade = Math.max(0, 1 - d / (Math.max(W, H) * .8));
        var hot = w > .93 && fade > .35;
        ctx.fillStyle = hot ? rgba(RED, .75 * fade) : rgba(INK, (.06 + .2 * w) * fade);
        ctx.beginPath(); ctx.arc(x, y, hot ? 2.2 : .9 + w * 1.1, 0, 6.283); ctx.fill();
      }
    }
    function globe(t) {
      var R = Math.min(H * .46, W * .3, 250), cx = RTL ? W * .22 : W * .78, cy = Math.min(H * .5, 330), ry = t * .18, rx = -.35, i;
      var sy = Math.sin(ry), cy2 = Math.cos(ry), sx = Math.sin(rx), cx2 = Math.cos(rx), P = [];
      for (i = 0; i < st.pts.length; i++) {
        var p = st.pts[i], x = p[0] * cy2 + p[2] * sy, z = -p[0] * sy + p[2] * cy2, y = p[1] * cx2 - z * sx; z = p[1] * sx + z * cx2;
        P.push([cx + x * R, cy + y * R, z]);
        var a = z > 0 ? .25 + .6 * z : .07;
        ctx.fillStyle = p[3] ? rgba(RED, z > 0 ? .95 : .25) : rgba(INK, a);
        ctx.beginPath(); ctx.arc(cx + x * R, cy + y * R, p[3] ? 2.4 : 1.1 + (z > 0 ? z : 0), 0, 6.283); ctx.fill();
      }
      st.arcs.forEach(function (A) {
        var a = P[A.a], b = P[A.b]; if (a[2] < -.1 || b[2] < -.1) return;
        var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 - R * .35;
        ctx.strokeStyle = rgba(RED, .35); ctx.lineWidth = 1.2; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.quadraticCurveTo(mx, my, b[0], b[1]); ctx.stroke();
        var k = (t * .4 + A.off) % 1, u = 1 - k, px = u * u * a[0] + 2 * u * k * mx + k * k * b[0], py = u * u * a[1] + 2 * u * k * my + k * k * b[1];
        ctx.fillStyle = rgba(RED, 1); ctx.beginPath(); ctx.arc(px, py, 3, 0, 6.283); ctx.fill();
        ctx.fillStyle = rgba(RED, .2); ctx.beginPath(); ctx.arc(px, py, 9, 0, 6.283); ctx.fill();
      });
      var g = ctx.createRadialGradient(cx, cy, R * .2, cx, cy, R * 1.35); g.addColorStop(0, rgba(RED, .10)); g.addColorStop(1, rgba(RED, 0));
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, R * 1.35, 0, 6.283); ctx.fill();
    }
    function drift(t) {
      st.p.forEach(function (p, i) {
        var x = (p.x + (RTL ? -1 : 1) * t * 18 * p.s) % (W + 20); if (x < -10) x += W + 20;
        var y = p.y + Math.sin(t * .8 + i) * 6;
        ctx.fillStyle = rgba(INK, p.a); ctx.beginPath(); ctx.arc(x, y, p.r, 0, 6.283); ctx.fill();
      });
    }
    function loop(now) { if (!running) return; frame(now); requestAnimationFrame(loop); }
    function start() { if (running || reduce) return; running = true; requestAnimationFrame(loop); }
    function stop() { running = false; }
    resize(); frame(t0 + 2500);
    if (window.ResizeObserver) new ResizeObserver(function () { resize(); if (reduce || !running) frame(performance.now()); }).observe(host);
    host.addEventListener("pointermove", function (e) { var r = cv.getBoundingClientRect(); mouse.x = e.clientX - r.left; mouse.y = e.clientY - r.top; });
    host.addEventListener("pointerleave", function () { mouse.x = mouse.y = -9999; });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { es[0].isIntersecting ? start() : stop(); }).observe(host); else start();
    document.addEventListener("visibilitychange", function () { document.hidden ? stop() : start(); });
  }
  function boot() { document.querySelectorAll("canvas.fxbg").forEach(setup); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})();
