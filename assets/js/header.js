/* Navigation FTAB — un seul système.
   - bandeau fixe de 64 px ;
   - menu posé en pixels sur la zone réservée (.nav-slot) ;
   - sous-menu en fixed : top 50 px, left calculé et borné à la fenêtre ;
   - mobile : tiroir latéral, un seul niveau ouvert.                        */
(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var nav = document.querySelector(".nav");
  var slot = document.querySelector(".site-header .nav-slot");
  if (!header || !nav) return;

  /* main.js conservait des mécanismes de l'ancien bandeau : on les neutralise */
  document.querySelectorAll("[data-header-spy]").forEach(function (el) {
    el.removeAttribute("data-header-spy");
  });
  header.removeAttribute("data-compact");
  header.classList.remove("is-compact", "is-solid");

  var root = document.documentElement;
  var mqMobile = window.matchMedia("(max-width: 860px)");
  var items = Array.prototype.slice.call(nav.querySelectorAll(".nav__item.has-panel"));

  function px(v) { return Math.round(v) + "px"; }

  /* --------------------------------------------------- coordonnées pixels */
  /* Le menu est positionné par la feuille de style (bord droit du logo + 120 px).
     On n'écrit plus --nav-x : cette variable forçait le menu sur le slot et le
     collait au logo. On garde la largeur des actions pour le reste du site. */
  function positionNav() {
    var acts = header.querySelector(".header__actions");
    if (acts) {
      var ar = acts.getBoundingClientRect();
      if (ar.width) root.style.setProperty("--actions-w", px(ar.width));
    }
  }

  function positionPanel(item) {
    var panel = item.querySelector(".nav__panel");
    var link = item.querySelector(".nav__link") || item.querySelector("a");
    if (!panel || !link) return;
    var panel = item.querySelector(".nav__panel");
    var link = item.querySelector(".nav__link");
    if (!panel || !link) return;
    /* Le panneau a peut-etre ete place avant que la feuille de style ne
       s'applique : on efface la position puis on remesure a chaque ouverture. */
    panel.style.setProperty("left", "", "important");
    panel.style.setProperty("max-width", "", "important");
    panel.offsetWidth;   /* reflow avant de relire les positions */
    /* Placement exact : on ouvre le panneau, on le pose a left:0, on lit son
       origine reelle, puis on pose la difference avec l'origine de l'onglet.
       S'il deborderait a droite, il s'aligne sur le bord de l'ecran. */
    var margin = 16;
    panel.classList.add("is-open");
    panel.style.setProperty("left", "0px", "important");
    panel.style.setProperty("right", "auto", "important");
    var r = panel.getBoundingClientRect().left;
    var tab = link.getBoundingClientRect().left;
    var w = panel.getBoundingClientRect().width || 700;
    var desired = Math.round(tab - r);
    var fits = desired >= margin && desired + w + margin <= window.innerWidth;
    var finalLeft = fits ? desired : Math.max(margin, Math.round(window.innerWidth - w - margin));
    panel.style.setProperty("left", finalLeft + "px", "important");
    panel.style.setProperty("max-width", Math.round(window.innerWidth - 2 * margin) + "px", "important");
    /* deuxieme mesure : les marges de la feuille changent la largeur */
    var r2 = 0;
    panel.style.setProperty("left", "0px", "important");
    r2 = panel.getBoundingClientRect().left;
    var w2 = panel.getBoundingClientRect().width;
    var d2 = Math.round(tab - r2);
    var ok2 = d2 >= margin && d2 + w2 + margin <= window.innerWidth;
    panel.style.setProperty("left", (ok2 ? d2 : Math.max(margin, Math.round(window.innerWidth - w2 - margin))) + "px", "important");
  }

  /* ------------------------------------------------------ ouverture/fermeture */
  function closeAll(except) {
    items.forEach(function (it) {
      if (it !== except) {
        it.classList.remove("is-open");
        var link = it.querySelector(".nav__link");
        if (link) link.setAttribute("aria-expanded", "false");
      }
    });
  }

  function openItem(item) {
    closeAll(item);
    positionPanel(item);
    item.classList.add("is-open");
    var link = item.querySelector(".nav__link");
    if (link) link.setAttribute("aria-expanded", "true");
  }

  function closeItem(item) {
    item.classList.remove("is-open");
    var link = item.querySelector(".nav__link");
    if (link) link.setAttribute("aria-expanded", "false");
  }

  items.forEach(function (item) {
    var link = item.querySelector(".nav__link");
    var panel = item.querySelector(".nav__panel");
    var timer = null;

    function open() { clearTimeout(timer); openItem(item); }
    function close() { clearTimeout(timer); closeItem(item); }
    function closeSoon() { clearTimeout(timer); timer = setTimeout(close, 140); }

    item.addEventListener("mouseenter", function () { if (!mqMobile.matches) open(); });
    item.addEventListener("mouseleave", function () { if (!mqMobile.matches) closeSoon(); });
    if (panel) {
      panel.addEventListener("mouseenter", function () { if (!mqMobile.matches) open(); });
      panel.addEventListener("mouseleave", function () { if (!mqMobile.matches) closeSoon(); });
    }
    item.addEventListener("focusin", function () { if (!mqMobile.matches) open(); });
    item.addEventListener("focusout", function (e) {
      if (!mqMobile.matches && !item.contains(e.relatedTarget)) close();
    });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Escape") {
        close();
        if (link) link.focus();
      }
    });

    if (link) {
      link.setAttribute("aria-haspopup", "true");
      link.setAttribute("aria-expanded", "false");
      link.addEventListener("click", function (e) {
        if (mqMobile.matches) {
          e.preventDefault();
          var wasOpen = item.classList.contains("is-open");
          closeAll(null);
          if (!wasOpen) openItem(item);
        } else if (!link.getAttribute("href") || link.getAttribute("href") === "#") {
          e.preventDefault();
          item.classList.contains("is-open") ? close() : openItem(item);
        }
      });
    }
  });

  /* ------------------------------------------------------------- tiroir mobile */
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

  nav.querySelectorAll(".nav__panel a, .nav__all").forEach(function (a) {
    a.addEventListener("click", function () { if (mqMobile.matches) setMenu(false); });
  });

  document.addEventListener("click", function (e) {
    if (mqMobile.matches && nav.classList.contains("is-open") && !nav.contains(e.target) &&
        !(e.target.closest && e.target.closest(".menu-toggle"))) {
      setMenu(false);
    }
    if (!mqMobile.matches && nav.contains(e.target) === false && !(e.target.closest && e.target.closest(".nav"))) {
      closeAll(null);
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (nav.classList.contains("is-open")) setMenu(false);
      closeAll(null);
    }
  });

  /* --------------------------------------------------------- mise à jour */
  function refresh() {
    positionNav();
    if (!mqMobile.matches) {
      var opened = nav.querySelector(".nav__item.is-open");
      if (opened) positionPanel(opened);
    } else {
      setMenu(false);
    }
  }

  positionNav();
  requestAnimationFrame(positionNav);
  setTimeout(refresh, 120);
  setTimeout(refresh, 600);
  window.addEventListener("resize", refresh);
  window.addEventListener("orientationchange", refresh);
  window.addEventListener("load", positionNav);
  if (window.ResizeObserver) {
    new ResizeObserver(positionNav).observe(slot || document.body);
  }
  if (document.fonts && document.fonts.ready) {
    document.fonts.ready.then(positionNav);
  }

  /* hauteur réelle du bandeau exposée au reste du site */
  // minimum de 76 px : l'emblème (65 px) reste dans la barre, sans déborder sur la zone hero
  function setHeaderHeight() {
    root.style.setProperty("--header-h", Math.max(76, header.offsetHeight) + "px");
  }
  setHeaderHeight();
  window.addEventListener("resize", setHeaderHeight);
  if (window.ResizeObserver) new ResizeObserver(setHeaderHeight).observe(header);
})();
