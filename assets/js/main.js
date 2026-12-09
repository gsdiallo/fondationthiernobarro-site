/* ==========================================================================
   Fondation Thierno Ahmad Barro — interactions du site
   Navigation mega-menu (inspiree du composant GoHUB), navigation mobile,
   reveler au defilement, accordeons, retour en haut, formulaire.
   ========================================================================== */
/* Mega-menu : le panneau est sorti du flux et aligné sur son lien d'en-tête,
   pour qu'il ne soit jamais comprimé par la colonne de la navigation. */
(function () {
  "use strict";
  var items = Array.prototype.slice.call(document.querySelectorAll("[data-has-panel]"));
  if (!items.length) return;

  function place(item) {
    var link = item.querySelector(".nav__link");
    var panel = item.querySelector(".nav__panel");
    if (!link || !panel) return;
    panel.style.position = "fixed";
    panel.style.zIndex = "90";
    panel.style.width = "";
    var w = panel.offsetWidth;
    var maxW = window.innerWidth - 40;
    if (w > maxW) { panel.style.width = maxW + "px"; w = maxW; }
    var rect = link.getBoundingClientRect();
    var host = item.closest(".menu-zone") || item.closest(".nav") || link;
    var hostRect = host.getBoundingClientRect();
    var left = (rect.left + rect.width / 2) - w / 2;
    left = Math.max(20, Math.min(left, window.innerWidth - w - 20));
    panel.style.left = left + "px";
    panel.style.top = (rect.bottom + 10) + "px";
    panel.style.transform = "none";
  }

  function clear(item) {
    var panel = item.querySelector(".nav__panel");
    if (panel) { panel.style.left = ""; panel.style.top = ""; }
  }

  function closeAll() {
    items.forEach(function (other) { other.classList.remove("is-open"); clear(other); });
  }

  items.forEach(function (item) {
    var link = item.querySelector(".nav__link");
    if (!link) return;
    link.addEventListener("mouseenter", function () { place(item); });
    link.addEventListener("focus", function () { place(item); });
    link.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        item.classList.add("is-open");
        place(item);
      }
    });
    item.addEventListener("mouseenter", function () { place(item); });
    item.addEventListener("mouseleave", function () {
      if (!item.contains(document.activeElement)) clear(item);
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-has-panel]")) closeAll();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeAll();
  });
  window.addEventListener("resize", function () {
    items.forEach(function (i) { if (i.classList.contains("is-open")) place(i); });
  });
})();

(function () {
  "use strict";

  var body = document.body;
  var header = document.querySelector("[data-header]");
  var items = Array.prototype.slice.call(document.querySelectorAll(".nav__item.has-panel"));
  var closeTimer = null;

  /* ------------------------------------------------ mega-menu desktop */
  function openItem(item) {
    window.clearTimeout(closeTimer);
    items.forEach(function (other) {
      if (other !== item) {
        other.classList.remove("is-open");
        var l = other.querySelector(".nav__link");
        if (l) l.setAttribute("aria-expanded", "false");
      }
    });
    item.classList.add("is-open");
    var link = item.querySelector(".nav__link");
    if (link) link.setAttribute("aria-expanded", "true");
    var current = item.querySelector('.nav__links a[data-match="1"]');
    if (current) current.classList.add("is-active");
  }

  function closeAll() {
    items.forEach(function (item) {
      item.classList.remove("is-open");
      var link = item.querySelector(".nav__link");
      if (link) link.setAttribute("aria-expanded", "false");
    });
  }

  function scheduleClose() {
    window.clearTimeout(closeTimer);
    closeTimer = window.setTimeout(closeAll, 180);
  }

  items.forEach(function (item) {
    item.addEventListener("mouseenter", function () { openItem(item); });
    item.addEventListener("mouseleave", scheduleClose);
    item.addEventListener("focusin", function () { openItem(item); });
    item.addEventListener("focusout", function (event) {
      if (!item.contains(event.relatedTarget)) scheduleClose();
    });
    item.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        closeAll();
        var link = item.querySelector(".nav__link");
        if (link) link.focus();
      }
    });
  });

  document.addEventListener("click", function (event) {
    if (!event.target.closest || !event.target.closest(".nav__item")) closeAll();
  });

  /* Sur les small screens, le premier clic ouvre le panneau. */
  var compact = window.matchMedia("(max-width: 1180px)");
  items.forEach(function (item) {
    var link = item.querySelector(".nav__link");
    if (!link) return;
    link.addEventListener("click", function (event) {
      if (compact.matches && event.detail !== 0) {
        event.preventDefault();
        if (item.classList.contains("is-open")) {
          window.location.href = link.getAttribute("href");
        } else {
          openItem(item);
        }
      }
    });
  });

  /* ------------------------------------------------ en-tete au defilement */
  var lastY = window.scrollY;
  function onScroll() {
    var y = window.scrollY;
    if (header) {
      header.classList.toggle("is-scrolled", y > 24);
      if (y > 420 && y > lastY + 4 && !body.classList.contains("menu-open")) {
        header.classList.add("is-hidden");
      } else if (y < lastY - 4 || y <= 420) {
        header.classList.remove("is-hidden");
      }
    }
    var top = document.querySelector("[data-to-top]");
    if (top) top.classList.toggle("is-visible", y > 700);
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ------------------------------------------------------- menu mobile */
  var toggle = document.querySelector("[data-menu-toggle]");
  var mobileNav = document.querySelector("[data-mobile-nav]");
  function setMenu(open) {
    body.classList.toggle("menu-open", open);
    if (toggle) {
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.setAttribute("aria-label", open ? "Fermer le menu" : "Ouvrir le menu");
    }
    if (header) header.classList.remove("is-hidden");
  }
  if (toggle) {
    toggle.addEventListener("click", function () {
      setMenu(!body.classList.contains("menu-open"));
    });
  }
  if (mobileNav) {
    mobileNav.addEventListener("click", function (event) {
      if (event.target.tagName === "A") setMenu(false);
    });
  }
  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      closeAll();
      setMenu(false);
    }
  });

  /* ------------------------------------------------- reveler au defilement */
  var revealItems = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.06 });
    revealItems.forEach(function (el, index) {
      el.style.transitionDelay = (Math.min(index % 4, 3) * 60) + "ms";
      io.observe(el);
    });
  } else {
    revealItems.forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* --------------------------------------------------------- accordeons */
  Array.prototype.forEach.call(document.querySelectorAll(".accordion"), function (group) {
    var openFirst = group.querySelector(".accordion__item.is-open");
    if (openFirst) {
      var panel0 = openFirst.querySelector(".accordion__panel");
      if (panel0) window.requestAnimationFrame(function () {
        panel0.style.height = panel0.scrollHeight + "px";
      });
    }
    group.addEventListener("click", function (event) {
      var trigger = event.target.closest(".accordion__trigger");
      if (!trigger) return;
      var item = trigger.parentElement;
      var panel = item.querySelector(".accordion__panel");
      var isOpen = item.classList.contains("is-open");
      Array.prototype.forEach.call(group.querySelectorAll(".accordion__item"), function (other) {
        other.classList.remove("is-open");
        var btn = other.querySelector(".accordion__trigger");
        var p = other.querySelector(".accordion__panel");
        if (btn) btn.setAttribute("aria-expanded", "false");
        if (p) p.style.height = "0px";
      });
      if (!isOpen) {
        item.classList.add("is-open");
        trigger.setAttribute("aria-expanded", "true");
        if (panel) panel.style.height = panel.scrollHeight + "px";
      }
    });
  });

  /* ------------------------------------------------------- retour en haut */
  var toTop = document.querySelector("[data-to-top]");
  if (toTop) {
    toTop.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* ----------------------------------------------------- annee du footer */
  Array.prototype.forEach.call(document.querySelectorAll("[data-year]"), function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* --------------------------------------- marquer le lien courant du menu */
  var path = window.location.pathname.split("/").pop() || "index.html";
  Array.prototype.forEach.call(document.querySelectorAll(".nav__links a"), function (a) {
    var href = (a.getAttribute("href") || "").split("#")[0];
    if (href && href === path) a.setAttribute("data-match", "1");
  });

  /* --------------------------------------------------- formulaire contact */
  var form = document.querySelector("[data-contact-form]");
  if (form) {
    form.addEventListener("submit", function (event) {
      /* Sans serveur : on ouvre le client de messagerie du visiteur. */
      var note = form.querySelector("[data-form-note]");
      if (note) {
        note.hidden = false;
        note.textContent = "Merci. Votre logiciel de messagerie va s'ouvrir avec le message prêt à être envoyé. "
          + "Si rien ne s'ouvre, écrivez-nous à contact@fondationthiernobarro.org.";
      }
      if (event.defaultPrevented) return;
      try {
        var data = new FormData(form);
        var lines = [];
        data.forEach(function (value, key) {
          lines.push(key + ": " + value);
        });
        var subject = "Contact site — " + (data.get("objet") || "Demande");
        var mailto = "mailto:contact@fondationthiernobarro.org?subject="
          + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
        event.preventDefault();
        window.location.href = mailto;
      } catch (error) { /* on laisse le navigateur gerer */ }
    });
  }
})();
