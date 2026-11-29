/* Same-site hover/touch prefetch. A fallback where Speculation Rules are missing (Safari). */
(function () {
  "use strict";
  var seen = {};
  function prefetch(href) {
    try {
      var u = new URL(href, location.href);
      if (u.origin !== location.origin) return;
      if (u.pathname === location.pathname && u.hash === "") return;
      if (/\.pdf$/i.test(u.pathname)) return;
      var key = u.pathname + u.search;
      if (seen[key]) return;
      seen[key] = true;
      var l = document.createElement("link");
      l.rel = "prefetch";
      l.href = u.pathname + u.search;
      document.head.appendChild(l);
    } catch (err) {}
  }
  function on(e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || a.hasAttribute("download")) return;
    prefetch(a.getAttribute("href"));
  }
  document.addEventListener("pointerover", on);
  document.addEventListener("touchstart", on, { passive: true });
  document.addEventListener("focusin", on);
})();
