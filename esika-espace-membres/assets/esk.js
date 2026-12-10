/* Helpers partagés — tout est fonction du temps de la timeline. */
window.ESK = (function () {
  function words(el) {
    if (!el || el.dataset.split) return el;
    el.dataset.split = "1";
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/), frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(" ")); return; }
            var s = document.createElement("span"); s.className = "w"; s.textContent = p; frag.appendChild(s);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== "BR" && n.tagName !== "svg" && !n.classList.contains("w") && !n.classList.contains("n")) walk(n);
      });
    };
    walk(el);
    return el;
  }
  // per-word blur-in (no translate)
  function titleIn(tl, el, t, stagger) {
    words(el);
    tl.fromTo(el.querySelectorAll(".w"), { opacity: 0, filter: "blur(8px)" },
      { opacity: 1, filter: "blur(0px)", duration: 0.2, ease: "power3.out", stagger: stagger || 0.075 }, t);
  }
  // per-word light grey -> white ink
  function inkIn(tl, el, t, stagger) {
    words(el);
    tl.fromTo(el.querySelectorAll(".w"), { color: "rgba(255,255,255,0.28)" },
      { color: "rgba(255,255,255,1)", duration: 0.18, ease: "power1.out", stagger: stagger || 0.085 }, t);
  }
  // camera: bring page point (cx,cy) of the 1440x900 window page to frame centre at scale s
  function camXY(cx, cy, s) {
    var x = 960 - s * (240 + cx), y = 560 - s * (144 + cy);
    var w = s * 1440, h = s * 944, L = x + s * 240, T = y + s * 100;
    L = w >= 1920 ? Math.min(0, Math.max(1920 - w, L)) : Math.max(0, Math.min(1920 - w, L));
    T = h >= 1080 ? Math.min(0, Math.max(1080 - h, T)) : Math.max(0, Math.min(1080 - h, T));
    return { x: L - s * 240, y: T - s * 100 };
  }
  function cam(tl, sel, cx, cy, s, t, dur, ease) {
    var p = s === 1 ? { x: 0, y: 0 } : camXY(cx, cy, s);
    tl.to(sel, { x: p.x, y: p.y, scale: s, duration: dur || 0.9, ease: ease || "power2.inOut" }, t);
  }
  return { words: words, titleIn: titleIn, inkIn: inkIn, cam: cam, camXY: camXY };
})();
