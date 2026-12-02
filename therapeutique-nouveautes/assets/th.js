/* Shared helpers for the Thérapeutique film. Everything is a function of timeline time. */
window.TH = (function () {
  var K = 680 / 390; // phone viewport scale
  var SX = 200, SY = 428; // screen top-left in frame pixels

  function frame(vx, vy) { return { x: SX + vx * K, y: SY + vy * K }; }

  // Wrap each word of a title in span.w (keeps inline spans like .acc).
  function words(el) {
    if (!el || el.dataset.split) return el;
    el.dataset.split = "1";
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(" ")); return; }
            var s = document.createElement("span"); s.className = "w"; s.textContent = p; frag.appendChild(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR" && !n.classList.contains("w")) {
          if (n.tagName === "I") { n.classList.add("w"); return; }
          walk(n);
        }
      });
    };
    walk(el);
    return el;
  }

  function titleIn(tl, el, t, stagger) {
    words(el);
    tl.fromTo(el.querySelectorAll(".w"), { opacity: 0, filter: "blur(8px)" },
      { opacity: 1, filter: "blur(0px)", duration: 0.22, ease: "power3.out", stagger: stagger || 0.07 }, t);
  }
  function titleOut(tl, el, t) {
    words(el);
    tl.to(el.querySelectorAll(".w"), { opacity: 0, filter: "blur(8px)", duration: 0.16, ease: "power2.in", stagger: 0.02 }, t);
  }

  // Drive text from timeline time: fn(localSeconds) -> string.
  function textFn(tl, el, fn, t0, dur) {
    var o = { v: 0 };
    tl.fromTo(o, { v: 0 }, { v: 1, duration: dur, ease: "none", onUpdate: function () { el.textContent = fn(o.v * dur); } }, t0);
  }
  function type(tl, el, text, t0, dur, prefix) {
    prefix = prefix || "";
    textFn(tl, el, function (s) { return prefix + text.slice(0, Math.round(text.length * Math.min(1, s / dur))); }, t0, dur);
  }
  function swap(tl, el, before, after, t) {
    textFn(tl, el, function (s) { return s > 0.005 ? after : before; }, t, 0.01);
  }
  function count(tl, el, to, t0, dur, suffix) {
    var o = { v: 0 };
    tl.fromTo(o, { v: 0 }, { v: to, duration: dur, ease: "power2.out", onUpdate: function () { el.textContent = Math.round(o.v) + (suffix || ""); } }, t0);
  }

  // Camera: bring viewport point (vx,vy) to frame point (tx,ty) at scale s.
  function cam(tl, el, vx, vy, s, tx, ty, t, dur, ease) {
    var p = frame(vx, vy);
    tl.to(el, { scale: s, x: tx - s * p.x, y: ty - s * p.y, duration: dur || 0.6, ease: ease || "power2.inOut" }, t);
  }
  function camReset(tl, el, t, dur, ease) {
    tl.to(el, { scale: 1, x: 0, y: 0, duration: dur || 0.6, ease: ease || "power2.inOut" }, t);
  }

  // Cursor (inside .vp, coordinates in viewport px; tip at its top-left).
  function cursorIn(tl, cur, fromX, fromY, x, y, t, dur) {
    tl.fromTo(cur, { x: fromX, y: fromY, opacity: 0 }, { x: x, y: y, opacity: 1, duration: dur || 0.7, ease: "power3.out" }, t);
  }
  function cursorTo(tl, cur, x, y, t, dur) {
    tl.to(cur, { x: x, y: y, duration: dur || 0.55, ease: "power3.inOut" }, t);
  }
  function click(tl, cur, t, target) {
    tl.to(cur, { scale: 0.82, duration: 0.08, ease: "power2.in", transformOrigin: "0 0" }, t);
    tl.to(cur, { scale: 1, duration: 0.16, ease: "power2.out" }, t + 0.08);
    if (target) {
      tl.to(target, { scale: 0.95, duration: 0.08, ease: "power2.in" }, t);
      tl.to(target, { scale: 1, duration: 0.2, ease: "power2.out" }, t + 0.08);
    }
  }
  function cursorOut(tl, cur, t) { tl.to(cur, { opacity: 0, duration: 0.2, ease: "power1.out" }, t); }

  return { K: K, frame: frame, words: words, titleIn: titleIn, titleOut: titleOut, textFn: textFn, swap: swap, type: type, count: count,
    cam: cam, camReset: camReset, cursorIn: cursorIn, cursorTo: cursorTo, click: click, cursorOut: cursorOut };
})();
