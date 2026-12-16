/* ===== CMKS demo — shared animation helpers (inlined into every scene by build.mjs) =====
   Injected before this file: SCENE (id), A (voice start, s), D (scene duration, s), HAS_PANEL, HAS_OUT */
const R = [...document.querySelectorAll('[data-composition-id="' + SCENE + '"]')].find((e) => e.classList.contains("scene")) || document.querySelector('[data-composition-id="' + SCENE + '"]');
const q = (s) => R.querySelectorAll(s);
const q1 = (s) => R.querySelector(s);
const E = { in: "power3.out", move: "power2.inOut", pop: "back.out(1.7)", out: "power2.in" };
const tl = gsap.timeline({ paused: true });
const at = (s) => A + s; // voice-relative time -> scene time
const el = (x) => (typeof x === "string" ? q(x) : x);

function show(x, t, o = {}) { // rise in
  tl.fromTo(el(x), { opacity: 0, y: o.y ?? 26 }, { opacity: 1, y: 0, duration: o.d ?? 0.5, ease: E.in, stagger: o.st ?? 0 }, t);
}
function fade(x, t, d = 0.4) { tl.fromTo(el(x), { opacity: 0 }, { opacity: 1, duration: d, ease: "none" }, t); }
function pop(x, t, o = {}) {
  tl.fromTo(el(x), { opacity: 0, scale: o.s ?? 0.5 }, { opacity: 1, scale: 1, duration: o.d ?? 0.45, ease: E.pop, stagger: o.st ?? 0 }, t);
}
function slideX(x, t, dx = -80, o = {}) {
  tl.fromTo(el(x), { opacity: 0, x: dx }, { opacity: 1, x: 0, duration: o.d ?? 0.55, ease: E.in, stagger: o.st ?? 0 }, t);
}
function wipe(x, t, d = 0.6, from = "left") {
  const start = { left: "inset(0 100% 0 0)", top: "inset(0 0 100% 0)", right: "inset(0 0 0 100%)" }[from];
  tl.fromTo(el(x), { clipPath: start }, { clipPath: "inset(0 0% 0 0)", duration: d, ease: E.move }, t);
}
function hide(x, t, d = 0.3) { tl.to(el(x), { opacity: 0, duration: d, ease: "none" }, t); }
function to(x, t, vars) { tl.to(el(x), Object.assign({ duration: 0.6, ease: E.move }, vars), t); }
function draw(x, t, d = 0.8, ease = E.move) {
  el(x).forEach((p) => {
    const L = p.getTotalLength ? p.getTotalLength() : 1000;
    p.style.strokeDasharray = L + " " + (L + 2);
    tl.fromTo(p, { strokeDashoffset: L }, { strokeDashoffset: 0, duration: d, ease }, t);
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.06, ease: "none" }, t);
  });
}
function swap(a, b, t, d = 0.25) { // crossfade a -> b (status changes)
  tl.to(el(a), { opacity: 0, duration: d, ease: "none" }, t);
  tl.fromTo(el(b), { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: d + 0.1, ease: E.pop }, t);
}
function count(x, from, toV, t, d = 1.2, fmt = (v) => Math.round(v)) {
  const n = el(x)[0]; const o = { v: from };
  tl.fromTo(o, { v: from }, { v: toV, duration: d, ease: "power1.out", onUpdate: () => { n.textContent = fmt(o.v); } }, t);
}
function strike(x, t, d = 0.35) { tl.fromTo(el(x), { scaleX: 0 }, { scaleX: 1, duration: d, ease: E.in }, t); }
function ring(x, t) { // notification wiggle
  tl.fromTo(el(x), { rotation: -18 }, { rotation: 0, duration: 0.6, ease: "elastic.out(1.2,0.35)" }, t);
}
function travel(x, t, pts, d = 1.2) { // move through [x,y] waypoints
  const seg = d / pts.length;
  pts.forEach((p, i) => tl.to(el(x), { x: p[0], y: p[1], duration: seg, ease: i === pts.length - 1 ? E.in : "none" }, t + i * seg));
}

/* chapter panel + header + exit cover */
if (HAS_PANEL) {
  tl.set(q(".panel"), { xPercent: 0 }, 0);
  tl.fromTo(q(".panel-t, .panel-c"), { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.45, ease: E.in, stagger: 0.08 }, 0.05);
  tl.to(q(".panel"), { xPercent: -100, duration: 0.55, ease: "power3.inOut" }, A - 0.45);
  tl.fromTo(q(".hdr"), { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.5, ease: E.in }, A - 0.1);
}
if (HAS_OUT) {
  tl.fromTo(q(".panel-out"), { xPercent: 100 }, { xPercent: 0, duration: 0.45, ease: "power3.in" }, D - 0.46);
}
