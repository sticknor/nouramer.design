(function () {
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".menu-toggle");
  var menu = document.getElementById("site-menu");

  if (header && document.body.classList.contains("home")) {
    var onScroll = function () {
      header.classList.toggle("is-solid", window.scrollY > window.innerHeight * 0.72);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  function closeMenu() {
    if (!menu || !toggle) return;
    menu.classList.remove("is-open");
    menu.hidden = true;
    toggle.setAttribute("aria-expanded", "false");
    toggle.textContent = "Menu";
    document.body.classList.remove("menu-open");
  }

  function openMenu() {
    menu.hidden = false;
    menu.classList.add("is-open");
    toggle.setAttribute("aria-expanded", "true");
    toggle.textContent = "Close";
    document.body.classList.add("menu-open");
    var first = menu.querySelector("a, button");
    if (first) first.focus();
  }

  if (toggle && menu) {
    toggle.addEventListener("click", function () {
      if (menu.classList.contains("is-open")) closeMenu();
      else openMenu();
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeMenu();
    });
    menu.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", closeMenu);
      link.addEventListener("mouseenter", function () {
        var caption = document.querySelector("[data-preview-caption]");
        var image = document.querySelector("[data-preview-image]");
        if (caption && link.dataset.preview) caption.textContent = link.dataset.preview;
        if (image && link.hasAttribute("data-preview-img")) {
          var src = link.getAttribute("data-preview-img");
          image.hidden = !src;
          if (src) image.setAttribute("src", src);
        }
      });
    });
    var expander = menu.querySelector(".menu-expand");
    var sub = document.getElementById("menu-client-sub");
    if (expander && sub) {
      expander.addEventListener("click", function () {
        var open = expander.getAttribute("aria-expanded") === "true";
        expander.setAttribute("aria-expanded", open ? "false" : "true");
        sub.classList.toggle("is-open", !open);
      });
    }
  }

  var splash = document.querySelector(".splash");
  if (splash) {
    // The splash is pinned; fade it out as the page content scrolls up over it.
    var fade = splash.querySelector(".splash-fade");
    var setFade = function () {
      var amount = Math.min(1, Math.max(0, window.scrollY / (window.innerHeight * 0.8)));
      if (fade) fade.style.setProperty("--fade", amount.toFixed(3));
    };
    window.addEventListener("scroll", setFade, { passive: true });
    window.addEventListener("resize", setFade);
    setFade();

    var scenes = Array.prototype.slice.call(splash.querySelectorAll(".scene"));
    var films = scenes.map(function (scene) { return scene.querySelector("video"); });
    var tabs = Array.prototype.slice.call(splash.querySelectorAll("[data-scene-tab]"));
    var segs = Array.prototype.slice.call(splash.querySelectorAll(".seg"));
    var caption = document.getElementById("scene-caption");
    var pause = splash.querySelector(".pause");
    var index = 0;
    var timer = null;
    var paused = reduced;
    // Scenes crossfade under a brief dark wash, and the hero text dips out and back
    // with it. FADE and HALF match the transition lengths in site.css.
    var FADE = 800;
    var HALF = 400;
    var changing = false;
    var target = 0;

    function stop() {
      if (timer) window.clearTimeout(timer);
      timer = null;
    }

    // A scene normally moves on when its film ends. This covers a scene whose
    // film is missing or could not start.
    function wait() {
      stop();
      if (paused) return;
      timer = window.setTimeout(function () {
        var film = films[index];
        if (film && !film.paused && !film.ended) return;
        go(index + 1);
      }, 7000);
    }

    function mark(current) {
      tabs.forEach(function (tab, i) {
        var on = i === current;
        tab.classList.toggle("is-active", on);
        tab.setAttribute("aria-selected", on ? "true" : "false");
      });
      segs.forEach(function (seg, i) {
        seg.classList.toggle("is-on", i < current);
      });
    }

    function label() {
      if (caption) caption.textContent = scenes[index].getAttribute("data-caption") || "";
    }

    function go(next) {
      target = (next + scenes.length) % scenes.length;
      if (reduced) {
        show(target);
        label();
        return;
      }
      if (changing) {
        mark(target);
        return;
      }
      if (target === index) return;
      changing = true;
      // The outgoing scene stays in place, still playing, while the next fades in over it.
      var from = index;
      scenes[from].classList.add("is-leaving");
      show(target);
      splash.classList.add("is-changing");
      window.setTimeout(function () {
        // The text is hidden at the midpoint, so the caption changes unseen.
        label();
        splash.classList.remove("is-changing");
        changing = false;
        if (target !== index) go(target);
      }, HALF);
      window.setTimeout(function () {
        scenes[from].classList.remove("is-leaving");
        if (from !== index && films[from]) films[from].pause();
      }, FADE);
    }

    function show(next) {
      index = (next + scenes.length) % scenes.length;
      scenes.forEach(function (scene, i) {
        var on = i === index;
        scene.classList.toggle("is-active", on);
        var film = films[i];
        if (!film) return;
        if (!on) {
          if (!scene.classList.contains("is-leaving")) film.pause();
        } else if (!paused) {
          if (film.readyState > 0) film.currentTime = 0;
          film.play().catch(function () {});
        }
      });
      // Start loading the following film so it is ready when its turn comes.
      var upcoming = films[(index + 1) % scenes.length];
      if (upcoming && !paused && upcoming.readyState === 0 && upcoming.getAttribute("preload") === "none") {
        upcoming.setAttribute("preload", "auto");
        upcoming.load();
      }
      mark(index);
      wait();
    }

    films.forEach(function (film, i) {
      if (!film) return;
      // Begin the crossfade just before the film runs out, so it is still moving as it leaves.
      film.addEventListener("timeupdate", function () {
        if (i !== index || paused || changing || !film.duration) return;
        if (film.duration - film.currentTime <= FADE / 1000) go(index + 1);
      });
      film.addEventListener("ended", function () {
        if (i === index && !paused && !changing) go(index + 1);
      });
    });

    // Browsers pause silent films in a hidden tab; pick up again on return.
    document.addEventListener("visibilitychange", function () {
      if (paused) return;
      if (document.hidden) {
        stop();
        return;
      }
      var film = films[index];
      if (film && !film.ended) film.play().catch(function () {});
      wait();
    });

    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        go(Number(tab.getAttribute("data-scene-tab")));
      });
    });

    if (pause) {
      if (reduced) pause.classList.add("is-paused");
      pause.addEventListener("click", function () {
        paused = !paused;
        pause.classList.toggle("is-paused", paused);
        pause.setAttribute("aria-label", paused ? "Play scenes" : "Pause scenes");
        var film = films[index];
        if (paused) {
          stop();
          if (film) film.pause();
        } else {
          if (film) film.play().catch(function () {});
          wait();
        }
      });
    }

    var cue = splash.querySelector(".scroll-cue");
    if (cue) {
      cue.addEventListener("click", function () {
        var target = document.getElementById("practice");
        if (target) target.scrollIntoView({ behavior: reduced ? "auto" : "smooth" });
      });
    }

    show(0);
  }

  // Films sit over a still render and are revealed once they are really playing.
  document.querySelectorAll(".scene video").forEach(function (film) {
    film.addEventListener("playing", function () { film.classList.add("is-ready"); });
  });

  document.querySelectorAll("[data-filter-group]").forEach(function (group) {
    var buttons = group.querySelectorAll("[data-filter]");
    var rows = group.querySelectorAll("[data-type]");
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        var value = button.getAttribute("data-filter");
        buttons.forEach(function (item) {
          var on = item === button;
          item.classList.toggle("is-active", on);
          item.setAttribute("aria-pressed", on ? "true" : "false");
        });
        rows.forEach(function (row) {
          var show = value === "all" || row.getAttribute("data-type") === value;
          row.hidden = !show;
        });
      });
    });
  });

  document.querySelectorAll("[data-rail]").forEach(function (rail) {
    var scroller = rail.querySelector(".rail");
    var items = scroller.querySelectorAll(".rail-item");
    var prev = rail.querySelector("[data-dir='-1']");
    var next = rail.querySelector("[data-dir='1']");
    var counter = rail.querySelector(".counter");
    var bar = rail.querySelector(".rail-progress span");
    if (!items.length) return;

    function visibleCount() {
      var width = items[0].getBoundingClientRect().width;
      var gap = 24;
      return Math.max(1, Math.round((scroller.clientWidth + gap) / (width + gap)));
    }

    function update() {
      var width = items[0].getBoundingClientRect().width + 24;
      var first = Math.round(scroller.scrollLeft / width);
      var count = visibleCount();
      var start = Math.min(first + 1, items.length);
      var end = Math.min(first + count, items.length);
      if (counter) {
        counter.textContent = String(start).padStart(2, "0") + "–" + String(end).padStart(2, "0") + " / " + String(items.length).padStart(2, "0");
      }
      if (prev) prev.disabled = scroller.scrollLeft <= 2;
      if (next) next.disabled = scroller.scrollLeft + scroller.clientWidth >= scroller.scrollWidth - 2;
      if (bar) {
        var max = scroller.scrollWidth - scroller.clientWidth;
        var ratio = max <= 0 ? 1 : (scroller.scrollLeft / max);
        var span = items.length === 0 ? 1 : count / items.length;
        bar.style.width = Math.min(100, (span + (1 - span) * ratio) * 100) + "%";
      }
    }

    function step(direction) {
      var width = items[0].getBoundingClientRect().width + 24;
      scroller.scrollBy({ left: direction * width, behavior: reduced ? "auto" : "smooth" });
    }

    if (prev) prev.addEventListener("click", function () { step(-1); });
    if (next) next.addEventListener("click", function () { step(1); });
    scroller.addEventListener("scroll", update, { passive: true });
    window.addEventListener("resize", update);
    update();
  });

  document.querySelectorAll("[data-tabs]").forEach(function (viewer) {
    var tabs = viewer.querySelectorAll("[data-tab]");
    var panels = viewer.querySelectorAll("[data-panel]");
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var name = tab.getAttribute("data-tab");
        tabs.forEach(function (item) {
          var on = item === tab;
          item.classList.toggle("is-active", on);
          item.setAttribute("aria-selected", on ? "true" : "false");
        });
        panels.forEach(function (panel) {
          panel.classList.toggle("is-active", panel.getAttribute("data-panel") === name);
        });
      });
    });
    viewer.querySelectorAll(".drawing").forEach(function (drawing) {
      drawing.addEventListener("click", function () {
        var panel = drawing.parentElement;
        // Full-width drawings are already at their largest.
        if (panel.classList.contains("is-wide")) return;
        var zoomed = drawing.classList.contains("is-zoomed");
        panel.querySelectorAll(".drawing").forEach(function (item) {
          item.classList.remove("is-zoomed");
        });
        drawing.classList.toggle("is-zoomed", !zoomed);
        if (!zoomed) {
          var top = drawing.getBoundingClientRect().top + window.scrollY - 96;
          window.scrollTo({ top: top, behavior: reduced ? "auto" : "smooth" });
        }
      });
    });
  });

  document.querySelectorAll("[data-view-group]").forEach(function (group) {
    var buttons = group.querySelectorAll("[data-view]");
    var panels = group.querySelectorAll("[data-view-panel]");
    buttons.forEach(function (button) {
      button.addEventListener("click", function () {
        var name = button.getAttribute("data-view");
        buttons.forEach(function (item) {
          var on = item === button;
          item.classList.toggle("is-active", on);
          item.setAttribute("aria-pressed", on ? "true" : "false");
        });
        panels.forEach(function (panel) {
          panel.hidden = panel.getAttribute("data-view-panel") !== name;
        });
      });
    });
  });

  var gate = document.querySelector("[data-gate]");
  if (gate) {
    var form = gate.querySelector("form");
    var error = gate.querySelector(".gate-error");
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var value = form.password.value.trim();
      if (value === "review") {
        try { sessionStorage.setItem("nouramer-gate", "open"); } catch (e) {}
        document.documentElement.classList.add("is-unlocked");
        error.textContent = "";
        var library = document.getElementById("library");
        if (library) library.scrollIntoView();
      } else {
        error.textContent = "That password isn’t recognized.";
      }
    });
    var lockButton = document.querySelector("[data-lock]");
    if (lockButton) {
      lockButton.addEventListener("click", function () {
        try { sessionStorage.removeItem("nouramer-gate"); } catch (e) {}
        document.documentElement.classList.remove("is-unlocked");
        window.scrollTo(0, 0);
      });
    }
  }

  if (window.location.hash) {
    var hashed = document.querySelector(window.location.hash);
    if (hashed) hashed.scrollIntoView();
  }
})();
