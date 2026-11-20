(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var lang = document.body.dataset.lang;

  // Language: remember choice; first visit with saved other language -> go there
  try {
    document.querySelectorAll("[data-set-lang]").forEach(function (a) {
      a.addEventListener("click", function () { localStorage.setItem("lang", a.dataset.setLang); });
    });
    var saved = localStorage.getItem("lang");
    if (saved && saved !== lang && !sessionStorage.getItem("langRedirected")) {
      var target = document.querySelector('[data-set-lang="' + saved + '"]');
      if (target) { sessionStorage.setItem("langRedirected", "1"); location.replace(target.href); return; }
    }
  } catch (e) {}

  // Research page: map + filter + sort
  var list = document.querySelector(".projects");
  if (list) {
    var projs = Array.prototype.slice.call(list.querySelectorAll(".proj"));
    var map = document.querySelector("[data-map]");
    var dots = document.querySelectorAll(".dot");
    var fbtns = document.querySelectorAll("[data-filter]");
    var vbtns = document.querySelectorAll("[data-view]");
    var current = "all";
    function setFilter(r, push) {
      current = r;
      projs.forEach(function (p) { p.hidden = r !== "all" && p.dataset.region !== r; });
      fbtns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.filter === r); });
      dots.forEach(function (d) { d.classList.toggle("on", d.dataset.region === r); });
      if (map) map.classList.toggle("filtering", r !== "all");
      document.querySelectorAll("[data-note]").forEach(function (n) { n.hidden = n.dataset.note !== r; });
      if (push) history.replaceState(null, "", r === "all" ? location.pathname : "#" + r);
    }
    function setView(v) {
      var sorted = projs.slice().sort(function (a, b) {
        return v === "year" ? (b.dataset.start - a.dataset.start) || (a.dataset.order - b.dataset.order)
                            : a.dataset.order - b.dataset.order;
      });
      sorted.forEach(function (p) { list.appendChild(p); });
      vbtns.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.view === v); });
    }
    fbtns.forEach(function (b) { b.addEventListener("click", function () { setFilter(b.dataset.filter, true); }); });
    vbtns.forEach(function (b) { b.addEventListener("click", function () { setView(b.dataset.view); }); });
    dots.forEach(function (d) {
      d.addEventListener("click", function (ev) {
        ev.preventDefault();
        setFilter(current === d.dataset.region ? "all" : d.dataset.region, true);
      });
    });
    var h = location.hash.slice(1);
    if (h && document.querySelector('[data-filter="' + h + '"]')) setFilter(h, false);
  }

  if (reduce) return;

  // One-time ring pulse on map dots
  var m = document.querySelector("[data-map]");
  if (m) setTimeout(function () { m.classList.add("pulse"); }, 300);

  // Gentle fade-in for rows lower on the page
  if ("IntersectionObserver" in window) {
    var items = document.querySelectorAll(".proj, .pubs li, .cv-item, .news li, .entries li, tr");
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { el.classList.add("reveal"); io.observe(el); });
  }

  // Page transition
  document.addEventListener("click", function (ev) {
    if (ev.defaultPrevented) return;
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a || a.target || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    var u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname === location.pathname || /\.pdf$/i.test(u.pathname)) return;
    ev.preventDefault();
    document.body.classList.add("leaving");
    setTimeout(function () { location.href = a.href; }, 150);
  });
  window.addEventListener("pageshow", function (e) { if (e.persisted) document.body.classList.remove("leaving"); });
})();
