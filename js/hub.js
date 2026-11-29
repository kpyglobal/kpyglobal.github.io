/* Shared Research and Travel hub: idle tour, hover cards, no navigate on hover. */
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
  var IDLE_MS = 5500;
  var HOLD_MS = 900;
  var HOVER_MS = 300;
  var index = 0;
  var paused = false;
  var timer = 0;
  var shown = null;

  function turn(id, dur) {
    block.dispatchEvent(new CustomEvent("globe-select", {
      detail: { id: id, duration: dur, quiet: true }
    }));
  }

  function showCard(id) {
    if (shown === id) return;
    Object.keys(cards).forEach(function (key) {
      var on = key === id;
      cards[key].classList.toggle("is-on", on);
      if (on) cards[key].removeAttribute("hidden");
      else cards[key].setAttribute("hidden", "");
    });
    shown = id;
  }

  function currentButtons() {
    var active = document.activeElement;
    return buttons.some(function (btn) { return btn === active || btn.contains(active); }) ||
      (slot && slot.contains(active));
  }

  function overHub() {
    return block.classList.contains("is-hub-hover") || currentButtons();
  }

  function goIdle(from) {
    if (from != null) {
      var at = ids.indexOf(from);
      if (at >= 0) index = at;
    }
    if (REDUCE.matches) {
      turn(ids[index], 0);
      if (!CAN_HOVER.matches) showCard(ids[index]);
      else showCard(null);
      return;
    }
    turn(ids[index], 0);
    if (!CAN_HOVER.matches) showCard(ids[index]);
    else showCard(null);
    scheduleNext();
  }

  function scheduleNext() {
    clearTimeout(timer);
    if (paused || REDUCE.matches) return;
    timer = setTimeout(step, HOLD_MS);
  }

  function step() {
    if (paused || REDUCE.matches) return;
    index = (index + 1) % ids.length;
    turn(ids[index], IDLE_MS);
    if (!CAN_HOVER.matches) showCard(ids[index]);
    else showCard(null);
    clearTimeout(timer);
    timer = setTimeout(step, IDLE_MS + HOLD_MS);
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

  function resume() {
    if (overHub()) return;
    paused = false;
    block.classList.remove("is-hub-hover");
    if (CAN_HOVER.matches) showCard(null);
    if (REDUCE.matches) return;
    scheduleNext();
  }

  buttons.forEach(function (btn) {
    var id = btn.getAttribute("data-place");
    if (CAN_HOVER.matches) {
      btn.addEventListener("pointerenter", function () { pauseOn(id); });
      btn.addEventListener("pointerleave", function (e) {
        var to = e.relatedTarget;
        if (to && (block.contains(to) && (to.closest && (to.closest(".hub-btn[data-place]") || to.closest(".hub-card-slot"))))) return;
        resume();
      });
    }
    btn.addEventListener("focus", function () { pauseOn(id); });
    btn.addEventListener("blur", function () {
      setTimeout(resume, 0);
    });
  });

  if (slot && CAN_HOVER.matches) {
    slot.addEventListener("pointerenter", function () {
      if (shown) pauseOn(shown);
    });
    slot.addEventListener("pointerleave", function () { resume(); });
  }

  function start() {
    goIdle(ids[0]);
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
})();
