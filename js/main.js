/* Hurleys Skip Hire — shared behaviour: nav, reveals, price checker, skip picker, assistant */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  /* ---------- mobile nav ---------- */
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () { document.body.classList.remove("nav-open"); });
    });
  }

  /* ---------- reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("visible"); io.unobserve(e.target); }
      });
    }, { threshold: 0.1 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("visible"); });
  }

  /* ---------- postcode price checker ---------- */
  // Coverage: real Hurleys districts. Prices ILLUSTRATIVE for the mockup.
  var COVERAGE = { AL: [1,2,3,4,5,6,7,8,9,10], EN: [1,2,3,4,5,6,7,8], N: [11,12,13,14,15,16,17,18,19,20,21], NW: [7], SG: [3,4,5,6,7,8,9,10,11,12,13,14], WD: [6,7,17,23,24,25] };
  var BASE = { midi: 235, builders: 285, maxi: 355 };

  function parsePostcode(raw) {
    var m = raw.toUpperCase().replace(/\s+/g, "").match(/^([A-Z]{1,2})(\d{1,2})/);
    if (!m) return null;
    return { area: m[1], district: parseInt(m[2], 10) };
  }

  function covered(pc) {
    return COVERAGE[pc.area] && COVERAGE[pc.area].indexOf(pc.district) !== -1;
  }

  document.querySelectorAll("[data-checker]").forEach(function (box) {
    var input = box.querySelector("input");
    var btn = box.querySelector("button");
    var results = box.querySelector(".checker-results");
    var permitSel = box.querySelector("select");
    var permitFlag = box.querySelector(".permit-flag");

    function run() {
      var pc = parsePostcode(input.value || "");
      var head = results.querySelector(".cr-head");
      if (!pc) {
        head.textContent = "Please enter a valid postcode, e.g. EN6 3JN";
        results.querySelector(".cr-grid").style.display = "none";
        results.classList.add("show");
        if (permitFlag) permitFlag.classList.remove("show");
        return;
      }
      if (!covered(pc)) {
        head.textContent = pc.area + pc.district + " looks outside our patch — call 0800 883 0426 and we'll see what we can do.";
        results.querySelector(".cr-grid").style.display = "none";
        results.classList.add("show");
        if (permitFlag) permitFlag.classList.remove("show");
        return;
      }
      var uplift = (pc.area === "N" || pc.area === "NW") ? 15 : 0;
      head.textContent = "Skip prices for " + pc.area + pc.district + " — delivery included:";
      results.querySelector(".cr-grid").style.display = "";
      results.querySelector("[data-price=midi]").textContent = "£" + (BASE.midi + uplift);
      results.querySelector("[data-price=builders]").textContent = "£" + (BASE.builders + uplift);
      results.querySelector("[data-price=maxi]").textContent = "£" + (BASE.maxi + uplift);
      results.classList.add("show");
      if (permitFlag) {
        var onRoad = permitSel && permitSel.value === "road";
        permitFlag.classList.toggle("show", !!onRoad);
      }
    }

    btn.addEventListener("click", run);
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); run(); } });
    if (permitSel) permitSel.addEventListener("change", function () {
      if (results.classList.contains("show")) run();
    });
  });

  /* ---------- which skip do I need? picker ---------- */
  var picker = document.getElementById("skip-picker");
  if (picker) {
    var RESULTS = {
      midi: { name: "Midi Skip — 4 yards", img: "images/skip-midi.png", blurb: "Perfect for small clear-outs, bathroom refits and garden tidy-ups. Holds 40–45 bin bags." },
      builders: { name: "Builders Skip — 7 yards", img: "images/skip-builders.png", blurb: "The all-rounder: kitchen refits, medium renovations and bulky furniture. Holds 60–65 bin bags." },
      maxi: { name: "Maxi Skip — 12 yards", img: "images/skip-maxi.png", blurb: "For full house clearances and big light-bulky loads. Holds around 120 bin bags." }
    };
    var steps = picker.querySelectorAll(".picker-step");
    var answers = {};

    function show(i) {
      steps.forEach(function (s, n) { s.classList.toggle("active", n === i); });
    }

    picker.querySelectorAll(".picker-step[data-step] button[data-val]").forEach(function (b) {
      b.addEventListener("click", function () {
        var step = b.closest(".picker-step");
        answers[step.getAttribute("data-step")] = b.getAttribute("data-val");
        var idx = Array.prototype.indexOf.call(steps, step);
        if (idx < steps.length - 2) { show(idx + 1); return; }
        // score: job sets base, volume adjusts, heavy caps at builders (weight limits)
        var size = answers.job === "small" ? "midi" : answers.job === "big" ? "maxi" : "builders";
        if (answers.volume === "lots" && size === "midi") size = "builders";
        if (answers.volume === "lots" && size === "builders" && answers.heavy !== "yes") size = "maxi";
        if (answers.heavy === "yes" && size === "maxi") size = "builders";
        var r = RESULTS[size];
        var out = picker.querySelector(".picker-result");
        out.querySelector("h4").textContent = r.name;
        out.querySelector("img").src = r.img;
        out.querySelector(".pr-blurb").textContent = r.blurb;
        if (answers.heavy === "yes") {
          out.querySelector(".pr-note").textContent = "Heavy waste (soil, rubble, hardcore) has weight limits — larger skips can't be filled to the top with it. Call us and we'll advise.";
        } else {
          out.querySelector(".pr-note").textContent = "";
        }
        show(steps.length - 1);
      });
    });
    picker.querySelectorAll(".picker-restart").forEach(function (b) {
      b.addEventListener("click", function () { answers = {}; show(0); });
    });
    show(0);
  }

  /* ---------- assistant ---------- */
  var SCRIPT = {
    start: {
      msg: "Hello! Hurleys here — family-run since 1984. What can we help with?",
      options: [
        ["What size skip do I need?", "size"],
        ["What can go in a skip?", "waste"],
        ["Do I need a permit?", "permit"],
        ["How fast can you deliver?", "delivery"],
        ["Prices & booking", "prices"]
      ]
    },
    size: {
      msg: "Quick rule of thumb: <strong>Midi (4yd)</strong> ≈ 40–45 bin bags for small clear-outs; <strong>Builders (7yd)</strong> ≈ 60–65 bags, our most popular; <strong>Maxi (12yd)</strong> ≈ 120 bags for full clearances. Try the \"Which skip do I need?\" picker on our <a href='skip-hire.html'>skip hire page</a>.",
      options: [["What about heavy waste?", "heavy"], ["Back to start", "start"]]
    },
    heavy: {
      msg: "Soil, rubble and hardcore are heavy — skips have weight limits, so bigger isn't always better. A Midi or Builders skip filled level is usually right. Call <strong>0800 883 0426</strong> and we'll advise for your job.",
      options: [["Back to start", "start"]]
    },
    waste: {
      msg: "Most household and building waste is fine. NOT allowed: paint tins with wet paint, tyres, batteries (especially lithium!), fridges/freezers, asbestos, gas bottles and plasterboard mixed with other waste. Unsure about something?",
      options: [
        ["Paint?", "paint"],
        ["Tyres?", "tyres"],
        ["Batteries?", "batteries"],
        ["Back to start", "start"]
      ]
    },
    paint: {
      msg: "Wet paint can't go in a skip. Fully dried-out tins (leave the lid off, or add sand/sawdust to dry it) are usually fine. Small amounts of leftover paint can also go to your local household waste site.",
      options: [["Back to waste rules", "waste"], ["Back to start", "start"]]
    },
    tyres: {
      msg: "Tyres can't go in a skip — they're banned from landfill and need specialist recycling. Your local tyre fitter will usually take them for a small fee.",
      options: [["Back to waste rules", "waste"], ["Back to start", "start"]]
    },
    batteries: {
      msg: "Please never put batteries in a skip — lithium batteries especially can cause fires at the transfer station. Take them to a battery recycling point (most supermarkets have one).",
      options: [["Back to waste rules", "waste"], ["Back to start", "start"]]
    },
    permit: {
      msg: "If the skip goes on your driveway or private land — no permit needed. On the road or public highway — yes, and <strong>we arrange it for you</strong>. Costs vary by council (e.g. Enfield £97 for 14 days). Details on our <a href='permits.html'>permits page</a>.",
      options: [["Back to start", "start"]]
    },
    delivery: {
      msg: "Same-day delivery is often possible if you <strong>call us on 0800 883 0426</strong>. Online bookings need 48 hours' notice. We deliver at a time that suits you.",
      options: [["Back to start", "start"]]
    },
    prices: {
      msg: "Pop your postcode into the price checker on the <a href='index.html'>homepage</a> for instant indicative prices, or call <strong>0800 883 0426</strong> for an exact quote — including wait &amp; load and commercial rates.",
      options: [["Back to start", "start"]]
    }
  };

  function buildAssistant() {
    var launcher = document.createElement("button");
    launcher.className = "assistant-launcher";
    launcher.setAttribute("aria-label", "Open the Hurleys assistant");
    launcher.textContent = "Hi";

    var panel = document.createElement("div");
    panel.className = "assistant-panel";
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-label", "Hurleys assistant");
    panel.innerHTML =
      '<div class="assistant-head"><div class="a-title">Hurleys Assistant</div>' +
      '<div class="a-sub">Skip sizes, waste rules &amp; permits — instant answers</div></div>' +
      '<div class="assistant-body"></div>' +
      '<div class="assistant-foot">Demo assistant for this design concept. For anything urgent call 0800 883 0426.</div>';

    document.body.appendChild(launcher);
    document.body.appendChild(panel);
    var body = panel.querySelector(".assistant-body");

    function goTo(key, userLabel) {
      var node = SCRIPT[key];
      if (!node) return;
      if (userLabel) {
        var u = document.createElement("div");
        u.className = "a-msg a-user";
        u.textContent = userLabel;
        body.appendChild(u);
      }
      var m = document.createElement("div");
      m.className = "a-msg a-bot";
      m.innerHTML = node.msg;
      body.appendChild(m);
      var opts = document.createElement("div");
      opts.className = "a-options";
      node.options.forEach(function (o) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = o[0];
        b.addEventListener("click", function () { opts.remove(); goTo(o[1], o[0]); });
        opts.appendChild(b);
      });
      body.appendChild(opts);
      body.scrollTop = body.scrollHeight;
    }

    var started = false;
    launcher.addEventListener("click", function () {
      var open = panel.classList.toggle("open");
      launcher.setAttribute("aria-expanded", open ? "true" : "false");
      if (open && !started) { started = true; goTo("start", null); }
    });
  }
  buildAssistant();
})();
