/* Shared outline globe for research.html and travel.html.
   Vanilla JS, orthographic projection, Natural Earth countries. */
(function () {
  "use strict";

  /* Resolve the map data next to this script, so pages in subfolders work too. */
  var SCRIPT = document.currentScript;
  var DATA_URL = SCRIPT && SCRIPT.src ?
    new URL("../images/globe-countries.json", SCRIPT.src).href :
    "images/globe-countries.json";
  var REDUCE = window.matchMedia("(prefers-reduced-motion: reduce)");
  var DEBUG = false;
  try { DEBUG = new URLSearchParams(location.search).get("debug") === "1"; } catch (err) {}
  var GRATICULE = makeGraticule(30, 5);

  var LANDS_KEY = "globe-countries-v1";
  var landsPromise;

  function loadLands() {
    if (landsPromise) return landsPromise;
    landsPromise = (function () {
      try {
        var cached = sessionStorage.getItem(LANDS_KEY);
        if (cached) return Promise.resolve(JSON.parse(cached));
      } catch (err) {}
      return fetch(DATA_URL).then(function (r) {
        if (!r.ok) throw new Error("map data");
        return r.json();
      }).then(function (data) {
        try { sessionStorage.setItem(LANDS_KEY, JSON.stringify(data)); } catch (err) {}
        return data;
      });
    })().then(decodeLands);
    return landsPromise;
  }

  function decodeLands(data) {
    var q = data.q || 1;
    return data.lands.map(function (entry) {
      return {
        id: entry[0],
        polys: entry[1].map(function (rings) {
          return rings.map(function (ring) {
            return ring.map(function (pt) {
              return [pt[0] / q, pt[1] / q];
            });
          });
        })
      };
    });
  }

  function makeGraticule(step, dens) {
    var lines = [];
    var lon, lat, line;
    for (lon = -180; lon < 180; lon += step) {
      line = [];
      for (lat = -90; lat <= 90; lat += dens) line.push([lon, lat]);
      lines.push(line);
    }
    for (lat = -60; lat <= 60; lat += step) {
      line = [];
      for (lon = -180; lon <= 180; lon += dens) line.push([lon, lat]);
      lines.push(line);
    }
    return lines;
  }

  function project(lon, lat, rotLon, rotLat) {
    var lam = (lon - rotLon) * Math.PI / 180;
    var ph = lat * Math.PI / 180;
    var ph0 = rotLat * Math.PI / 180;
    var cosPh = Math.cos(ph);
    var sinPh = Math.sin(ph);
    var cosPh0 = Math.cos(ph0);
    var sinPh0 = Math.sin(ph0);
    var cosLam = Math.cos(lam);
    var sinLam = Math.sin(lam);
    return {
      x: cosPh * sinLam,
      y: cosPh0 * sinPh - sinPh0 * cosPh * cosLam,
      z: sinPh0 * sinPh + cosPh0 * cosPh * cosLam
    };
  }

  function lerpAngle(a, b, t) {
    var d = ((b - a + 540) % 360) - 180;
    return a + d * t;
  }

  function easeOut(t) {
    return 1 - Math.pow(1 - t, 3);
  }

  function edgePoint(a, b) {
    var t = a.z / (a.z - b.z);
    return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, z: 0 };
  }

  function visibleChains(ring, rotLon, rotLat) {
    var pts = ring.map(function (ll) {
      return project(ll[0], ll[1], rotLon, rotLat);
    });
    var chains = [];
    var cur = [];
    function end() {
      if (cur.length) {
        chains.push(cur);
        cur = [];
      }
    }
    for (var i = 1; i < pts.length; i++) {
      var a = pts[i - 1];
      var b = pts[i];
      var aVis = a.z > 0;
      var bVis = b.z > 0;
      if (aVis && bVis) {
        if (!cur.length) cur.push(a);
        cur.push(b);
      } else if (aVis && !bVis) {
        if (!cur.length) cur.push(a);
        cur.push(edgePoint(a, b));
        end();
      } else if (!aVis && bVis) {
        cur.push(edgePoint(a, b));
        cur.push(b);
      }
    }
    end();
    if (chains.length > 1 && pts[0].z > 0 && pts[pts.length - 1].z > 0) {
      chains[0] = chains[chains.length - 1].concat(chains[0]);
      chains.pop();
    }
    return chains;
  }

  function addLimbArc(ctx, toXY, from, to) {
    var a0 = Math.atan2(from.y, from.x);
    var a1 = Math.atan2(to.y, to.x);
    var d = a1 - a0;
    while (d > Math.PI) d -= Math.PI * 2;
    while (d < -Math.PI) d += Math.PI * 2;
    var steps = Math.max(3, Math.round(Math.abs(d) / 0.14));
    for (var i = 1; i <= steps; i++) {
      var a = a0 + d * i / steps;
      var xy = toXY({ x: Math.cos(a), y: Math.sin(a) });
      ctx.lineTo(xy[0], xy[1]);
    }
  }

  function strokeChains(ctx, chains, toXY) {
    for (var c = 0; c < chains.length; c++) {
      var chain = chains[c];
      if (chain.length < 2) continue;
      var p = toXY(chain[0]);
      ctx.moveTo(p[0], p[1]);
      for (var i = 1; i < chain.length; i++) {
        p = toXY(chain[i]);
        ctx.lineTo(p[0], p[1]);
      }
    }
  }

  function fillChains(ctx, chains, toXY) {
    for (var c = 0; c < chains.length; c++) {
      var chain = chains[c];
      if (chain.length < 2) continue;
      var p = toXY(chain[0]);
      ctx.moveTo(p[0], p[1]);
      for (var i = 1; i < chain.length; i++) {
        p = toXY(chain[i]);
        ctx.lineTo(p[0], p[1]);
      }
      var first = chain[0];
      var last = chain[chain.length - 1];
      if (first.z < 0.06 && last.z < 0.06) {
        addLimbArc(ctx, toXY, last, first);
      }
      ctx.closePath();
    }
  }

  function readColors(el) {
    var s = getComputedStyle(el);
    return {
      bg: (s.getPropertyValue("--bg") || "#F7F7F6").trim(),
      ink: (s.getPropertyValue("--ink") || "#1A1917").trim(),
      pale: (s.getPropertyValue("--page-pale") || "#D2E4DE").trim(),
      mid: (s.getPropertyValue("--page-mid") || "#A5CBC0").trim(),
      solid: (s.getPropertyValue("--page") || "#40967F").trim(),
      dark: (s.getPropertyValue("--page-dark") || "#255F50").trim(),
      ocean: (s.getPropertyValue("--globe-ocean") || "").trim()
    };
  }

  function hexToRgb(hex) {
    var h = hex.replace("#", "").trim();
    if (h.length === 3) {
      h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
    }
    if (h.length !== 6) return null;
    return {
      r: parseInt(h.slice(0, 2), 16),
      g: parseInt(h.slice(2, 4), 16),
      b: parseInt(h.slice(4, 6), 16)
    };
  }

  function rgba(color, a) {
    var rgb = hexToRgb(color);
    if (!rgb) return color;
    return "rgba(" + rgb.r + "," + rgb.g + "," + rgb.b + "," + a + ")";
  }

  function mix(a, b, t) {
    var A = hexToRgb(a);
    var B = hexToRgb(b);
    if (!A || !B) return a;
    return "rgb(" +
      Math.round(A.r + (B.r - A.r) * t) + "," +
      Math.round(A.g + (B.g - A.g) * t) + "," +
      Math.round(A.b + (B.b - A.b) * t) + ")";
  }

  function parsePlaces(nav) {
    return Array.prototype.map.call(nav.querySelectorAll("[data-place]"), function (el) {
      return {
        id: el.getAttribute("data-place"),
        name: (el.textContent || "").trim(),
        lon: parseFloat(el.getAttribute("data-lon")),
        lat: parseFloat(el.getAttribute("data-lat")),
        iso: el.getAttribute("data-iso") || "",
        href: el.getAttribute("href") || "",
        el: el
      };
    });
  }

  function fillCard(card, place) {
    var src = document.getElementById(place.id);
    if (!card) return;
    if (!src) {
      card.classList.add("is-empty");
      card.innerHTML = '<p class="globe-hint">Drag to turn the globe, or choose a place.</p>';
      return;
    }
    card.innerHTML = "";
    card.classList.remove("is-empty");
    var kicker = src.querySelector(".kicker");
    var head = src.querySelector("h2, h3, h4");
    /* Travel list items (.trip) show every line; other places show the first. */
    var ps = src.classList.contains("trip") ?
      src.querySelectorAll("p:not(.kicker):not(.more)") :
      [src.querySelector("p:not(.kicker):not(.more)")];
    var more = src.querySelector(".more");
    if (kicker) card.appendChild(kicker.cloneNode(true));
    if (head) {
      var h2 = document.createElement("h2");
      h2.innerHTML = head.innerHTML;
      card.appendChild(h2);
    }
    for (var i = 0; i < ps.length; i++) {
      if (ps[i]) card.appendChild(ps[i].cloneNode(true));
    }
    if (more) card.appendChild(more.cloneNode(true));
  }

  function init(block, lands) {
    var ui = block.querySelector(".globe-ui");
    var canvas = block.querySelector(".globe-canvas");
    var stage = block.querySelector(".globe-stage");
    var pinsBox = block.querySelector(".globe-pins");
    var nav = block.querySelector(".globe-nav");
    var card = block.querySelector(".globe-card");
    if (!ui || !canvas || !stage || !nav) return;

    var isHorizon = block.getAttribute("data-layout") === "horizon";
    var isHub = block.getAttribute("data-layout") === "hub";
    var isSplit = block.getAttribute("data-layout") === "split";
    var duration = parseFloat(block.getAttribute("data-duration"));
    if (!duration) duration = 250;
    var navigate = isHorizon || isHub || isSplit || block.hasAttribute("data-navigate");
    var places = parsePlaces(nav);
    var homeLon = parseFloat(block.getAttribute("data-lon")) || 0;
    var homeLat = parseFloat(block.getAttribute("data-lat")) || 0;
    var rotLon = homeLon;
    var rotLat = homeLat;
    var selected = null;
    var anim = 0;
    var toLon = null;
    var toLat = null;
    var tweenFrames = 0;
    var lastTweenFrames = 0;
    var debugEvents = [];
    var debugRotates = [];
    var debugT0 = 0;
    var debugBox = null;
    var dragging = false;
    var moved = false;
    var lastX = 0;
    var lastY = 0;
    var pointerId = null;
    var colors = readColors(block);
    var ctx = canvas.getContext("2d");
    var cssSize = 0;
    var dpr = 1;
    var horizon = null;
    var dockVisible = true;
    var lockDock = document.body.classList.contains("page-hub");
    var didAim = false;
    /* Optional: data-visited="USA JPN ..." fills those countries in the page colour. */
    var visited = {};
    (block.getAttribute("data-visited") || "").split(/\s+/).forEach(function (iso) {
      if (iso) visited[iso] = true;
    });
    var hasVisited = Object.keys(visited).length > 0;

    function capOffset() {
      if (!isHorizon || !horizon || !horizon.r) return 0;
      var hr = horizon.h / horizon.r;
      var y = 1 - Math.max(0.1, hr) * 0.58;
      if (y > 0.96) y = 0.96;
      if (y < 0.55) y = 0.55;
      return Math.asin(y) * 180 / Math.PI;
    }

    /* Optional data-aim-offset tilts the view (degrees south) if a card covers the globe.
       Horizon and split hubs keep the place in the visible globe, so this is 0 by default. */
    function hubOffset() {
      var custom = parseFloat(block.getAttribute("data-aim-offset"));
      return isNaN(custom) ? 0 : custom;
    }

    function aim(lon, lat) {
      return { lon: lon, lat: lat - capOffset() - hubOffset() };
    }

    var aimed = aim(homeLon, homeLat);
    rotLon = aimed.lon;
    rotLat = aimed.lat;

    places.forEach(function (place) {
      if (place.el.getAttribute("data-pin") === "none") return;
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "globe-pin";
      btn.setAttribute("data-place", place.id);
      btn.setAttribute("tabindex", "-1");
      btn.setAttribute("aria-label", place.name);
      btn.innerHTML = '<span class="pin-dot"></span><span class="pin-name"></span>';
      btn.querySelector(".pin-name").textContent = place.name;
      if (place.el.getAttribute("data-label") === "below") btn.classList.add("pin-below");
      btn.addEventListener("click", function () {
        selectPlace(place.id, false);
      });
      pinsBox.appendChild(btn);
      place.pin = btn;
    });
    pinsBox.setAttribute("aria-hidden", "true");
    Array.prototype.forEach.call(nav.querySelectorAll("a"), function (a) {
      if (nav.classList.contains("visually-hidden") || a.classList.contains("visually-hidden")) {
        a.setAttribute("tabindex", "-1");
      }
    });
    Array.prototype.forEach.call(block.querySelectorAll(".globe-fallback a, .map-pin"), function (a) {
      a.setAttribute("tabindex", "-1");
    });

    function toXYFactory(cx, cy, r) {
      return function (p) {
        return [cx + p.x * r, cy - p.y * r];
      };
    }

    function resize() {
      colors = readColors(block);
      dpr = Math.max(1, Math.min(2.5, window.devicePixelRatio || 1));
      if (isHorizon) {
        var w = stage.clientWidth || ui.clientWidth || window.innerWidth;
        var h = stage.clientHeight || ui.clientHeight;
        if (!w || !h) return;
        /* Radius much larger than the viewport so the visible cap is a gentle horizon. */
        var r = Math.max(w * 1.45, h / 0.2);
        horizon = { w: w, h: h, r: r, cx: w / 2, cy: r };
        cssSize = r;
        canvas.width = Math.round(w * dpr);
        canvas.height = Math.round(h * dpr);
        canvas.style.width = w + "px";
        canvas.style.height = h + "px";
        if (!didAim) {
          var first = aim(homeLon, homeLat);
          rotLon = first.lon;
          rotLat = first.lat;
          didAim = true;
        }
      } else {
        var side = stage.clientWidth;
        if (!side) return;
        horizon = null;
        cssSize = side;
        canvas.width = Math.round(side * dpr);
        canvas.height = Math.round(side * dpr);
        canvas.style.width = side + "px";
        canvas.style.height = side + "px";
      }
      draw();
    }

    function metrics() {
      if (isHorizon && horizon) {
        return { cx: horizon.cx * dpr, cy: horizon.cy * dpr, r: horizon.r * dpr };
      }
      var w = canvas.width;
      var h = canvas.height;
      return { cx: w / 2, cy: h / 2, r: Math.min(w, h) / 2 - 1.5 * dpr };
    }

    function draw() {
      var w = canvas.width;
      var h = canvas.height;
      if (!w) return;
      if (!draw.marked) {
        draw.marked = true;
        try { performance.mark("globe-draw"); } catch (err) {}
      }
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, w, h);
      var m = metrics();
      var cx = m.cx;
      var cy = m.cy;
      var r = m.r;
      var toXY = toXYFactory(cx, cy, r);
      var ocean = colors.ocean || mix(colors.bg, colors.pale, 0.45);

      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.fillStyle = ocean;
      ctx.fill();
      ctx.save();
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.clip();

      var i, j, country, chains;
      ctx.beginPath();
      for (i = 0; i < GRATICULE.length; i++) {
        strokeChains(ctx, visibleChains(GRATICULE[i], rotLon, rotLat), toXY);
      }
      ctx.strokeStyle = rgba(colors.ink, 0.09);
      ctx.lineWidth = 0.8 * dpr;
      ctx.lineJoin = "round";
      ctx.stroke();

      ctx.beginPath();
      for (i = 0; i < lands.length; i++) {
        country = lands[i];
        if (selected && selected.iso && country.id === selected.iso) continue;
        if (visited[country.id]) continue;
        for (j = 0; j < country.polys.length; j++) {
          chains = visibleChains(country.polys[j][0], rotLon, rotLat);
          fillChains(ctx, chains, toXY);
        }
      }
      ctx.fillStyle = colors.pale;
      ctx.fill();

      if (hasVisited) {
        ctx.beginPath();
        for (i = 0; i < lands.length; i++) {
          country = lands[i];
          if (!visited[country.id]) continue;
          if (selected && selected.iso && country.id === selected.iso) continue;
          for (j = 0; j < country.polys.length; j++) {
            fillChains(ctx, visibleChains(country.polys[j][0], rotLon, rotLat), toXY);
          }
        }
        ctx.fillStyle = mix(colors.mid, colors.solid, 0.55);
        ctx.fill();
      }

      ctx.beginPath();
      for (i = 0; i < lands.length; i++) {
        country = lands[i];
        if (selected && selected.iso && country.id === selected.iso) continue;
        for (j = 0; j < country.polys.length; j++) {
          chains = visibleChains(country.polys[j][0], rotLon, rotLat);
          strokeChains(ctx, chains, toXY);
        }
      }
      ctx.strokeStyle = rgba(colors.ink, 0.22);
      ctx.lineWidth = (isHorizon ? 1.05 : 0.9) * dpr;
      ctx.lineJoin = "round";
      ctx.stroke();

      if (selected && selected.iso) {
        var hi = null;
        for (i = 0; i < lands.length; i++) {
          if (lands[i].id === selected.iso) {
            hi = lands[i];
            break;
          }
        }
        if (hi) {
          ctx.beginPath();
          for (j = 0; j < hi.polys.length; j++) {
            fillChains(ctx, visibleChains(hi.polys[j][0], rotLon, rotLat), toXY);
          }
          ctx.fillStyle = hasVisited ? colors.dark : mix(colors.mid, colors.solid, 0.28);
          ctx.fill();
          ctx.beginPath();
          for (j = 0; j < hi.polys.length; j++) {
            strokeChains(ctx, visibleChains(hi.polys[j][0], rotLon, rotLat), toXY);
          }
          ctx.strokeStyle = rgba(colors.dark, 0.55);
          ctx.lineWidth = 1.3 * dpr;
          ctx.lineJoin = "round";
          ctx.stroke();
        }
      }

      ctx.restore();

      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.strokeStyle = rgba(colors.ink, 0.22);
      ctx.lineWidth = 1.1 * dpr;
      ctx.stroke();

      positionPins();
    }

    function positionPins() {
      if (!cssSize && !horizon) return;
      var w, h, cx, cy, rad;
      if (isHorizon && horizon) {
        w = horizon.w;
        h = horizon.h;
        cx = horizon.cx;
        cy = horizon.cy;
        rad = horizon.r;
      } else {
        w = cssSize;
        h = cssSize;
        cx = cssSize / 2;
        cy = cssSize / 2;
        rad = cssSize / 2;
      }
      places.forEach(function (place) {
        var p = project(place.lon, place.lat, rotLon, rotLat);
        var pin = place.pin;
        if (!pin) return;
        var x = cx + p.x * rad;
        var y = cy - p.y * rad;
        var off = p.z <= 0.18 || x < -36 || x > w + 36 || y < -16 || y > h + 16;
        if (off) {
          pin.hidden = true;
          return;
        }
        pin.hidden = false;
        pin.style.left = x.toFixed(1) + "px";
        pin.style.top = y.toFixed(1) + "px";
        pin.classList.toggle("is-current", !!(selected && selected.id === place.id));
      });
    }

    function stopAnim() {
      if (anim) {
        cancelAnimationFrame(anim);
        anim = 0;
      }
      toLon = null;
      toLat = null;
    }

    function sameAim(aLon, aLat, bLon, bLat) {
      var dLon = ((bLon - aLon + 540) % 360) - 180;
      return Math.abs(dLon) < 0.2 && Math.abs(bLat - aLat) < 0.2;
    }

    function rotateTo(lon, lat, instant, done, dur) {
      var ms = dur != null ? dur : duration;
      var snap = !!instant || !(ms > 0);
      function finish() {
        anim = 0;
        toLon = null;
        toLat = null;
        block.classList.remove("is-turning");
        if (DEBUG) {
          lastTweenFrames = tweenFrames;
          debugLog("frames=" + lastTweenFrames);
          renderDebug();
        }
        if (done) done();
      }
      if (DEBUG) {
        debugRotate(rotLon, rotLat, lon, lat, snap, ms);
      }
      if (snap) {
        stopAnim();
        rotLon = lon;
        rotLat = lat;
        draw();
        finish();
        return;
      }
      /* Already there, or already easing to this place: do not snap or restart. */
      if (sameAim(rotLon, rotLat, lon, lat)) {
        if (done) done();
        return;
      }
      if (anim && toLon != null && sameAim(toLon, toLat, lon, lat)) {
        return;
      }
      stopAnim();
      toLon = lon;
      toLat = lat;
      var x0 = rotLon;
      var y0 = rotLat;
      var t0 = 0;
      tweenFrames = 0;
      block.classList.add("is-turning");
      function step(now) {
        /* Start the clock on the first frame. iOS often delays rAF until the
           finger lifts; a wall-clock start would skip the whole tween. */
        if (!t0) t0 = now;
        tweenFrames += 1;
        if (DEBUG && (tweenFrames === 1 || tweenFrames % 8 === 0)) renderDebug();
        var t = Math.min(1, (now - t0) / ms);
        var e = easeOut(t);
        rotLon = lerpAngle(x0, lon, e);
        rotLat = y0 + (lat - y0) * e;
        draw();
        if (t < 1) anim = requestAnimationFrame(step);
        else finish();
      }
      anim = requestAnimationFrame(step);
    }

    block.getGlobeRotation = function () {
      return { lon: rotLon, lat: rotLat, toLon: toLon, toLat: toLat, turning: !!anim, frames: lastTweenFrames, reduce: REDUCE.matches };
    };

    function debugMs() {
      if (!debugT0) debugT0 = performance.now();
      return Math.round(performance.now() - debugT0);
    }

    function debugLog(msg) {
      /* kept for overlay; no console noise */
    }

    function debugEvent(type, ev) {
      if (!DEBUG) return;
      var pt = ev && ev.pointerType ? ev.pointerType : "";
      debugEvents.push({ t: debugMs(), type: type, pt: pt });
      if (debugEvents.length > 12) debugEvents.shift();
      renderDebug();
    }

    function debugRotate(x0, y0, x1, y1, snap, ms) {
      debugRotates.push({
        t: debugMs(),
        from: [round1(x0), round1(y0)],
        to: [round1(x1), round1(y1)],
        instant: !!snap,
        ms: ms
      });
      if (debugRotates.length > 6) debugRotates.shift();
    }

    function round1(n) {
      return Math.round(n * 10) / 10;
    }

    function renderDebug() {
      if (!DEBUG) return;
      if (!debugBox) {
        debugBox = document.createElement("pre");
        debugBox.id = "globe-debug";
        debugBox.setAttribute("aria-hidden", "true");
        debugBox.style.cssText = "position:fixed;left:8px;bottom:8px;z-index:9999;margin:0;max-width:92vw;max-height:45vh;overflow:auto;padding:8px 10px;border-radius:8px;background:rgba(20,18,16,.86);color:#fff;font:11px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre-wrap;pointer-events:none;";
        document.body.appendChild(debugBox);
      }
      var mq = function (q) { return window.matchMedia(q).matches; };
      var lines = [];
      lines.push("prm: " + (mq("(prefers-reduced-motion: reduce)") ? "reduce" : "no-preference"));
      lines.push("hover: " + (mq("(hover: hover)") ? "hover" : "none") + "  pointer: " + (mq("(pointer: fine)") ? "fine" : (mq("(pointer: coarse)") ? "coarse" : "?")));
      lines.push("tween frames: " + tweenFrames + "  last: " + lastTweenFrames);
      lines.push("events:");
      debugEvents.forEach(function (e) {
        lines.push("  " + e.t + "ms  " + e.type + (e.pt ? " (" + e.pt + ")" : ""));
      });
      lines.push("rotateTo:");
      debugRotates.forEach(function (r) {
        lines.push("  " + r.t + "ms  " + r.from.join(",") + " → " + r.to.join(",") +
          "  instant=" + r.instant + "  ms=" + r.ms);
      });
      debugBox.textContent = lines.join("\n");
    }

    if (DEBUG) {
      ["touchstart", "pointerdown", "mouseover", "focus", "click"].forEach(function (type) {
        document.addEventListener(type, function (e) {
          if (!e.target || !e.target.closest) return;
          if (!e.target.closest("[data-globe], .hub-btn, .hub-card-slot")) return;
          debugEvent(type, e);
        }, true);
      });
      renderDebug();
    }

    function dockShouldShow() {
      var y = window.scrollY || 0;
      var vh = window.innerHeight;
      var sh = Math.max(document.documentElement.scrollHeight, document.body.scrollHeight);
      return y < 90 || y + vh >= sh - 120;
    }

    function setDockVisible(show, spinIn) {
      if (show === dockVisible) return;
      dockVisible = show;
      if (REDUCE.matches) {
        ui.classList.toggle("is-away", !show);
        return;
      }
      ui.classList.toggle("is-away", !show);
    }

    function onScroll() {
      if (!isHorizon || lockDock) return;
      setDockVisible(dockShouldShow(), true);
    }

    function saveTurn() {
      try { sessionStorage.setItem("globe-lon", String(rotLon)); } catch (err) {}
    }

    function hubStoreKey() {
      if (document.body.classList.contains("page-travel")) return "hub-place:travel";
      if (document.body.classList.contains("page-research")) return "hub-place:research";
      return "";
    }

    function saveHubPlace(idOrPlace) {
      var key = hubStoreKey();
      var id = idOrPlace;
      if (idOrPlace && typeof idOrPlace === "object") {
        id = (idOrPlace.el && idOrPlace.el.getAttribute("data-hub-place")) || idOrPlace.id || "";
      }
      if (!key || !id || id.indexOf("pin-") === 0) return;
      try { sessionStorage.setItem(key, id); } catch (err) {}
    }

    function goTo(place) {
      var href = place.href;
      if (!href) return;
      if (href.charAt(0) === "#") {
        var target = document.getElementById(href.slice(1));
        if (!target) return;
        document.dispatchEvent(new CustomEvent("globe-arrive", { detail: target.id }));
        target.scrollIntoView({ behavior: REDUCE.matches ? "auto" : "smooth", block: "center" });
        return;
      }
      if (!navigate) return;
      if (new URL(href, location.href).pathname === location.pathname) return;
      saveHubPlace(place);
      saveTurn();
      window.location.href = href;
    }

    /* Quiet or instant: just turn. A click that leaves the page navigates at once
       so the view-transition morph is the one 250ms motion (no pre-roll). */
    function selectPlace(id, instant, quiet, dur) {
      var place = null;
      for (var i = 0; i < places.length; i++) {
        if (places[i].id === id) {
          place = places[i];
          break;
        }
      }
      if (!place) return;
      places.forEach(function (p) {
        if (p.id === id) p.el.setAttribute("aria-current", "true");
        else p.el.removeAttribute("aria-current");
      });
      fillCard(card, place);
      var dest = aim(place.lon, place.lat);
      var instantly = !!instant;
      var silent = quiet || instant;
      var leaving = !silent && place.href && place.href.charAt(0) !== "#" && navigate &&
        new URL(place.href, location.href).pathname !== location.pathname;
      if (isHorizon && !dockVisible) setDockVisible(true, false);
      selected = place;
      if (leaving) {
        goTo(place);
        return;
      }
      rotateTo(dest.lon, dest.lat, instantly, null, dur != null ? dur : duration);
      if (!silent) goTo(place);
    }

    /* Other scripts can turn the globe: block.dispatchEvent(new CustomEvent("globe-select", { detail: id or { id, duration, instant, quiet } })) */
    block.addEventListener("globe-select", function (e) {
      var d = e.detail;
      if (d && typeof d === "object") {
        selectPlace(d.id, !!d.instant, d.quiet !== false, d.duration);
      } else {
        selectPlace(d, false, true);
      }
    });

    function plain(e) {
      return !(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button);
    }

    nav.addEventListener("click", function (e) {
      var link = e.target.closest("[data-place]");
      if (!link || !nav.contains(link) || !plain(e)) return;
      e.preventDefault();
      selectPlace(link.getAttribute("data-place"), false);
    });

    /* Cards outside the nav can opt in: <a href="..." data-goto="place-id">. */
    document.addEventListener("click", function (e) {
      var a = e.target.closest("[data-goto]");
      if (!a || nav.contains(a) || !plain(e)) return;
      var id = a.getAttribute("data-goto");
      var known = places.some(function (p) { return p.id === id; });
      if (!known) return;
      e.preventDefault();
      selectPlace(id, false);
    });

    window.addEventListener("pagehide", saveTurn);

    stage.addEventListener("pointerdown", function (e) {
      if (e.button != null && e.button !== 0) return;
      if (e.target.closest(".globe-pin")) return;
      if (isHorizon && !dockVisible) return;
      stopAnim();
      dragging = true;
      moved = false;
      lastX = e.clientX;
      lastY = e.clientY;
      pointerId = e.pointerId;
      stage.classList.add("is-dragging");
      try { stage.setPointerCapture(e.pointerId); } catch (err) {}
      e.preventDefault();
    });

    stage.addEventListener("pointermove", function (e) {
      if (!dragging || e.pointerId !== pointerId) return;
      var dx = e.clientX - lastX;
      var dy = e.clientY - lastY;
      if (!moved && dx * dx + dy * dy < 9) return;
      moved = true;
      lastX = e.clientX;
      lastY = e.clientY;
      var rad = (isHorizon && horizon) ? horizon.r : (cssSize / 2 || 1);
      rotLon -= (dx / rad) * (180 / Math.PI);
      rotLat += (dy / rad) * (180 / Math.PI);
      if (rotLat > 89) rotLat = 89;
      if (rotLat < -89) rotLat = -89;
      draw();
    });

    function endDrag(e) {
      if (!dragging || (e && e.pointerId !== pointerId)) return;
      dragging = false;
      pointerId = null;
      stage.classList.remove("is-dragging");
    }
    stage.addEventListener("pointerup", endDrag);
    stage.addEventListener("pointercancel", endDrag);

    if (typeof ResizeObserver === "function") {
      new ResizeObserver(resize).observe(isHorizon ? ui : stage);
    } else {
      window.addEventListener("resize", resize);
    }
    if (window.visualViewport) {
      visualViewport.addEventListener("resize", resize);
    }

    if (isHorizon) {
      window.addEventListener("scroll", onScroll, { passive: true });
    }

    document.body.classList.add("globe-ready");
    if (isHorizon) document.body.classList.add("globe-horizon");
    resize();

    /* Aim at once so the first visible frame (and the view-transition snapshot)
       is already at the right place. The morph is the one 250ms turn. */
    var savedId = "";
    try { savedId = sessionStorage.getItem(hubStoreKey()) || ""; } catch (err) {}
    var here = block.getAttribute("data-current") || ((isHub || isSplit || block.hasAttribute("data-hub")) ? savedId : "");
    if (here) selectPlace(here, true, true);

    var hash = (location.hash || "").replace(/^#/, "");
    if (hash) selectPlace(hash, true);

    ui.hidden = false;
    block.classList.add("globe-on");
  }

  function hubStoreFromBody() {
    return document.body.classList.contains("page-travel") ? "hub-place:travel"
      : document.body.classList.contains("page-research") ? "hub-place:research" : "";
  }
  function writeHubPlace(id) {
    var key = hubStoreFromBody();
    if (!key || !id) return;
    try { sessionStorage.setItem(key, id); } catch (err) {}
  }
  var back = document.querySelector(".hub-back a[data-hub-place]");
  if (back) writeHubPlace(back.getAttribute("data-hub-place"));
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-hub-place]");
    if (!a) return;
    writeHubPlace(a.getAttribute("data-hub-place"));
  });

  loadLands(); /* start the fetch, or read the session cache, right away */

  function start() {
    var blocks = document.querySelectorAll("[data-globe]");
    if (!blocks.length) return;
    loadLands().then(function (lands) {
      requestAnimationFrame(function () {
        for (var i = 0; i < blocks.length; i++) init(blocks[i], lands);
      });
    }).catch(function () {
      /* Keep the static map. */
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
