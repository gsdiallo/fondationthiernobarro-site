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

  function openLinkOf(item) {
    var a = item.querySelector(".nav__link");
    if (!a) {
      a = Array.prototype.filter.call(item.querySelectorAll("a"), function (x) {
        return !!x.getAttribute("aria-expanded") || !!x.getAttribute("aria-controls");
      })[0];
    }
    return a || item.querySelector("a");
  }

  function positionPanel(item) {
    var panel = item.querySelector(".nav__panel");
    var link = openLinkOf(item);
    if (!panel || !link) return;
    /* On repart de zero a chaque ouverture : le panneau ne doit garder aucune
       valeur d'une ouverture precedente ni du chargement de la feuille de style. */
    panel.style.setProperty("left", "", "important");
    panel.style.setProperty("right", "", "important");
    panel.style.setProperty("top", "", "important");
    panel.style.setProperty("max-width", "", "important");
    panel.style.setProperty("--panel-shift", "0px");
    panel.offsetWidth;   /* reflow : la feuille de style est appliquee */
    var margin = 16;
    /* --- horizontal : le panneau s'ouvre a l'aplomb de son onglet --- */
    var tab = link.getBoundingClientRect().left;
    panel.style.setProperty("left", "0px", "important");
    var w = panel.getBoundingClientRect().width;
    var origine = panel.getBoundingClientRect().left;
    var finalLeft = Math.round(tab - origine);
    var maxLeft = Math.round(window.innerWidth - w - margin);
    if (finalLeft > maxLeft) finalLeft = maxLeft;
    if (finalLeft < margin) finalLeft = margin;
    panel.style.setProperty("max-width", Math.round(window.innerWidth - 2 * margin) + "px", "important");
    panel.style.setProperty("left", finalLeft + "px", "important");
    /* --- vertical : le panneau remonte jusqu'au rebord du menu ---
       top est en position fixe (coordonnees fenetre) : on mesure le haut rendu
       par la feuille de style, puis on cale le panneau pour que son bord
       superieur touche le bas de la barre. Le decalage passe par une variable
       CSS, insensible aux regles !important ecrites sur top. */
    var rendu = panel.getBoundingClientRect().top;
    panel.style.setProperty("--panel-shift", Math.round(nav.getBoundingClientRect().bottom - 1 - rendu) + "px");
  }

  /* ------------------------------------------------------ ouverture/fermeture */
  function closeAll(except) {
    items.forEach(function (it) {
      if (it !== except) {
        it.classList.remove("is-open");
        var link = openLinkOf(it);
        if (link) link.setAttribute("aria-expanded", "false");
      }
    });
  }

  function openItem(item) {
    closeAll(item);
    item.classList.add("is-open");
    positionPanel(item);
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
