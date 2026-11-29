/* Travel & Chef: watercolor previews, swipe decks, recipe popup. Vanilla, no build. */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("js-travel");

  /* 1. Swap an icon for its watercolor (data-img) when the card is near the screen. */
  function loadArt(box) {
    if (box.getAttribute("data-img-on")) return;
    box.setAttribute("data-img-on", "1");
    var img = new Image();
    img.alt = "";
    img.decoding = "async";
    img.onload = function () {
      box.innerHTML = "";
      box.appendChild(img);
      box.classList.add("has-img");
    };
    img.src = box.getAttribute("data-img");
  }
  var artBoxes = document.querySelectorAll("[data-img]");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        loadArt(en.target);
        io.unobserve(en.target);
      });
    }, { rootMargin: "200px" });
    Array.prototype.forEach.call(artBoxes, function (box) { io.observe(box); });
  } else {
    Array.prototype.forEach.call(artBoxes, loadArt);
  }

  /* 2. Swipe decks: drag, arrows, keys, or a peeking card. The globe follows. */
  var globe = document.querySelector("[data-globe]");
  var REDUCE = window.matchMedia("(prefers-reduced-motion: reduce)");
  Array.prototype.forEach.call(document.querySelectorAll("[data-deck]"), function (deck) {
    var track = deck.querySelector(".deck-track");
    var cards = Array.prototype.slice.call(track.children);
    var count = deck.querySelector(".deck-count");
    var dots = deck.querySelectorAll(".deck-dots i");
    var prev = deck.querySelector(".deck-prev");
    var next = deck.querySelector(".deck-next");
    var cur = 0, pid = null, drag = false, x0 = 0, y0 = 0, dx = 0, w = 1, eat = false;

    function layout() {
      cards.forEach(function (c, i) {
        var d = i - cur;
        c.classList.toggle("is-past", d < 0);
        c.classList.toggle("is-far", d > 2);
        c.classList.toggle("is-peek", d > 0 && d <= 2);
        c.style.setProperty("--d", Math.max(0, d));
        c.style.zIndex = d < 0 ? 0 : 10 - d;
        /* Only gone cards are inert; peeking cards stay clickable so you can jump to them. */
        c.inert = d < 0 || d > 2;
      });
      count.textContent = (cur + 1) + " / " + cards.length;
      Array.prototype.forEach.call(dots, function (dot, i) {
        dot.classList.toggle("is-on", i === cur);
      });
      prev.disabled = cur === 0;
      next.disabled = cur === cards.length - 1;
    }

    function go(i) {
      if (i < 0 || i >= cards.length || i === cur) return;
      cur = i;
      layout();
      var place = cards[cur].getAttribute("data-globe-place");
      if (globe && place) globe.dispatchEvent(new CustomEvent("globe-select", { detail: place }));
    }

    /* p < 0: turning forward; p > 0: bringing the last page back. */
    function paint(p) {
      if (REDUCE.matches) return;
      var t = Math.min(1, Math.abs(p));
      var c = cards[cur];
      if (p < 0 && cur < cards.length - 1) {
        c.style.transform = "rotateY(" + (-105 * t) + "deg)";
        c.style.opacity = 1 - t * 0.7;
      } else if (p > 0 && cur > 0) {
        var b = cards[cur - 1];
        b.style.visibility = "visible";
        b.style.zIndex = 20;
        b.style.transform = "rotateY(" + (-105 * (1 - t)) + "deg)";
        b.style.opacity = 0.3 + t * 0.7;
      } else {
        c.style.transform = "translateX(" + (p * w * 0.12) + "px)";
      }
    }

    function release(e) {
      if (e.pointerId !== pid) return;
      pid = null;
      if (!drag) return;
      drag = false;
      eat = true;
      setTimeout(function () { eat = false; }, 0);
      deck.classList.remove("is-dragging");
      cards.forEach(function (c) {
        c.style.transform = c.style.opacity = c.style.visibility = "";
      });
      var p = dx / w;
      if (p < -0.2) go(cur + 1);
      else if (p > 0.2) go(cur - 1);
      else layout();
    }

    track.addEventListener("pointerdown", function (e) {
      if (e.button) return;
      pid = e.pointerId;
      x0 = e.clientX;
      y0 = e.clientY;
      dx = 0;
      w = track.offsetWidth || 1;
    });
    track.addEventListener("pointermove", function (e) {
      if (e.pointerId !== pid) return;
      dx = e.clientX - x0;
      if (!drag) {
        var dy = e.clientY - y0;
        if (Math.abs(dy) > 10 && Math.abs(dy) > Math.abs(dx)) { pid = null; return; }
        if (Math.abs(dx) < 8) return;
        drag = true;
        deck.classList.add("is-dragging");
        try { track.setPointerCapture(pid); } catch (err) {}
      }
      paint(dx / w);
    });
    track.addEventListener("pointerup", release);
    track.addEventListener("pointercancel", release);
    track.addEventListener("dragstart", function (e) { e.preventDefault(); });
    deck.addEventListener("click", function (e) {
      if (eat) { e.stopPropagation(); e.preventDefault(); }
    }, true);

    cards.forEach(function (c, i) {
      c.addEventListener("click", function (e) {
        if (eat || i === cur) return;
        if (e.target.closest("a")) return;
        go(i);
      });
    });

    prev.addEventListener("click", function () { go(cur - 1); });
    next.addEventListener("click", function () { go(cur + 1); });
    deck.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { go(cur - 1); e.preventDefault(); }
      if (e.key === "ArrowRight") { go(cur + 1); e.preventDefault(); }
    });
    document.addEventListener("globe-arrive", function (e) {
      var i = cards.indexOf(document.getElementById(e.detail));
      if (i >= 0) go(i);
    });
    deck.classList.add("is-on");
    layout();
  });

  /* 3. Recipe popup. Without JS the links jump to the recipe sections. */
  var dlg = document.querySelector(".recipe-dialog");
  if (!dlg || typeof dlg.showModal !== "function") return;
  root.classList.add("js-dialog");
  var body = dlg.querySelector(".dialog-body");

  function openRecipe(id) {
    var src = document.getElementById(id);
    if (!src) return false;
    var copy = src.cloneNode(true);
    copy.removeAttribute("id");
    body.innerHTML = "";
    body.appendChild(copy);
    var h = copy.querySelector("h3");
    dlg.setAttribute("aria-label", h ? h.textContent : "Recipe");
    if (!dlg.open) dlg.showModal();
    return true;
  }

  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[data-recipe]");
    if (a && openRecipe(a.getAttribute("data-recipe"))) e.preventDefault();
  });
  dlg.addEventListener("click", function (e) {
    if (e.target === dlg) dlg.close();
  });
  function fromHash() {
    if (location.hash.indexOf("#recipe-") === 0) openRecipe(location.hash.slice(1));
  }
  fromHash();
  window.addEventListener("hashchange", fromHash);
})();
