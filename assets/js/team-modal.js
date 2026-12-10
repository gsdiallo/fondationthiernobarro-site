/* Fiche membre : la carte entière est un lien vers son ancre, l'ancre ouvre la
   fenêtre modale. Sans JavaScript, le lien mène directement à la fiche imprimée
   en fin de page (dégradation propre). */
(function () {
  'use strict';
  var dialogs = Array.prototype.slice.call(document.querySelectorAll('dialog.team-modal'));
  if (!dialogs.length || typeof HTMLDialogElement === 'undefined') return;

  function open(id) {
    var d = document.getElementById(id);
    if (!d) return;
    if (typeof d.showModal === 'function') { d.showModal(); }
    else { d.setAttribute('open', ''); }
    document.body.classList.add('has-team-modal');
  }

  function close(d) {
    if (typeof d.close === 'function') { d.close(); }
    else { d.removeAttribute('open'); }
    document.body.classList.remove('has-team-modal');
  }

  dialogs.forEach(function (d) {
    var closer = d.querySelector('[data-modal-close]');
    if (closer) closer.addEventListener('click', function () { close(d); });
    // clic sur le fond (hors du contenu) ferme la fiche
    d.addEventListener('click', function (e) { if (e.target === d) close(d); });
    d.addEventListener('close', function () { document.body.classList.remove('has-team-modal'); });
  });

  document.addEventListener('click', function (e) {
    var link = e.target.closest('[data-member-open]');
    if (!link) return;
    var id = (link.getAttribute('href') || '').replace('#', '');
    if (!id || !document.getElementById(id)) return;
    e.preventDefault();
    open(id);
  });

  // Atterrissage direct sur une ancre de fiche
  if (/^#membre-/.test(location.hash)) { open(location.hash.slice(1)); }
})();
