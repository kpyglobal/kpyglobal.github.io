/* Shared Research and Travel hub: idle tour, hover cards, restored place. */
(function () {
  "use strict";

  var block = document.querySelector("[data-globe][data-hub]");
  if (!block) return;

  var buttons = Array.prototype.slice.call(block.querySelectorAll(".hub-btn[data-place]"));
  if (!buttons.length) return;

  var slot = block.querySelector(".hub-card-slot");
  var cards = {};
  if (slot) {
    Array.prototype.forEach.call(slot.querySelectorAll(".place-card, .region-card"), function (card) {
      if (card.id) cards[card.id] = card;
    });
  }

  var ids = buttons.map(function (btn) { return btn.getAttribute("data-place"); });
  var REDUCE = window.matchMedia("(prefers-reduced-motion: reduce)");
  var CAN_HOVER = window.matchMedia("(hover: hover) and (pointer: fine)");
  var COARSE = window.matchMedia("(hover: none), (pointer: coarse)");
  var IDLE_MS = 5500;
  var RESUME_MS = 3000;
  var HOVER_MS = 300;
  var TAP_GAP = 800;
  var index = 0;
  var paused = false;
  var pointerOn = false;
  var timer = 0;
  var shown = null;
  /* After a touch preview, stay on that place; do not resume the idle tour. */
  var lockIdle = false;
  /* Place armed by a completed earlier tap, not by hover, focus, idle, or restore. */
  var armed = null;
  var armedAt = 0;
  var lastTouchAt = 0;
  var storeKey = document.body.classList.contains("page-travel")
    ? "hub-place:travel"
    : "hub-place:research";

  function readStore() {
    try { return sessionStorage.getItem(storeKey); } catch (err) { return null; }
  }

  function save(id) {
    if (!id) return;
    try { sessionStorage.setItem(storeKey, id); } catch (err) {}
  }

  function turn(id, dur) {
    turningTo = id;
    block.dispatchEvent(new CustomEvent("globe-select", {
      detail: { id: id, duration: dur, quiet: true }
    }));
  }

  function showCard(id) {
    if (!id) return;
    Object.keys(cards).forEach(function (key) {
      var on = key === id;
      cards[key].classList.toggle("is-on", on);
      if (on) {
        cards[key].removeAttribute("hidden");
        cards[key].tabIndex = 0;
      } else {
        cards[key].setAttribute("hidden", "");
        cards[key].tabIndex = -1;
      }
    });
    shown = id;
    save(id);
  }

  function markSelected(id) {
    buttons.forEach(function (btn) {
      if (id && btn.getAttribute("data-place") === id) {
        btn.setAttribute("aria-current", "true");
      } else {
        btn.removeAttribute("aria-current");
      }
    });
  }

  function currentButtons() {
    var active = document.activeElement;
    return buttons.some(function (btn) { return btn === active || btn.contains(active); }) ||
      (slot && slot.contains(active));
  }

  function overHub() {
    return pointerOn || currentButtons();
  }

  function scheduleNext() {
    clearTimeout(timer);
    if (paused || lockIdle || REDUCE.matches) return;
    timer = setTimeout(step, RESUME_MS);
  }

  function step() {
    if (paused || lockIdle || REDUCE.matches) return;
    index = (index + 1) % ids.length;
    turn(ids[index], IDLE_MS);
    showCard(ids[index]);
    clearTimeout(timer);
    timer = setTimeout(step, IDLE_MS + RESUME_MS);
  }

  var turningTo = null;

  function pauseOn(id) {
    paused = true;
    clearTimeout(timer);
    block.classList.add("is-hub-hover");
    var at = ids.indexOf(id);
    if (at >= 0) index = at;
    /* Same place already turning: a same-gesture focus/click must not restart it. */
    if (turningTo !== id) {
      turningTo = id;
      turn(id, REDUCE.matches ? 0 : HOVER_MS);
    }
    showCard(id);
  }

  /* Leave the card on the last place. Idle resumes after 3s with no pointer or focus,
     unless a touch preview has locked the selection. */
  function resume() {
    if (lockIdle) return;
    if (overHub()) return;
    paused = false;
    block.classList.remove("is-hub-hover");
    if (REDUCE.matches) return;
    scheduleNext();
  }

  function leavingToHub(e) {
    var to = e.relatedTarget;
    return !!(to && (to.closest && (to.closest(".hub-btn[data-place]") || to.closest(".hub-card-slot"))));
  }

  function noteTouch() {
    lastTouchAt = Date.now();
  }

  document.addEventListener("touchstart", noteTouch, { capture: true, passive: true });
  document.addEventListener("pointerdown", function (e) {
    if (!e.pointerType || e.pointerType === "touch") noteTouch();
  }, { capture: true, passive: true });

  function recentlyTouched() {
    return Date.now() - lastTouchAt < TAP_GAP;
  }

  /* Coarse/no-hover devices, or a real finger tap in the last 800ms.
     Do not trust click.pointerType: iOS often reports "" or "mouse". */
  function isTouchTap(e) {
    if (e.pointerType === "touch" || recentlyTouched()) return true;
    if (COARSE.matches) return true;
    return false;
  }

  /* Only a prior, separate tap arms a place. Idle, hover, focus, and
     same-gesture mouseenter/click must not count as that first tap. */
  function isSecondTap(id) {
    return armed === id && armedAt && (Date.now() - armedAt) >= TAP_GAP;
  }

  function arm(id) {
    if (armed !== id) {
      armed = id;
      armedAt = Date.now();
      pauseOn(id);
    }
    lockIdle = true;
    markSelected(id);
  }

  buttons.forEach(function (btn) {
    var id = btn.getAttribute("data-place");
    if (CAN_HOVER.matches && !COARSE.matches) {
      btn.addEventListener("pointerenter", function () {
        pointerOn = true;
        pauseOn(id);
      });
      btn.addEventListener("pointerleave", function (e) {
        if (leavingToHub(e)) return;
        pointerOn = false;
        resume();
      });
    }
    btn.addEventListener("focus", function () { pauseOn(id); });
    btn.addEventListener("blur", function () {
      setTimeout(resume, 0);
    });
  });

  /* Capture: stop the <a> default and globe.js navigation on the first tap,
     including a same-gesture compatibility click that follows it. */
  block.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest(".hub-btn[data-place]");
    if (!btn || !block.contains(btn) || btn.classList.contains("hub-btn--recipes")) return;
    if (!isTouchTap(e)) return;
    var id = btn.getAttribute("data-place");
    if (isSecondTap(id)) return;
    e.preventDefault();
    e.stopPropagation();
    arm(id);
  }, true);

  if (slot && CAN_HOVER.matches && !COARSE.matches) {
    slot.addEventListener("pointerenter", function () {
      pointerOn = true;
      if (shown) pauseOn(shown);
    });
    slot.addEventListener("pointerleave", function (e) {
      if (leavingToHub(e)) return;
      pointerOn = false;
      resume();
    });
  }

  function applySaved() {
    var saved = readStore();
    if (saved && ids.indexOf(saved) >= 0) index = ids.indexOf(saved);
    turn(ids[index], 0);
    showCard(ids[index]);
    paused = false;
    pointerOn = false;
    lockIdle = false;
    armed = null;
    armedAt = 0;
    turningTo = null;
    markSelected(null);
    block.classList.remove("is-hub-hover");
    scheduleNext();
  }

  function start() {
    applySaved();
  }

  if (block.classList.contains("globe-on")) start();
  else {
    var ob = new MutationObserver(function () {
      if (block.classList.contains("globe-on")) {
        ob.disconnect();
        start();
      }
    });
    ob.observe(block, { attributes: true, attributeFilter: ["class"] });
    setTimeout(function () {
      if (!block.classList.contains("globe-on")) start();
    }, 2500);
  }

  window.addEventListener("pageshow", function (e) {
    if (e.persisted) applySaved();
  });
})();
