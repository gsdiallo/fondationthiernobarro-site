/* Fiche membre : la carte entière est un lien vers son ancre, l'ancre ouvre la
   fenêtre modale. Sans JavaScript, le lien mène directement à la fiche imprimée
   en fin de page (dégradation propre).

   Défilement : à l'ouverture, le navigateur déplace la page pour amener l'élément
   focalisé (la fiche) dans la fenêtre. On le neutralise en gardant la page
   strictement à sa position : focus posé sans défilement, puis verrou doux
   pendant l'apparition de la fiche. */
(function () {
  'use strict';
  var dialogs = Array.prototype.slice.call(document.querySelectorAll('dialog.team-modal'));
  if (!dialogs.length || typeof HTMLDialogElement === 'undefined') return;

  var lockY = null;   // position de page à conserver pendant l'ouverture
  var lockUntil = 0;  // fin du verrou (ms)

  function garderPosition() {
    if (lockY === null) return;
    if (window.pageYOffset !== lockY) { window.scrollTo(window.pageXOffset, lockY); }
  }

  function verrouiller(d, duree) {
    lockY = window.pageYOffset;
    lockUntil = Date.now() + duree;
    if (d && typeof d.focus === 'function') {
      try { d.focus({ preventScroll: true }); } catch (err) { d.focus(); }
    }
    garderPosition();
  }

  function deverrouiller() {
    lockY = null;
    lockUntil = 0;
  }

  // Tout focus n'a pas de raison de déplacer la page tant que la fiche est ouverte.
  document.addEventListener('focusin', function (e) {
    if (!(e.target && e.target.closest && e.target.closest('dialog[open]'))) return;
    if (Date.now() > lockUntil) return;
    var y = lockY;
    requestAnimationFrame(function () {
      if (lockY !== null && window.pageYOffset !== y) { window.scrollTo(window.pageXOffset, y); }
    });
  }, true);

  // Filet de sécurité : window.scrollTo pendant le verrou retombe sur la position gardée.
  var scrollToOrig = window.scrollTo;
  window.scrollTo = function (x, y) {
    if (lockY !== null && Date.now() < lockUntil && (typeof x !== 'object')) {
      return scrollToOrig.call(window, x, lockY);
    }
    return scrollToOrig.apply(window, arguments);
  };

  function open(id, duree) {
    var d = document.getElementById(id);
    if (!d) return;
    verrouiller(d, duree || 0);
    var y = lockY;
    if (typeof d.showModal === 'function') { d.showModal(); }
    else { d.setAttribute('open', ''); }
    if (window.pageYOffset !== y) { window.scrollTo(window.pageXOffset, y); }
    document.body.classList.add('has-team-modal');
    // on relâche une fois l'apparition terminée
    window.setTimeout(deverrouiller, duree || 0);
  }

  function close(d) {
    if (typeof d.close === 'function') { d.close(); }
    else { d.removeAttribute('open'); }
    document.body.classList.remove('has-team-modal');
    deverrouiller();
  }

  dialogs.forEach(function (d) {
    var closer = d.querySelector('[data-modal-close]');
    if (closer) closer.addEventListener('click', function () { close(d); });
    // clic sur le fond (hors du contenu) ferme la fiche
    d.addEventListener('click', function (e) { if (e.target === d) close(d); });
    d.addEventListener('close', function () { document.body.classList.remove('has-team-modal'); deverrouiller(); });
  });

  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-member-open]');
    if (!link) return;
    var id = (link.getAttribute('href') || '').replace('#', '');
    if (!id || !document.getElementById(id)) return;
    e.preventDefault();
    e.stopPropagation();
    // durée de l'apparition (animation teamModalIn) + une marge
    open(id, 450);
  });

  // Atterrissage direct sur une ancre de fiche : l'adresse est volontaire, on l'ouvre.
  if (/^#membre-/.test(location.hash)) { open(location.hash.slice(1), 0); }
})();
