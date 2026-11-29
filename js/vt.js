/* Subpage-to-subpage navigations use a plain root fade.
   Named morphs (globe, place art) stay for hub <-> subpage only. */
(function () {
  "use strict";

  function kind(href) {
    var path = "";
    try { path = new URL(href, location.href).pathname; } catch (err) { return "other"; }
    var file = path.split("/").pop() || "";
    if (file === "research.html") return "research-hub";
    if (/^research-(india|taiwan|usa|pacific)\.html$/.test(file)) return "research-sub";
    if (file === "travel.html") return "travel-hub";
    if (path.indexOf("/travel/") !== -1 && /\.html$/.test(file)) return "travel-sub";
    return "other";
  }

  function subToSub(fromHref, toHref) {
    if (!fromHref || !toHref) return false;
    var from = kind(fromHref);
    var to = kind(toHref);
    return (from === "research-sub" && to === "research-sub") ||
           (from === "travel-sub" && to === "travel-sub");
  }

  function activation(e) {
    return (e && e.activation) || (window.navigation && navigation.activation) || null;
  }

  function urls(e, isSwap) {
    var act = activation(e);
    var from = act && act.from && act.from.url;
    var to = act && act.entry && act.entry.url;
    if (isSwap) {
      from = from || location.href;
      return { from: from, to: to };
    }
    return { from: from, to: to || location.href };
  }

  /* Drop named morphs for the snapshot, then put them back so a later
     hub trip can still morph the globe. */
  function silence(vt) {
    var saved = [];
    var nodes = document.querySelectorAll(".vt-art, .globe-stage, .map-frame");
    Array.prototype.forEach.call(nodes, function (el) {
      saved.push({
        el: el,
        value: el.style.getPropertyValue("view-transition-name"),
        pri: el.style.getPropertyPriority("view-transition-name")
      });
      el.style.setProperty("view-transition-name", "none", "important");
    });
    function restore() {
      saved.forEach(function (s) {
        if (s.value) s.el.style.setProperty("view-transition-name", s.value, s.pri);
        else s.el.style.removeProperty("view-transition-name");
      });
      saved = [];
    }
    if (vt && vt.ready) vt.ready.then(restore, restore);
    window.addEventListener("pageshow", restore, { once: true });
  }

  function handle(e, isSwap) {
    if (!e.viewTransition) return;
    var pair = urls(e, isSwap);
    if (!subToSub(pair.from, pair.to)) return;
    if (e.viewTransition.types) e.viewTransition.types.add("sub-to-sub");
    silence(e.viewTransition);
  }

  window.addEventListener("pageswap", function (e) { handle(e, true); });
  window.addEventListener("pagereveal", function (e) { handle(e, false); });
})();
