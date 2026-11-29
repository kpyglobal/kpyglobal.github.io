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
  var NO_HOVER = window.matchMedia("(hover: none)");
  var IDLE_MS = 5500;
  var RESUME_MS = 3000;
  var HOVER_MS = 250;
  var index = 0;
  var paused = false;
  var pointerOn = false;
  var timer = 0;
  var shown = null;
  /* After a touch preview, stay on that place; do not resume the idle tour. */
  var lockIdle = false;
  var armed = null;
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

  function pauseOn(id) {
    paused = true;
    clearTimeout(timer);
    block.classList.add("is-hub-hover");
    var at = ids.indexOf(id);
    if (at >= 0) index = at;
    turn(id, REDUCE.matches ? 0 : HOVER_MS);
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

  /* A compatibility mouse click often follows a touch. Remember the pointer type. */
  var pointerIsTouch = false;
  document.addEventListener("pointerdown", function (e) {
    pointerIsTouch = e.pointerType === "touch";
  }, true);

  /* Touch, or a coarse device with no hover. Keyboard clicks (detail 0) stay direct. */
  function isTouchTap(e) {
    if (e.pointerType === "touch" || pointerIsTouch) return true;
    if (e.detail === 0) return false;
    return NO_HOVER.matches;
  }

  buttons.forEach(function (btn) {
    var id = btn.getAttribute("data-place");
    if (CAN_HOVER.matches) {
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
    /* Stop the globe script from navigating on the first tap (it listens on the nav). */
    btn.addEventListener("click", function (e) {
      if (!isTouchTap(e)) return;
      if (armed === id) return;
      e.preventDefault();
      e.stopPropagation();
      armed = id;
      lockIdle = true;
      pauseOn(id);
      markSelected(id);
    });
  });

  if (slot && CAN_HOVER.matches) {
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
