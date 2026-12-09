/* Header & mega-menu FTAB — réplique du comportement GoHUB */
(function () {
  "use strict";
  var header = document.querySelector(".site-header");
  var nav = document.querySelector(".site-header .nav");
  if (!nav) return;

  // Neutralise les anciens mécanismes de main.js (spy de sections, état compact).
  document.querySelectorAll("[data-header-spy]").forEach(function (el) { el.removeAttribute("data-header-spy"); });
  if (header) {
    header.removeAttribute("data-compact");
    header.classList.remove("is-compact", "is-solid");
  }
  nav.querySelectorAll(".nav__item").forEach(function (it) {
    it.removeAttribute("data-open");
    it.classList.remove("is-open");
  });

  var items = Array.prototype.slice.call(nav.querySelectorAll(".nav__item.has-panel"));

  function closeAll(except) {
    items.forEach(function (it) { if (it !== except) it.classList.remove("is-open"); });
  }

  items.forEach(function (item) {
    var link = item.querySelector(".nav__link");
    var panel = item.querySelector(".nav__panel");
    var timer = null;
    function open() { clearTimeout(timer); closeAll(item); item.classList.add("is-open"); }
    function close() { clearTimeout(timer); item.classList.remove("is-open"); item.removeAttribute("data-open"); }
    function closeSoon() { clearTimeout(timer); timer = setTimeout(close, 150); }

    item.addEventListener("mouseenter", open);
    item.addEventListener("mouseleave", closeSoon);
    item.addEventListener("focusin", open);
    item.addEventListener("focusout", function (e) { if (!item.contains(e.relatedTarget)) close(); });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { close(); if (link) link.focus(); }
    });
    if (panel) {
      panel.addEventListener("mouseenter", open);
      panel.addEventListener("mouseleave", closeSoon);
    }
    if (link) {
      link.addEventListener("click", function (e) {
        var mobile = window.matchMedia("(max-width: 860px)").matches;
        if (mobile) {
          e.preventDefault();
          var on = item.classList.contains("is-open");
          closeAll(null);
          if (!on) item.classList.add("is-open");
        } else if (link.getAttribute("href") === "#" || link.getAttribute("href") === "") {
          e.preventDefault();
          item.classList.contains("is-open") ? close() : open();
        }
      });
      link.setAttribute("aria-haspopup", "true");
    }
  });

  document.addEventListener("click", function (e) {
    if (!nav.contains(e.target) && !(e.target.closest && e.target.closest(".menu-toggle"))) {
      closeAll(null);
      var t = document.querySelector(".menu-toggle");
      if (nav.classList.contains("is-open")) setMenu(false);
    }
  });

  var toggle = document.querySelector(".menu-toggle");
  function setMenu(open) {
    nav.classList.toggle("is-open", open);
    document.body.classList.toggle("nav-open", open);
    if (toggle) {
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    }
    if (!open) closeAll(null);
  }
  if (toggle) {
    toggle.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      setMenu(!nav.classList.contains("is-open"));
    });
  }
  var navClose = nav.querySelector("[data-nav-close]");
  if (navClose) navClose.addEventListener("click", function () { setMenu(false); });
  nav.querySelectorAll(".nav__item > .nav__panel a").forEach(function (a) {
    a.addEventListener("click", function () {
      if (window.matchMedia("(max-width: 860px)").matches) setMenu(false);
    });
  });
  window.addEventListener("resize", function () {
    if (!window.matchMedia("(max-width: 860px)").matches) setMenu(false);
  });

  function setHeaderHeight() {
    if (!header) return;
    document.documentElement.style.setProperty("--header-h", header.offsetHeight + "px");
  }
  setHeaderHeight();
  window.addEventListener("resize", setHeaderHeight);
  window.addEventListener("load", setHeaderHeight);
  if (header && window.ResizeObserver) new ResizeObserver(setHeaderHeight).observe(header);

  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 10); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }
})();
