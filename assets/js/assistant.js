/* ==========================================================================
   Assistante virtuelle de la Fondation — logique clonée du composant GoHUB
   · lanceur discret, apparition 6 s après le chargement de la page
   · ouverture au clic (ou touche Entrée), fermeture, mémorisation du choix
   · réponses guidées par mots-clés sur le contenu réel du site
   · aucune donnée n'est collectée ; tout se passe dans le navigateur
   ========================================================================== */
(function () {
  "use strict";

  var root = document.querySelector('[data-assistant]');
  if (!root) return;

  var DELAY = parseInt(root.getAttribute("data-delay") || "6000", 10);
  var launcher = root.querySelector('[data-gh-launcher]');
  var panel = root.querySelector('[data-gh-panel]');
  var body = root.querySelector('[data-gh-body]');
  var form = root.querySelector('[data-gh-form]');
  var input = root.querySelector('[data-gh-input]');
  var chips = root.querySelector('[data-gh-chips]');
  var figure = root.querySelector('[data-gh-figure]');
  var store = "ftab.assistant";
  var greeted = false;
  var timer = null;

  /* ---------------------------------------------------------------- état */
  function readState() {
    try { return window.localStorage.getItem(store) || ""; } catch (e) { return ""; }
  }
  function writeState(v) {
    try { window.localStorage.setItem(store, v); } catch (e) {}
  }

  /* ----------------------------------------------------------- messages */
  function addMessage(text, who) {
    var el = document.createElement("div");
    el.className = "gh-msg gh-msg--" + (who || "bot");
    el.innerHTML = text;
    body.appendChild(el);
    body.scrollTop = body.scrollHeight;
    return el;
  }

  function typing() {
    var el = document.createElement("div");
    el.className = "gh-msg gh-msg--bot gh-msg--typing";
    el.innerHTML = "<span></span><span></span><span></span>";
    body.appendChild(el);
    body.scrollTop = body.scrollHeight;
    return el;
  }

  function setFigure(state) {
    if (!figure) return;
    var src = figure.getAttribute("data-" + state) || figure.getAttribute("data-stand");
    if (src && figure.getAttribute("src") !== src) figure.setAttribute("src", src);
  }

  /* ------------------------------------------------- fonds de connaissance */
  var KB = [
    {
      k: ["don", "donner", "dons", "soutenir", "soutien", "contribution", "contribuer", "virement", "mobile", "wave", "orange money"],
      a: 'Pour soutenir la Fondation, la page <a href="agir.html#don">Agir</a> présente les moyens de contribuer, puis nos coordonnées pour convenir du canal et du reçu. Vous pouvez aussi écrire à <a href="mailto:contact@fondationthiernobarro.org">contact@fondationthiernobarro.org</a>.'
    },
    {
      k: ["programme", "programmes", "projet", "defi", "fite", "genre", "nutrition", "sante", "formation", "apprenti", "apprentissage", "daara"],
      a: 'Nous menons quatre programmes : <a href="programmes.html#defi">Projet D.E.F.I.</a> (daara d\'excellence), <a href="programmes.html#fite">D.E.F.I. FITE</a> (formation et insertion), <a href="programmes.html#genre">D.E.F.I. Genre</a> (femmes et filles) et <a href="programmes.html#nutrition">sécurité alimentaire</a>. La santé relève du volet <a href="programmes.html#sante">santé et hygiène</a>.'
    },
    {
      k: ["parrain", "parrainage", "parraine", "apprenant"],
      a: 'Le parrainage accompagne un jeune vers un métier : formation, suivi et un référent. La démarche est détaillée sur <a href="agir.html#parrainage">Parrainer un apprenant</a>.'
    },
    {
      k: ["benevole", "benevolat", "volontaire", "temps", "expertise"],
      a: 'Vous pouvez donner du temps et de l\'expertise : logistique, communication, suivi de programme, formation. Voir <a href="agir.html#benevolat">Bénévolat</a>.'
    },
    {
      k: ["mecene", "mecenat", "entreprise", "convention", "partenariat", "cofinancement", "financer"],
      a: 'Le mécénat d\'entreprise et les partenariats institutionnels sont décrits sur <a href="agir.html#partenaires">Mécénat d\'entreprise</a>, avec une convention claire et un compte rendu de l\'usage des ressources.'
    },
    {
      k: ["aucune", "traçabilite", "transparence", "compte", "rapport", "evaluer", "evaluation", "impact", "preuve"],
      a: 'Notre méthode : une mesure avant tout, la traçabilité et une évaluation honnête. Nous ne promettons pas de chiffres que nous ne pouvons pas établir — voir <a href="impact.html">Impact</a> et <a href="impact.html#transparence">Transparence</a>.'
    },
    {
      k: ["ou", "adresse", "siege", "mbour", "contacter", "contact", "telephone", "mail", "email", "courriel", "horaire"],
      a: 'Siège : Mbour, Sénégal. Courriel : <a href="mailto:contact@fondationthiernobarro.org">contact@fondationthiernobarro.org</a>. Téléphone : <a href="tel:+221338254813">+221 33 825 48 13</a>. Le formulaire est sur <a href="contact.html#formulaire">Contact</a>.'
    },
    {
      k: ["gouvernance", "conseil", "president", "bureau", "comite", "gouverneur", "direction"],
      a: 'La gouvernance associe un conseil d\'administration, un bureau exécutif et des comités (programmes, finances, éthique). Voir <a href="a-propos.html#gouvernance">Gouvernance</a>.'
    },
    {
      k: ["equipe", "personnel", "staff", "qui travaille"],
      a: 'L\'équipe réunit les visages du terrain et la direction. Voir <a href="a-propos.html#equipe">Notre équipe</a>.'
    },
    {
      k: ["histoire", "1894", "barro", "fondateur", "fondation", "qui", "statut", "utilite"],
      a: 'La Fondation Thierno Ahmad Barro prolonge une œuvre éducative familiale née en 1894, reconnue d\'utilité publique en 2014. Voir <a href="a-propos.html#histoire">Notre histoire</a> et <a href="a-propos.html">Qui sommes-nous</a>.'
    },
    {
      k: ["actualite", "activite", "nouvelle", "communique", "communiquer", "relance"],
      a: 'Le communiqué de relance et les étapes du plan sont sur <a href="actualites.html">Actualités</a>.'
    },
    {
      k: ["2027", "feuille", "route", "strategie", "plan", "priorite"],
      a: 'La feuille de route 2027 tient à cinq principes publics : diagnostiquer avant de reconstruire, peu de programmes bien exécutés, la transparence dès le premier jour, des décisions collégiales écrites, prouver avant de demander. Voir <a href="actualites.html">Actualités</a>.'
    },
    {
      k: ["image", "photo", "consentement", "ethique", "confidentialite", "donnees", "rgpd", "mineur", "enfant"],
      a: 'Nous demandons un consentement pour chaque portrait et nous ne publions pas d\'identité de personne vulnérable sans accord. Voir <a href="mentions-legales.html">Mentions légales</a>.'
    },
    {
      k: ["merci", "bonjour", "salut", "assalam", "salam", "hello", "bonsoir"],
      a: "Bonjour et bienvenue. Je peux vous orienter sur les programmes, la façon de soutenir, la transparence, la gouvernance ou le contact."
    }
  ];

  var STOP = "a au aux avec ce ces cet cette de des du en et eux il ils je la le les leur lui ma mais me mes moi mon ne nos notre nous on ou par pas pour qu que qui sa se ses son sur ta te tes toi ton tu un une vos votre vous y d l c j n s t".split(" ");

  function tokens(text) {
    return String(text || "")
      .toLowerCase()
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
      .replace(/[^a-z0-9\s]/g, " ")
      .split(/\s+/)
      .filter(function (w) { return w.length > 2 && STOP.indexOf(w) === -1; });
  }

  function answerTo(question) {
    var words = tokens(question);
    if (!words.length) return null;
    var best = null, bestScore = 0;
    KB.forEach(function (entry) {
      var score = 0;
      words.forEach(function (w) {
        entry.k.forEach(function (kw) {
          if (w === kw) score += 3;
          else if (w.length > 4 && kw.length > 4 && (w.indexOf(kw) === 0 || kw.indexOf(w) === 0)) score += 1;
        });
      });
      if (score > bestScore) { bestScore = score; best = entry; }
    });
    return bestScore >= 2 ? best.a : null;
  }

  var FALLBACK = 'Je ne suis sûre de rien sur ce point. Écrivez directement à <a href="mailto:contact@fondationthiernobarro.org">contact@fondationthiernobarro.org</a> ou utilisez le <a href="contact.html#formulaire">formulaire de contact</a> : une personne vous répondra.';

  /* ------------------------------------------------------------- actions */
  function say(question) {
    addMessage(question, "user");
    setFigure("read");
    var t = typing();
    window.setTimeout(function () {
      if (t.parentNode) t.parentNode.removeChild(t);
      addMessage(answerTo(question) || FALLBACK, "bot");
      setFigure("stand");
    }, 620);
  }

  function greet() {
    if (greeted) return;
    greeted = true;
    addMessage("Bonjour, je suis l'assistante virtuelle de la Fondation Thierno Ahmad Barro.", "bot");
    window.setTimeout(function () {
      addMessage("Je suis là pour vous guider : nos programmes, la façon de soutenir la Fondation, notre méthode d'impact, la gouvernance et le contact. Je peux aussi vous orienter vers la bonne page.", "bot");
    }, 380);
  }

  function open() {
    if (panel.classList.contains("is-open")) return;
    panel.hidden = false;
    panel.setAttribute("aria-hidden", "false");
    launcher.setAttribute("aria-expanded", "true");
    document.body.classList.add("gh-open");
    greet();
    window.requestAnimationFrame(function () { panel.classList.add("is-open"); });
    window.setTimeout(function () { if (input) input.focus(); }, 260);
    setFigure("stand");
    writeState("open");
  }

  function close() {
    panel.classList.remove("is-open");
    panel.setAttribute("aria-hidden", "true");
    launcher.setAttribute("aria-expanded", "false");
    document.body.classList.remove("gh-open");
    window.setTimeout(function () { if (!panel.classList.contains("is-open")) panel.hidden = true; }, 320);
    writeState("closed");
    launcher.focus({ preventScroll: true });
  }

  launcher.addEventListener("click", function (e) {
    if (dragged) { e.preventDefault(); return; }
    open();
  });
  panel.querySelector(".gh-chat__close").addEventListener("click", close);
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && panel.classList.contains("is-open")) close();
  });

  if (chips) {
    chips.addEventListener("click", function (e) {
      var chip = e.target.closest('[data-q]');
      if (!chip) return;
      say(chip.getAttribute("data-q"));
      chips.classList.add("is-used");
    });
  }

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var q = (input.value || "").trim();
      if (!q) return;
      input.value = "";
      say(q);
    });
  }

  /* ------------------------------------------------------ glisser-déposer */
  var POS_KEY = "ftab.assistant.pos";
  var drag = null;
  var dragged = false;

  function clamp(v, min, max) { return Math.min(Math.max(v, min), max); }

  function placeLauncher(x, y) {
    launcher.style.left = clamp(x, 6, window.innerWidth - launcher.offsetWidth - 6) + "px";
    launcher.style.top = clamp(y, 6, window.innerHeight - launcher.offsetHeight - 6) + "px";
    launcher.style.right = "auto";
    launcher.style.bottom = "auto";
  }

  function savePos() {
    var r = launcher.getBoundingClientRect();
    try { window.localStorage.setItem(POS_KEY, JSON.stringify({ x: r.left, y: r.top, w: window.innerWidth, h: window.innerHeight })); } catch (e) {}
  }

  function restorePos() {
    var raw;
    try { raw = window.localStorage.getItem(POS_KEY); } catch (e) { raw = null; }
    if (!raw) return;
    try {
      var p = JSON.parse(raw);
      // garde la position relative à la fenêtre (si la taille a changé)
      var x = p.x + (window.innerWidth - p.w) * 0;
      var y = p.y;
      if (window.innerWidth < 861) x = Math.min(p.x, window.innerWidth - launcher.offsetWidth - 6);
      placeLauncher(x, y);
    } catch (e) {}
  }

  launcher.style.touchAction = "none";

  launcher.addEventListener("pointerdown", function (e) {
    if (e.button !== undefined && e.button !== 0) return;
    var r = launcher.getBoundingClientRect();
    drag = {
      id: e.pointerId,
      dx: e.clientX - r.left,
      dy: e.clientY - r.top,
      x0: e.clientX,
      y0: e.clientY,
      moved: false
    };
    dragged = false;
    try { launcher.setPointerCapture(e.pointerId); } catch (err) {}
  });

  launcher.addEventListener("pointermove", function (e) {
    if (!drag || e.pointerId !== drag.id) return;
    var dist = Math.abs(e.clientX - drag.x0) + Math.abs(e.clientY - drag.y0);
    if (!drag.moved && dist < 6) return;
    drag.moved = true;
    dragged = true;
    launcher.classList.add("is-dragging");
    document.body.classList.add("gh-dragging");
    placeLauncher(e.clientX - drag.dx, e.clientY - drag.dy);
    e.preventDefault();
  });

  function endDrag(e) {
    if (!drag || (e && e.pointerId !== drag.id)) return;
    var moved = drag.moved;
    drag = null;
    launcher.classList.remove("is-dragging");
    document.body.classList.remove("gh-dragging");
    if (moved) {
      savePos();
      // le relâchement ne déclenche pas l'ouverture
      window.setTimeout(function () { dragged = false; }, 60);
    }
  }
  launcher.addEventListener("pointerup", endDrag);
  launcher.addEventListener("pointercancel", endDrag);

  window.addEventListener("resize", function () {
    if (launcher.style.left) {
      var r = launcher.getBoundingClientRect();
      placeLauncher(r.left, r.top);
    }
  });

  restorePos();

  /* ------------------------------------------------------- apparition 6 s */
  function reveal() {
    launcher.classList.add("is-in");
    launcher.removeAttribute("aria-hidden");
  }

  function schedule() {
    var state = readState();
    if (state === "closed") return; // déjà fermé lors d'une visite précédente
    window.clearTimeout(timer);
    timer = window.setTimeout(function () {
      reveal();
      if (state === "open") open();
    }, DELAY);
  }

  if (document.readyState === "complete") schedule();
  else window.addEventListener("load", schedule);
})();
