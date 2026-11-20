(function () {
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var lang = document.body.dataset.lang;
  try {
    // Remember language choice
    document.querySelectorAll("[data-set-lang]").forEach(function (a) {
      a.addEventListener("click", function () { localStorage.setItem("lang", a.dataset.setLang); });
    });
    // First visit on English page with saved Chinese preference -> go to Chinese page
    var saved = localStorage.getItem("lang");
    if (saved && saved !== lang && !sessionStorage.getItem("langRedirected")) {
      var target = document.querySelector('[data-set-lang="' + saved + '"]');
      if (target) { sessionStorage.setItem("langRedirected", "1"); location.replace(target.href); return; }
    }
  } catch (e) {}

  if (reduce) return;

  // Gentle fade-in on scroll
  var items = document.querySelectorAll(".content > h2, .project, .cv-item, .pubs li, .region-head, .skill, .stat, .news li");
  if ("IntersectionObserver" in window) {
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { el.classList.add("reveal"); io.observe(el); });
  }

  // Page transition: fade out on internal link click
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a || a.target || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
    var u = new URL(a.href, location.href);
    if (u.origin !== location.origin || u.pathname === location.pathname || a.hasAttribute("download") || /\.pdf$/i.test(u.pathname)) return;
    ev.preventDefault();
    document.body.classList.add("leaving");
    setTimeout(function () { location.href = a.href; }, 160);
  });
  window.addEventListener("pageshow", function (e) { if (e.persisted) document.body.classList.remove("leaving"); });
})();
