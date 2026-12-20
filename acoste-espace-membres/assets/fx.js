/* Helpers partagés — tout est fonction du temps de la timeline. */
window.FX = (function () {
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
  function titleIn(tl, el, t, stagger) {
    words(el);
    tl.fromTo(el.querySelectorAll(".w"), { opacity: 0, y: 18, filter: "blur(8px)" },
      { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "power3.out", stagger: stagger || 0.07 }, t);
  }
  function inkIn(tl, el, t, from, to, stagger) {
    words(el);
    tl.fromTo(el.querySelectorAll(".w"), { color: from }, { color: to, duration: 0.18, ease: "power1.out", stagger: stagger || 0.085 }, t);
  }
  /* punch-in on the phone: py = point of the 390x760 page; the phone box is 470 wide,
     page starts 67px below its top and is scaled 861/760. transformOrigin is "50% 0". */
  function punch(tl, sel, py, s, t, dur) {
    var yf = 67 + py * 861 / 760;
    var c = Math.min(1, (s - 1) / 0.3) * 0.45;
    var y = s === 1 ? 0 : (1 - s) * yf + c * (503 - yf);
    tl.to(sel, { scale: s, y: y, duration: dur || 0.8, ease: "power2.inOut" }, t);
  }
  return { words: words, titleIn: titleIn, inkIn: inkIn, punch: punch };
})();
