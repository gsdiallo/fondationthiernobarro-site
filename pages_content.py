ASSET_V = '5.19'
# -*- coding: utf-8 -*-
"""Contenu des pages du site Fondation Thierno Ahmad Barro.

Importé par build_pages.py : réutilise page(), icon() et les constantes définies là-bas.
Aucun montant : seulement les éléments publiables de la feuille de route de relance.
"""


# ---------------------------------------------------------------- composants
def eyebrow(txt, light=False):
    return '<span class="eyebrow%s">%s</span>' % (" eyebrow--light" if light else "", txt)


def page_hero(kicker, title, lede, img, crumbs=None):
    crumb_html = ""
    if crumbs:
        parts = []
        for label, href in crumbs:
            parts.append('<a href="%s">%s</a>' % (href, label) if href else "<span>%s</span>" % label)
        crumb_html = ('<nav class="breadcrumb" aria-label="Fil d Ariane">%s</nav>'
                      % '<span aria-hidden="true">/</span>'.join(parts))
    return """
<section class="page-hero">
  <img class="page-hero__bg" src="assets/img/photos/%(img)s" alt="" fetchpriority="high">
  <div class="shell page-hero__inner">
    <div>
      %(crumbs)s
      <span class="eyebrow eyebrow--light">%(kicker)s</span>
      <h1>%(title)s</h1>
    </div>
    <p class="page-hero__lede">%(lede)s</p>
  </div>
</section>
""" % {"img": img, "crumbs": crumb_html, "kicker": kicker, "title": title, "lede": lede}


def section_head(kicker, title, text=""):
    t = '<p class="section-head__text">%s</p>' % text if text else ""
    return '<div class="section-head reveal">%s<h2>%s</h2>%s</div>' % (
        eyebrow(kicker) if kicker else "", title, t)


def cards(items, cols=None):
    if not cols:
        cols = 3 if len(items) % 3 == 0 else (4 if len(items) % 4 == 0 else 2)
    out = '<div class="grid grid--%d cards">' % cols
    for ic, title, text in items:
        out += ('<article class="svc-card reveal"><span class="svc-card__icon">%s</span>'
                '<h3>%s</h3><p>%s</p></article>') % (icon(ic), title, text)
    return out + "</div>"


def photos(names, cols=3):
    out = '<div class="gallery grid grid--%d">' % cols
    for name, alt in names:
        out += ('<figure class="gallery__item reveal"><img src="assets/img/photos/%s" alt="%s" loading="lazy">'
                '</figure>') % (name, alt)
    return out + "</div>"


def checklist(items):
    return '<ul class="check-list">%s</ul>' % "".join(
        '<li>%s %s</li>' % (icon("check", "icon icon-check"), i) for i in items)


def timeline(items):
    return '<div class="timeline">%s</div>' % "".join(
        '<div class="timeline__item reveal"><strong>%s</strong><span>%s</span></div>' % (k, v) for k, v in items)


def numlist(items):
    return '<ul class="num-list">%s</ul>' % "".join(
        '<li class="num-item reveal"><span class="num-item__index">%02d</span>'
        '<div><span class="num-item__title">%s</span><p>%s</p></div></li>' % (i, t, d)
        for i, (t, d) in enumerate(items, 1))


def doc_cards(items):
    """Liste de documents : type, etat, titre, description."""
    out = '<div class="doc-list">'
    for kind, state, title, text in items:
        out += ('<article class="doc-card reveal">'
                '<div class="doc-card__ref"><span class="doc-card__kind">%s</span>'
                '<span class="doc-card__state">%s</span></div>'
                '<div><h3>%s</h3><p>%s</p></div>'
                '<span class="doc-card__action">Sur demande</span>'
                '</article>') % (kind, state, title, text)
    return out + "</div>"

def accordion(items, prefix):
    out = '<div class="accordion">'
    for i, (q, a) in enumerate(items):
        open_cls = " is-open" if i == 0 else ""
        out += ('<div class="accordion__item%s"><button class="accordion__trigger" type="button" '
                'aria-expanded="%s" aria-controls="%s-%d"><span>%s</span>%s</button>'
                '<div class="accordion__panel" id="%s-%d"><div class="accordion__panel-inner"><p>%s</p></div></div></div>'
                % (open_cls, "true" if i == 0 else "false", prefix, i, q, icon("chevron-down", "chev"),
                   prefix, i, a))
    return out + "</div>"


def cta_band(title, text, primary, primary_href, secondary=None, secondary_href=None):
    sec = ('<a class="btn btn--outline-light" href="%s">%s</a>' % (secondary_href, secondary)) if secondary else ""
    return """
<section class="section section--tight">
  <div class="shell">
    <div class="cta-band">
      <div class="cta-band__inner">
        <div class="reveal"><h2>%(title)s</h2><p>%(text)s</p></div>
        <div class="cta-band__actions reveal">
          <a class="btn btn--ochre" href="%(ph)s">%(p)s %(arrow)s</a>%(sec)s
        </div>
      </div>
    </div>
  </div>
</section>
""" % {"title": title, "text": text, "p": primary, "ph": primary_href,
       "sec": sec, "arrow": icon("arrow")}


STATS = [
    ("1894", "Depuis", "Une œuvre éducative portée par la famille Barro à Mbour."),
    ("2014", "Utilité publique", "Décret n° 721-2014 du 6 juin 2014 ; accord de siège avec l'État depuis 2021."),
    ("4", "Domaines", "Éducation, santé, sécurité alimentaire, assistance humanitaire."),
    ("2027", "Horizon", "Une feuille de route de relance sur douze mois."),
]

DOMAINES = [
    ("book", "Éducation et formation",
     "Offrir une éducation de qualité et de la formation professionnelle aux enfants et aux jeunes qui en sont privés.",
     "programmes.html#education"),
    ("heart-pulse", "Santé et hygiène",
     "Favoriser l'accès aux soins, l'hygiène et l'information sanitaire des communautés et des daaras.",
     "programmes.html#sante"),
    ("wheat", "Sécurité alimentaire",
     "Contribuer à l'alimentation et à la nutrition des apprenants et des familles vulnérables.",
     "programmes.html#nutrition"),
    ("hand-heart", "Assistance humanitaire",
     "Soutenir les personnes les plus exposées : orphelins, personnes à mobilité réduite, veuves.",
     "programmes.html#humanitaire"),
]

PILLIERS = [
    ("01", "Diagnostiquer avant de reconstruire",
     "Établir une feuille de route claire avant d'agir : ce que nous faisons, auprès de qui, avec quelles forces."),
    ("02", "Peu de programmes, bien exécutés",
     "Concentrer les moyens sur un nombre limité de programmes, suivis et évalués."),
    ("03", "Transparence dès le premier jour",
     "Des dépenses documentées, vérifiables, et une redevabilité assumée envers bénéficiaires, partenaires et donateurs."),
    ("04", "Décisions collégiales écrites",
     "Des organes de gouvernance qui se réunissent et décident, avec des procès-verbaux."),
    ("05", "Prouver avant de demander",
     "Construire des résultats démontrables avant de mobiliser des financements."),
]

PARTENAIRES = [
    ("ministeres.png", "Ministère de l'Éducation nationale"),
    ("msas.png", "Ministère de la Santé et de l'Action sociale"),
    ("mssocial.png", "Ministère de la Famille et des Solidarités"),
    ("enda.png", "Enda Graf Sahel"),
    ("partenaire-institution.png", "Partenaire institutionnel"),
    ("partenaire-ong.png", "Organisation partenaire"),
]


def logos_block():
    return "".join(
        '<figure class="logo-cell"><img src="assets/img/partenaires/%s" alt="%s" loading="lazy">'
        "</figure>" % (f, a) for f, a in PARTENAIRES)


# ------------------------------------------------------------------- ACCUEIL
def render_home():
    domaines = "".join(
        '<a class="domain card--link reveal" href="%s"><span class="domain__icon">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="link-arrow">En savoir plus %s</span></a>'
        % (href, icon(ic), title, text, icon("arrow"))
        for ic, title, text, href in DOMAINES)
    stats = "".join(
        '<div class="stat reveal"><span class="stat__value">%s</span><span class="stat__label">%s</span>'
        '<span class="stat__text">%s</span></div>' % (v, l, t) for v, l, t in STATS)
    domaines = "".join(
        '<a class="domain card--link reveal" href="%s"><span class="domain__icon">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="link-arrow">En savoir plus %s</span></a>'
        % (href, icon(ic), title, text, icon("arrow"))
        for ic, title, text, href in DOMAINES)
    pilliers = "".join(
        '<li class="num-item reveal"><span class="num-item__index">%s</span>'
        '<div><h3 class="num-item__title">%s</h3><p>%s</p></div></li>' % (n, t, d)
        for n, t, d in PILLIERS)

    body = """
<section class="hero hero--full">
  <img class="hero__bg" src="assets/img/photos/home-hero-main.jpg" alt="" fetchpriority="high">
  <div class="shell hero__inner">
    <span class="eyebrow eyebrow--light">%(kicker)s</span>
    <p class="hero__motto">À l'honneur de la nation</p>
    <h1>Le soutien au D.E.F.I. <em>d'une éducation de qualité</em> pour tous nos enfants.</h1>
    <p class="hero__lede">Contribuer à l'amélioration des conditions de vie des couches défavorisées,
      à travers des actions humanitaires et des projets d'autonomisation.</p>
    <div class="hero__actions">
      <a class="btn btn--ochre" href="agir.html">Soutenir la Fondation %(arrow)s</a>
      <a class="btn btn--outline-light" href="programmes.html">Découvrir nos programmes</a>
    </div>
    <ul class="hero__facts">
      <li><svg class="icon icon-star" aria-hidden="true" focusable="false"><use href="#i-star"></use></svg> Reconnue d'utilité publique (décret de 2014)</li>
      <li><svg class="icon icon-medal" aria-hidden="true" focusable="false"><use href="#i-medal"></use></svg> Accord de siège avec l'État du Sénégal (2021)</li>
      <li><svg class="icon icon-feather" aria-hidden="true" focusable="false"><use href="#i-feather"></use></svg> Une œuvre familiale depuis 1894</li>
    </ul>
  </div>
  <span class="hero__scroll" aria-hidden="true">Défiler</span>
</section>

<section class="section section--tight">
  <div class="shell"><div class="stats">%(stats)s</div></div>
</section>

<section class="section">
  <div class="shell manifesto">
    <div class="manifesto__aside reveal">
      %(eyebrow_mission)s
      <h2>Notre mission,<br>notre raison d'être.</h2>
      <a class="btn btn--outline btn--sm" href="a-propos.html">Qui sommes-nous %(arrow)s</a>
    </div>
    <div class="manifesto__body reveal">
      <p class="lead">La Fondation Thierno Ahmad Barro a pour mission de lutter contre l'ignorance et la pauvreté,
        en agissant prioritairement sur les facteurs qui fragilisent les environnements socioéconomiques
        des populations les plus démunies.</p>
      <p>Nous intervenons sans distinction de genre, d'âge, d'ethnie, de région ni de religion, en milieu rural
        comme en milieu urbain, au Sénégal et à l'international. Chaque action est pensée pour agir sur les causes
        et non seulement sur les conséquences.</p>
      <div class="callout">
        <p><strong>Nos bénéficiaires.</strong> Les personnes démunies, avec une attention particulière portée
          aux orphelins, aux personnes à mobilité réduite, aux veuves et aux enfants des daaras.</p>
      </div>
      <ul class="check-list">
        <li>%(check)s L'éducation, première condition de toute autonomie</li>
        <li>%(check)s La formation professionnelle, pour transformer une volonté en métier</li>
        <li>%(check)s L'accès aux soins et à l'hygiène, au cœur des daaras</li>
        <li>%(check)s La dignité : lutter contre la mendicité sous toutes ses formes</li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    %(head_domaines)s
    <div class="grid grid--4 domains">%(domaines)s</div>
  </div>
</section>

<section class="section">
  <div class="shell">
    %(head_prog)s
    <div class="program-grid">
      <article class="program program--large reveal">
        <img src="assets/img/photos/projet-madarsa-1-copy.jpg" alt="Projection du futur daara moderne du projet D.E.F.I.">
        <div class="program__body">
          <span class="tag">Programme phare</span>
          <h3>Projet D.E.F.I.</h3>
          <p>Daara d'excellence et de formation pour l'insertion : un cadre moderne pour apprendre,
            se qualifier et construire un avenir, en gardant l'esprit des daaras.</p>
          <a class="link-arrow" href="programmes.html#defi">Découvrir le projet %(arrow)s</a>
        </div>
      </article>
      <article class="program reveal">
        <figure class="program__figure"><img src="assets/img/photos/projet-jeunes-formation-professionnelle-benin.jpg" alt="Jeunes en formation professionnelle" loading="lazy"></figure>
        <div class="program__body">
          <span class="tag">Insertion</span>
          <h3>D.E.F.I. FITE</h3>
          <p>Un dispositif de formation technique et d'insertion des jeunes porté avec nos partenaires.</p>
          <a class="link-arrow" href="programmes.html#fite">En savoir plus %(arrow)s</a>
        </div>
      </article>
      <article class="program reveal">
        <figure class="program__figure"><img src="assets/img/photos/projet-defitfemme.jpg" alt="Femmes réunies lors d'une activité de la Fondation" loading="lazy"></figure>
        <div class="program__body">
          <span class="tag">Autonomisation</span>
          <h3>D.E.F.I. Genre</h3>
          <p>Accompagner les filles et les femmes vers la formation, l'activité et l'indépendance.</p>
          <a class="link-arrow" href="programmes.html#genre">En savoir plus %(arrow)s</a>
        </div>
      </article>
      <article class="program reveal">
        <figure class="program__figure"><img src="assets/img/photos/projet-agriculture-is-our-backbone.jpg" alt="Maraîchers récoltant des légumes" loading="lazy"></figure>
        <div class="program__body">
          <span class="tag">Sécurité alimentaire</span>
          <h3>Sécurité alimentaire</h3>
          <p>Alimentation, nutrition et appui aux familles pour sécuriser le quotidien.</p>
          <a class="link-arrow" href="programmes.html#nutrition">En savoir plus %(arrow)s</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="image-band">
  <img src="assets/img/photos/home-hero-humanitaire.jpg" alt="">
  <div class="shell image-band__inner">
    <p class="image-band__quote">Chaque programme publié est mesuré, documenté et expliqué
      à ceux qui le rendent possible.</p>
  </div>
</section>

<section class="section">
  <div class="shell split">
    <div class="split__media reveal">
      <img src="assets/img/photos/gal-formation-plomberie-3.jpg" alt="Apprenant en formation plomberie">
      <span class="split__caption">Apprendre un métier, reprendre la main</span>
    </div>
    <div class="split__body reveal">
      %(eyebrow_relance)s
      <h2>Une feuille de route pour 2027</h2>
      <p>La Fondation engage une relance : retrouver une légitimité institutionnelle, reconstruire une capacité
        opérationnelle, produire et démontrer des résultats, et sécuriser une durabilité.</p>
      <ul class="num-list">%(pilliers)s</ul>
      <a class="btn btn--ochre" href="actualites.html">Lire le communiqué %(arrow)s</a>
    </div>
  </div>
</section>

<section class="section section--sand">
  <div class="shell">
    %(head_part)s
    <div class="logo-grid">%(logos)s</div>
    <p class="center-note">Partenariats institutionnels : les logos sont affichés à titre de reconnaissance,
      sans co-branding commercial.</p>
  </div>
</section>

<section class="section section--tight">
  <div class="shell">
    <div class="cta-band">
      <div class="cta-band__inner">
        <div class="reveal">
          %(eyebrow_cta)s
          <h2>L'éducation ouvre tout le reste.</h2>
          <p>Aider la Fondation, c'est soutenir une éducation de qualité pour tous. Chaque geste contribue
            à un programme identifié, suivi et documenté.</p>
        </div>
        <div class="cta-band__actions reveal">
      <a class="btn btn--ochre" href="agir.html#don">Faire un don %(arrow)s</a>
      <a class="btn btn--outline-light" href="agir.html#parrainage">Parrainer un apprenant</a>
        </div>
      </div>
    </div>
  </div>
</section>
""" % {
        "kicker": "Fondation Thierno Ahmad Barro — Mbour, Sénégal",
        "arrow": icon("arrow"),
        "check": icon("check", "icon icon-check"),
        "stats": stats,
        "eyebrow_mission": eyebrow("Notre mission"),
        "head_domaines": section_head(
            "Nos domaines", "Quatre domaines, une même conviction.",
            "Agir sur les causes de l'ignorance et de la pauvreté : éducation, santé, alimentation, assistance."),
        "domaines": domaines,
        "head_prog": section_head(
            "Programmes", "Des projets concrets, des trajectoires réelles.",
            "Chaque programme est conçu avec ses bénéficiaires, ses partenaires et un dispositif de suivi."),
        "eyebrow_relance": eyebrow("Relance 2027"),
        "pilliers": pilliers,
        "head_part": section_head(
            "Partenaires", "Ils nous font confiance.",
            "Ministères, collectivités, agences et organisations de la société civile."),
        "logos": logos_block(),
        "eyebrow_cta": eyebrow("Soutenir", True),
    }
    return page(
        "index.html",
        "Fondation Thierno Ahmad Barro — Éducation, santé, dignité",
        "La Fondation Thierno Ahmad Barro, reconnue d'utilité publique et liée à l'État du Sénégal par un accord de "
        "siège, agit depuis Mbour pour l'éducation, la santé et la dignité des populations les plus démunies.",
        body,
    )


# ------------------------------------------------------------------ À PROPOS
# Équipe par niveaux (feuille de route) — un seul poste nominatif : le Président.
# ("key", "Nom", "Fonction", "Mission") ; key=None ⇒ emplacement réservé.
# Équipe par niveaux (feuille de route) — un seul poste nominatif : le Président.
# (key, Nom, Fonction, Mission) ; key=None ⇒ emplacement réservé.
# Fiche (dialog) : titre, mission longue, périmètre (liste), rattachement, état.
EQUIPE_NIVEAUX = [
    ("Conseil d'administration",
     "Les administrateurs bénévoles, nommés pour trois ans renouvelables une fois, "
     "délibèrent au moins une fois par trimestre et par procès-verbaux.",
     [("ibnou", "Ibou Omar Barro", "Président", "Gouvernance et relations institutionnelles",
       "Le président préside le conseil d'administration et le bureau. Il représente la Fondation "
       "auprès des institutions, des partenaires et des donateurs, et veille à la cohérence "
       "d'ensemble de la relance entre les deux rives.",
       ["Gouvernance", "Relations institutionnelles", "Représentation auprès des partenaires"],
       "Conseil d'administration", "Mandat en cours")]),
    ("Administration",
     "Le président, le vice-président, le secrétaire général, le trésorier et l'administrateur "
     "général exécutent les décisions du conseil et assurent la coordination courante.",
     [(None, "Vice-président", None, "Remplace le président et préside en son absence",
       "Suppléance du président, coordination de l'ordre du jour et suivi des décisions.",
       ["Suppléance", "Ordre du jour"], "Présidence", "À pourvoir"),
      (None, "Secrétaire général", None, "Procès-verbaux, courriers et archives",
       "Tient les procès-verbaux du conseil et du bureau, gère les courriers et conserve les archives.",
       ["Procès-verbaux", "Courriers", "Archives"], "Conseil d'administration", "À pourvoir"),
      (None, "Trésorier", None, "Comptes, budget et contrôle des dépenses",
       "Tient les comptes, prépare le budget et contrôle les dépenses avant visa du bureau.",
       ["Budget", "Comptes", "Contrôle des dépenses"], "Bureau", "À pourvoir"),
      (None, "Administrateur général", None, "Coordination détaillée de l'action de la Fondation",
       "Coordonne l'action opérationnelle, encadre l'équipe de projet et rend compte au bureau.",
       ["Coordination", "Encadrement", "Suivi des programmes"], "Bureau", "À pourvoir")]),
    ("Personnel",
     "Les postes d'exécution des programmes, au siège et sur le terrain.",
     [(None, "Coordination des programmes", None, "Suivi des projets et des résultats",
       "Pilote les programmes, tient le tableau de suivi et rend compte au bureau.",
       ["Programmes", "Suivi des résultats"], "Bureau", "À pourvoir"),
      (None, "Comptabilité", None, "Enregistrement, justificatifs et rapprochements",
       "Enregistre les opérations, classe les justificatifs et produit les états de suivi.",
       ["Comptabilité", "Justificatifs"], "Trésorerie", "À pourvoir"),
      (None, "Chargé de programmes éducation", None, "Daaras, D.E.F.I. et D.E.F.I. FITE",
       "Met en œuvre les programmes éducatifs, accomplit le suivi et coordonne avec les partenaires.",
       ["Éducation", "Daaras", "D.E.F.I."], "Coordination des programmes", "À pourvoir"),
      (None, "Chargé de programmes santé", None, "Santé, hygiène et visites médicales",
       "Organise les visites médicales et les actions d'hygiène et de sensibilisation.",
       ["Santé", "Hygiène", "Dépistage"], "Coordination des programmes", "À pourvoir"),
      (None, "Suivi-évaluation", None, "Indicateurs, collecte et rapports",
       "Collecte les indicateurs, tient le tableau de bord et prépare les rapports trimestriels.",
       ["Indicateurs", "Tableau de bord", "Rapports"], "Coordination des programmes", "À pourvoir"),
      (None, "Responsable communication", None, "Information du public et relation donateurs",
       "Informe le public, anime les réseaux et assure la relation avec les donateurs.",
       ["Communication", "Donateurs"], "Direction", "À pourvoir")]),
]




ORGANES = [
    ("Assemblée générale",
     "Elle réunit les fondateurs et les administrateurs. Elle approuve les comptes, les orientations et les "
     "nominations, et se réunit en session ordinaire au moins une fois par an."),
    ("Conseil d'administration",
     "Composé de sept à neuf membres, administrateurs bénévoles, nommés pour trois ans renouvelables une fois. "
     "Il se réunit au moins une fois par trimestre et délibère par procès-verbaux."),
    ("Bureau",
     "Le président, le vice-président, le secrétaire général, le trésorier et un membre exécutent les décisions "
     "du conseil et assurent la coordination courante."),
    ("Comités spécialisés",
     "Un comité finances et audit, un comité programmes et un comité de parrainage instruisent les dossiers "
     "avant toute décision du conseil."),
]

VALEURS = [
    ("scale", "Dignité", "Aucun apprenant ne mendie au sein du daara : la dignité fait partie de l'éducation."),
    ("target", "Rigueur", "Des programmes en nombre limité, suivis, évalués et documentés."),
    ("file", "Transparence", "Des dépenses documentées et des comptes rendus publics."),
    ("users", "Collégialité", "Des décisions prises en conseil, écrites et traçables."),
    ("compass", "Redevabilité", "Répondre de nos actes devant bénéficiaires, partenaires et donateurs."),
    ("community", "Ouverture", "Agir sans distinction de genre, d'âge, d'ethnie, de région ni de religion."),
]


def render_about():
    fiches = []

    def carte(niveau, k, name, role, resp, text, tags, ratt, etat):
        slug = ("membre-" + (k or name.lower().replace(" ", "-").replace("'", "-")))
        for a, b in (("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ô", "o"), ("û", "u"), ("ç", "c")):
            slug = slug.replace(a, b)
        if k:
            media = '<img src="assets/img/team/%s.jpg" alt="%s" loading="lazy">' % (k, name)
            fiches.append(
                '<dialog class="team-modal" id="%s" tabindex="-1" aria-labelledby="%s-t">'
                '<button type="button" class="team-modal__close" data-modal-close aria-label="Fermer la fiche">%s</button>'
                '<div class="team-modal__inner">'
                '<figure class="team-member__media team-modal__photo"><img src="assets/img/team/%s.jpg" alt="%s"></figure>'
                '<div class="team-modal__body">'
                '<p class="team-modal__org">%s</p>'
                '<h2 id="%s-t">%s</h2>'
                '<p class="team-modal__role">%s</p>'
                '<p>%s</p>'
                '<ul class="team-modal__tags">%s</ul>'
                '<div class="team-modal__meta"><span>Rattachement : %s</span><span>État : %s</span></div>'
                '<div class="team-modal__cta"><a class="btn btn--outline" href="contact.html">Écrire à la Fondation</a></div>'
                '</div></div></dialog>'
                % (slug, slug, icon("close"), k, name, niveau, slug, name, role, text,
                   "".join("<li>%s</li>" % t for t in tags), ratt, etat))
            return (
                '<figure class="team-member reveal"><a href="#%s" data-member-open aria-haspopup="dialog">'
                '<span class="team-member__media">%s</span>'
                '<span class="team-member__body">'
                '<span class="team-member__name">%s</span>'
                '<span class="team-member__role">%s</span>'
                '<span class="team-member__line">%s</span>'
                '<span class="team-member__more">Voir la fiche %s</span>'
                '</span></a></figure>'
                % (slug, media, name, role, resp, icon("arrow")))
        fiches.append(
            '<dialog class="team-modal" id="%s" tabindex="-1" aria-labelledby="%s-t">'
            '<button type="button" class="team-modal__close" data-modal-close aria-label="Fermer la fiche">%s</button>'
            '<div class="team-modal__inner"><div class="team-modal__body">'
            '<p class="team-modal__org">%s</p>'
            '<h2 id="%s-t">%s</h2>'
            '<p class="team-modal__role">%s</p>'
            '<p>%s</p>'
            '<ul class="team-modal__tags">%s</ul>'
            '<div class="team-modal__meta"><span>Rattachement : %s</span><span>État : %s</span></div>'
            '<div class="team-modal__cta"><a class="btn btn--outline" href="contact.html#formulaire">Candidater / écrire à la Fondation</a></div>'
            '</div></div></dialog>'
            % (slug, slug, icon("close"), niveau, slug, name, role or "À pourvoir", text,
               "".join("<li>%s</li>" % t for t in tags), ratt, etat))
        return (
            '<figure class="team-member team-member--open reveal"><div class="team-member__open">'
            '<span class="team-member__media" aria-hidden="true">%s</span>'
            '<span class="team-member__body">'
            '<span class="team-member__name">%s</span>'
            '<span class="team-member__role">À pourvoir</span>'
            '<span class="team-member__line">%s</span>'
            '<a class="team-member__more" href="#%s" data-member-open aria-haspopup="dialog">Voir la fiche %s</a>'
            '</span></div></figure>'
            % (icon("user"), name, resp, slug, icon("arrow")))

    equipe = "".join(
        '<div class="team-level reveal">'
        '<div class="team-level__head"><span class="team-level__index">%s</span>'
        '<h3>%s</h3><p>%s</p></div>'
        '<div class="team-level__grid">%s</div></div>'
        % ("%02d" % (i + 1), niveau, desc,
           "".join(carte(niveau, k, n, r, d, t, g, ra, et) for k, n, r, d, t, g, ra, et in membres))
        for i, (niveau, desc, membres) in enumerate(EQUIPE_NIVEAUX))
    equipe_fiches = "".join(fiches)

    valeurs = "".join(
        '<article class="svc-card reveal"><span class="svc-card__icon">%s</span><h3>%s</h3><p>%s</p></article>'
        % (icon(ic), t, d) for ic, t, d in VALEURS)

    body = page_hero(
        "La Fondation",
        "Une fondation sénégalaise au service des plus démunis.",
        "Reconnue d'utilité publique par décret n° 721-2014 du 6 juin 2014, la Fondation Thierno Ahmad Barro "
        "bénéficie depuis 2021 d'un accord de siège avec l'État du Sénégal.",
        "portrait-thierno.jpg",
        [("Accueil", "index.html"), ("La Fondation", None)],
    ) + """
<section class="section" id="qui">
  <div class="shell manifesto">
    <div class="manifesto__aside reveal">
      %(e_qui)s
      <h2>Qui sommes-nous ?</h2>
      <p class="muted">Une fondation religieuse, culturelle et éducative, née d'une œuvre familiale
        qui dure depuis plus d'un siècle.</p>
    </div>
    <div class="manifesto__body reveal">
      <p class="lead">La Fondation Thierno Ahmad Barro est une fondation sénégalaise née de l'œuvre du cheikh
        Thierno Ahmad Barro. Portée par la famille Barro, elle agit depuis 1894 auprès des populations les plus
        démunies de la région de Mbour.</p>
      <p>Sa mission est de lutter contre l'ignorance et la pauvreté, en agissant prioritairement sur les facteurs
        qui fragilisent les environnements socioéconomiques des populations démunies. Elle intervient sans
        distinction de genre, d'âge, d'ethnie, de région ni de religion, en milieu rural comme en milieu urbain,
        au Sénégal et à l'international.</p>
      <div class="callout"><p><strong>Nos publics.</strong> Les personnes les plus vulnérables, avec une attention
        particulière portée aux orphelins, aux personnes à mobilité réduite, aux veuves et aux enfants des daaras.</p></div>
      <h3>Nos objectifs</h3>
      %(obj)s
      <h3>Nos zones d'intervention</h3>
      <p>Au Sénégal, principalement dans la région de Mbour, avec une ouverture nationale, et à l'international
        lorsque les conditions le permettent.</p>
    </div>
  </div>
</section>

<section class="section section--sand" id="histoire">
  <div class="shell split">
    <div class="split__media reveal">
      <img src="assets/img/photos/portrait-thierno.jpg" alt="Portrait du cheikh Thierno Mansour Barro">
      <span class="split__caption">Mbour · Sénégal</span>
    </div>
    <div class="split__body reveal">
      %(e_hist)s
      <h2>Notre histoire</h2>
      <p>L'histoire de la Fondation se confond avec celle d'une famille et d'un village. Le cheikh Thierno Mansour
        Barro fonde à Mbour un daara qui accueille, nourrit et forme des enfants venus de tout le pays. Les charges
        du daara — alimentation, soins, habit, frais scolaires et fournitures — sont supportées par la famille
        depuis 1894.</p>
      <p>Le daara accueille aujourd'hui des centaines d'apprenants, âgés d'environ cinq à vingt-cinq ans.
        Aucun apprenant n'y mendie : la dignité fait partie de l'éducation.</p>
      <p>La reconnaissance institutionnelle arrive avec le décret du 6 juin 2014, qui confère à la Fondation le
        statut d'utilité publique, puis avec l'accord de siège conclu avec l'État du Sénégal en 2021.</p>
      %(tl)s
    </div>
  </div>
</section>

<section class="section" id="vision">
  <div class="shell">
    %(head_vision)s
    <div class="grid grid--2 cards">
      <article class="svc-card reveal"><span class="svc-card__icon">%(ti)s</span><h3>Notre vision</h3>
        <p>Une société où l'éducation, la santé et la dignité ne dépendent ni de la naissance, ni du lieu,
          ni de la condition sociale. Une société où chaque enfant peut apprendre, se former et choisir sa vie.</p></article>
      <article class="svc-card reveal"><span class="svc-card__icon">%(bi)s</span><h3>Notre conviction</h3>
        <p>L'éducation ouvre tout le reste. Elle est la première condition de l'autonomie, de la dignité et de la
          capacité d'une communauté à prendre en main son avenir.</p></article>
    </div>
    <h3 class="sub-head reveal">Nos valeurs</h3>
    <div class="grid grid--3 cards">%(valeurs)s</div>
  </div>
</section>

<section class="section section--sand" id="gouvernance">
  <div class="shell">
    %(head_gov)s
    %(organes)s
    <div class="callout" style="margin-top:34px"><p><strong>Un engagement de méthode.</strong> Diagnostiquer avant
      de reconstruire, concentrer les moyens sur peu de programmes, publier nos comptes, décider collégialement
      et prouver avant de demander.</p></div>
  </div>
</section>

<section class="section" id="equipe">
  <div class="shell">
    %(head_team)s
    <div class="team-levels">%(equipe)s</div>
    <div class="team-fiches">%(equipe_fiches)s</div>
  </div>
</section>
<script src="assets/js/team-modal.js?v=%(v)s" defer></script>

<section class="section section--sand" id="partenaires">
  <div class="shell">
    %(head_part)s
    <div class="logo-grid">%(logos)s</div>
  </div>
</section>

<section class="section section--tight">
  <div class="shell">
    <div class="cta-band">
      <div class="cta-band__inner">
        <div class="reveal"><h2>Une question, une idée, un projet ?</h2>
          <p>Écrivez-nous : nous répondons à chaque demande institutionnelle, partenariale ou bénévole.</p></div>
        <div class="cta-band__actions reveal"><a class="btn btn--ochre" href="contact.html">Nous contacter %(arrow)s</a></div>
      </div>
      </div>
    </div>
  </div>
</section>
""" % {
        "e_qui": eyebrow("Identité"),
        "obj": checklist([
            "Promouvoir la religion, la culture et l'éducation",
            "Contribuer à la formation professionnelle et à l'insertion des jeunes",
            "Favoriser l'accès aux soins, à l'hygiène et à l'information sanitaire",
            "Améliorer les conditions de vie des populations défavorisées",
            "Lutter contre la mendicité sous toutes ses formes",
        ]),
        "e_hist": eyebrow("Depuis 1894"),
        "tl": timeline([
            ("1894", "Début de l'œuvre éducative et de l'accueil des enfants à Mbour."),
            ("2007", "Disparition du cheikh Thierno Mansour Barro ; la famille poursuit l'œuvre du daara."),
            ("2014", "Décret n° 721-2014 du 6 juin : reconnaissance d'utilité publique."),
            ("2021", "Accord de siège avec l'État du Sénégal."),
            ("2026", "Relance : gouvernance renforcée et refondation du programme."),
        ]),
        "head_vision": section_head("Vision et valeurs", "Ce que nous poursuivons."),
        "ti": icon("target"),
        "bi": icon("book"),
        "valeurs": valeurs,
        "head_gov": section_head("Gouvernance", "Des organes qui décident et qui écrivent.",
                                 "La relance repose sur des instances clairement définies, qui se réunissent à une "
                                 "cadence régulière et délibèrent par procès-verbaux."),
        "organes": numlist(ORGANES),
        "head_team": section_head("Notre équipe", "Les visages de la Fondation.",
                                  "Par niveau : le conseil qui décide, l'administration qui coordonne, le personnel qui exécute. Les postes de la feuille de route sont présentés au fur et à mesure des nominations."),
        "equipe": equipe,
        "equipe_fiches": equipe_fiches,
        "v": ASSET_V,
        "head_part": section_head("Partenaires", "Ils accompagnent la Fondation.",
                                  "Ministères, agences et organisations de la société civile."),
        "logos": logos_block(),
        "arrow": icon("arrow"),
    }
    return page(
        "a-propos.html",
        "La Fondation — Fondation Thierno Ahmad Barro",
        "Identité, histoire, vision, gouvernance, équipe et partenaires de la Fondation Thierno Ahmad Barro, "
        "reconnue d'utilité publique depuis 2014.",
        body,
        "a-propos.html",
    )


# ------------------------------------------------------------------ PROGRAMMES
def render_programmes():
    domaines = "".join(
        '<a class="domain card--link reveal" href="#%s"><span class="domain__icon">%s</span>'
        '<h3>%s</h3><p>%s</p><span class="link-arrow">Voir le détail %s</span></a>'
        % (href.split("#")[1], icon(ic), title, text, icon("arrow"))
        for ic, title, text, href in DOMAINES)

    body = page_hero(
        "Programmes",
        "Agir sur les causes de l'ignorance<br>et de la pauvreté.",
        "Éducation et formation, santé et hygiène, sécurité alimentaire, assistance humanitaire : quatre domaines, "
        "une même conviction, chaque programme suivi et documenté.",
        "projet-jeunes-formation-professionnelle-benin.jpg",
        [("Accueil", "index.html"), ("Programmes", None)],
    ) + """
<section class="section section--tight">
  <div class="shell"><div class="grid grid--4 domains">%(domaines)s</div></div>
</section>

<section class="section" id="education">
  <div class="shell split split--reverse">
    <div class="split__body reveal">
      %(e1)s
      <h2>Éducation et formation</h2>
      <p class="lead">L'éducation, première condition de toute autonomie. La Fondation soutient le daara familial
        de Mbour et développe une offre d'éducation et de formation professionnelle pour les jeunes qui en
        sont privés.</p>
      <p>L'esprit du daara est conservé : accueil, encadrement, vie communautaire et apprentissage. Ce que nous
        y ajoutons est une organisation plus claire, des apprentissages structurés et des parcours
        professionnels réellement qualifiants.</p>
      %(obj1)s
    </div>
    <div class="split__media reveal">
      <img src="assets/img/photos/projet-jeunes-formation-professionnelle-benin.jpg" alt="Jeunes en formation professionnelle">
      <span class="split__caption">Formation professionnelle des jeunes</span>
    </div>
  </div>
</section>

<section class="section section--sand" id="defi">
  <div class="shell">
    %(head_defi)s
    <div class="split">
      <div class="split__media reveal">
        <img src="assets/img/photos/projet-madarsa-1-copy.jpg" alt="Projection architecturale du futur daara du projet D.E.F.I.">
        <span class="split__caption">D.E.F.I. : un daara d'excellence et de formation pour l'insertion</span>
      </div>
      <div class="split__body reveal">
        <p class="lead">D.E.F.I. est le programme phare de la Fondation : un daara moderne qui associe
          l'enseignement religieux, l'éducation de base et la formation professionnelle, avec l'objectif
          explicite de préparer une insertion réelle des apprenants.</p>
        <p>Le programme est porté par la Fondation et ses partenaires institutionnels. Il concerne en priorité
          les enfants et les jeunes du daara, puis, progressivement, d'autres jeunes de la région de Mbour.</p>
        %(obj_defi)s
      </div>
    </div>
    %(gal_defi)s
  </div>
</section>

<section class="section" id="fite">
  <div class="shell split split--reverse">
    <div class="split__body reveal">
      %(e2)s
      <h2>D.E.F.I. FITE</h2>
      <p class="lead">Un dispositif de formation technique et d'insertion destiné aux jeunes sortis du système
        scolaire ou en rupture, construit avec nos partenaires de la formation et de l'emploi.</p>
      <p>FITE vise une qualification reconnue, un parcours encadré et un accompagnement vers l'activité :
        ateliers techniques, formation des formateurs, suivi des cohortes.</p>
      %(obj_fite)s
    </div>
    <div class="split__media reveal">
      <img src="assets/img/photos/gal-formation-plomberie-1.jpg" alt="Apprenants en atelier plomberie">
      <span class="split__caption">Ateliers techniques et qualification</span>
    </div>
  </div>
</section>

<section class="section section--sand" id="genre">
  <div class="shell split">
    <div class="split__media reveal">
      <img src="assets/img/photos/projet-defitfemme.jpg" alt="Femmes bénéficiaires d'une action de la Fondation">
      <span class="split__caption">D.E.F.I. Genre</span>
    </div>
    <div class="split__body reveal">
      %(e3)s
      <h2>D.E.F.I. Genre</h2>
      <p class="lead">Accompagner les filles et les femmes vers la formation, l'activité et l'indépendance
        économique, notamment les veuves et les jeunes mères.</p>
      <p>Le programme combine information, formation, accompagnement et appui à l'activité, avec un suivi des
        parcours et une attention particulière à la protection et au consentement.</p>
      %(obj_genre)s
    </div>
  </div>
</section>

<section class="section" id="sante">
  <div class="shell">
    %(head_sante)s
    <div class="grid grid--2 cards">
      <article class="svc-card reveal"><span class="svc-card__icon">%(hi)s</span><h3>Accès aux soins</h3>
        <p>Consulter, dépister, orienter : des visites médicales et des campagnes de proximité, au plus près
          des familles et des daaras.</p></article>
      <article class="svc-card reveal"><span class="svc-card__icon">%(ci)s</span><h3>Hygiène et prévention</h3>
        <p>Hygiène des mains, hygiène alimentaire et information sanitaire : des gestes simples, répétés,
          qui changent le quotidien des enfants.</p></article>
    </div>
    %(gal_sante)s
  </div>
</section>

<section class="section section--sand" id="nutrition">
  <div class="shell split">
    <div class="split__body reveal">
      %(e4)s
      <h2>Sécurité alimentaire et nutrition</h2>
      <p class="lead">Contribuer à l'alimentation et à la nutrition des apprenants et des familles les plus
        vulnérables, et appuyer les initiatives de production locale.</p>
      <p>Au sein du daara, l'alimentation quotidienne est l'une des charges historiques portées par la famille.
        Le programme cherche à rendre cette mission plus solide, en lien avec les partenaires agricoles et les
        communautés.</p>
      %(obj_nut)s
    </div>
    <div class="split__media reveal">
      <img src="assets/img/photos/projet-agriculture-is-our-backbone.jpg" alt="Maraîchers dans un jardin de production">
      <span class="split__caption">Production locale et nutrition</span>
    </div>
  </div>
</section>

<section class="section" id="humanitaire">
  <div class="shell split split--reverse">
    <div class="split__body reveal">
      %(e5)s
      <h2>Assistance humanitaire et lutte contre la mendicité</h2>
      <p class="lead">Soutenir les personnes les plus exposées — orphelins, personnes à mobilité réduite, veuves —
        et lutter contre la mendicité sous toutes ses formes.</p>
      <p>L'idée fondatrice est simple : la dignité fait partie de l'éducation. C'est pourquoi le daara de la
        Fondation a été pensé, dès sa création, comme un espace où les apprenants ne mendient pas.</p>
      %(obj_hum)s
    </div>
    <div class="split__media reveal">
      <img src="assets/img/photos/home-hero-humanitaire.jpg" alt="Accueil et assistance humanitaire">
      <span class="split__caption">Assistance aux personnes vulnérables</span>
    </div>
  </div>
</section>

%(cta)s
""" % {
        "domaines": domaines,
        "e1": eyebrow("Domaine 1"),
        "obj1": checklist([
            "Soutenir la scolarisation et le maintien des enfants à l'école",
            "Organiser des parcours de formation professionnelle qualifiants",
            "Accompagner les apprentis et les formateurs",
            "Suivre les cohortes, de l'entrée à l'insertion",
        ]),
        "head_defi": section_head("Programme phare", "Le Projet D.E.F.I.",
                                  "Daara d'excellence et de formation pour l'insertion."),
        "obj_defi": checklist([
            "Enseignement religieux et éducation de base",
            "Formation professionnelle et initiation aux métiers",
            "Capacité d'accueil et conditions de vie des apprenants",
            "Suivi individuel des apprenants et de leur parcours",
        ]),
        "gal_defi": photos([
            ("gal-formation-plomberie-2.jpg", "Atelier de formation plomberie"),
            ("gal-formation-plomberie-3.jpg", "Séance de formation en plomberie"),
            ("gal-formation-imsi-2.jpg", "Séance de formation technique"),
        ]),
        "e2": eyebrow("Dispositif 2"),
        "obj_fite": checklist([
            "Formation technique pour les jeunes en rupture",
            "Ateliers pratiques et apprentissage du métier",
            "Formation et accompagnement des formateurs",
            "Suivi des parcours et de l'insertion",
        ]),
        "e3": eyebrow("Dispositif 3"),
        "obj_genre": checklist([
            "Information et orientation des filles et des femmes",
            "Accès aux formations professionnelles",
            "Appui à l'activité génératrice de revenus",
            "Suivi des parcours et protection des bénéficiaires",
        ]),
        "head_sante": section_head("Domaine 2", "Santé et hygiène.",
                                   "Aller vers les communautés, dépister, traiter, prévenir et informer."),
        "hi": icon("heart-pulse"),
        "ci": icon("file"),
        "gal_sante": photos([
            ("gal-sante-1.jpg", "Visite médicale"),
            ("gal-sante-2.jpg", "Séance de sensibilisation sanitaire"),
            ("gal-sante-3.jpg", "Action de santé communautaire"),
            ("gal-formation-imsi-1.jpg", "Formation du personnel intervenant"),
            ("gal-formation-imsi-3.jpg", "Séance de travail avec les partenaires"),
            ("gal-formation-imsi-4.jpg", "Visite et suivi"),
        ]),
        "e4": eyebrow("Domaine 3"),
        "obj_nut": checklist([
            "Alimentation quotidienne des apprenants",
            "Nutrition et information des familles",
            "Appui aux initiatives de production locale",
            "Suivi et documentation des actions",
        ]),
        "e5": eyebrow("Domaine 4"),
        "obj_hum": checklist([
            "Soutien aux orphelins et aux personnes à mobilité réduite",
            "Accompagnement des veuves et des familles vulnérables",
            "Actions contre la mendicité et l'exploitation",
            "Protection de l'identité des personnes vulnérables",
        ]),
        "cta": cta_band("Porter un programme avec nous.",
                        "Les programmes se construisent avec des partenaires techniques, institutionnels et financiers.",
                        "Nous contacter", "contact.html", "Soutenir la Fondation", "agir.html"),
    }
    return page(
        "programmes.html",
        "Programmes — Fondation Thierno Ahmad Barro",
        "Découvrez les programmes de la Fondation : éducation et formation, projet D.E.F.I., D.E.F.I. FITE, "
        "D.E.F.I. Genre, santé et hygiène, sécurité alimentaire et assistance humanitaire.",
        body,
        "programmes.html",
    )


# ---------------------------------------------------------------------- IMPACT
GALERIE = [
    ("Ateliers et réunions", [
        ("gal-atelier-1.jpg", "Atelier de travail avec les partenaires"),
        ("gal-atelier-2.jpg", "Réunion institutionnelle"),
        ("gal-atelier-3.jpg", "Séance de concertation"),
        ("gal-atelier-4.jpg", "Travail avec les ministères"),
        ("gal-atelier-5.jpg", "Réunion avec les collectivités"),
        ("gal-atelier-6.jpg", "Atelier de planification"),
    ]),
    ("Formations professionnelles", [
        ("gal-formation-plomberie-1.jpg", "Atelier plomberie"),
        ("gal-formation-plomberie-4.jpg", "Apprentissage du geste technique"),
        ("gal-formation-plomberie-5.jpg", "Formation pratique"),
        ("gal-formation-imsi-5.jpg", "Formation technique"),
        ("gal-formation-imsi-6.jpg", "Séance de travail"),
        ("gal-3fpt-1.jpg", "Partenariat 3FPT"),
    ]),
    ("Santé et hygiène", [
        ("gal-sante-4.jpg", "Visite médicale"),
        ("gal-sante-5.jpg", "Dépistage de proximité"),
        ("gal-sante-6.jpg", "Sensibilisation à l'hygiène"),
        ("gal-atelier-4.jpg", "Séance d'information"),
        ("gal-don-gsd-1.jpg", "Remise de kits"),
        ("gal-don-lonase-1.jpg", "Appui aux familles"),
    ]),
]


def render_impact():
    gal = ""
    for title, items in GALERIE:
        gal += '<h3 class="sub-head reveal">%s</h3>%s' % (title, photos(items, 3))

    body = page_hero(
        "Impact",
        "Mesurer, documenter, rendre compte.",
        "Notre approche de l'impact tient en une phrase : décrire ce que nous faisons, avec quelle rigueur, "
        "et rendre ces informations publiques.",
        "gal-sante-3.jpg",
        [("Accueil", "index.html"), ("Impact", None)],
    ) + """
<section class="section" id="methode">
  <div class="shell manifesto">
    <div class="manifesto__aside reveal">
      %(e)s
      <h2>Une mesure avant tout.</h2>
      <p class="muted">Nous préférons publier peu, mais publié vrai.</p>
    </div>
    <div class="manifesto__body reveal">
      <p class="lead">La relance de la Fondation repose sur un principe : prouver avant de demander. Nous ne
        promettons pas de chiffres d'impact que nous ne pouvons pas établir. Nous décrivons nos programmes,
        nos publics, nos partenaires et nos résultats vérifiables.</p>
      <div class="callout"><p><strong>Ce que nous publierons au fil des mois :</strong> le nombre de programmes
        effectivement exécutés, les cohortes suivies, les conventions signées, les comptes annuels auditables
        et un rapport annuel public.</p></div>
      %(objs)s
    </div>
  </div>
</section>

<section class="section section--sand" id="tracabilite">
  <div class="shell">
    %(head_trace)s
    <div class="grid grid--3 cards">%(trace)s</div>
  </div>
</section>

<section class="section" id="ethique">
  <div class="shell">
    %(head_eth)s
    <div class="grid grid--2 cards">%(ethique)s</div>
  </div>
</section>

<section class="section section--sand" id="galerie">
  <div class="shell">
    %(head_gal)s
    %(gal)s
    <p class="center-note">Les images sont publiées dans le respect du consentement des personnes et de la
      protection de l'identité des enfants et des personnes vulnérables.</p>
  </div>
</section>

%(cta)s
""" % {
        "e": eyebrow("Méthode"),
        "objs": checklist([
            "Établir une fiche de programme par action : objectif, public, indicateurs, calendrier",
            "Suivre les cohortes de bénéficiaires, de l'entrée à la sortie",
            "Documenter chaque dépense et conserver les justificatifs",
            "Publier un rapport annuel et des comptes rendus de programmes",
        ]),
        "head_trace": section_head("Traçabilité", "Des dépenses documentées et vérifiables.",
                                   "La transparence financière est un engagement pris dès le premier jour."),
        "trace": [
            ("file", "Un cadre budgétaire", "Un exercice comptable clair, un suivi budgétaire par programme "
                                            "et un comité finances et audit."),
            ("check", "Des comptes contrôlés", "Des comptes révisés par un auditeur externe avant toute "
                                               "communication sur les résultats."),
            ("lock", "Des justificatifs conservés", "Chaque dépense est rattachée à une action et à "
                                                    "des pièces justificatives archivées."),
        ],
        "head_eth": section_head("Éthique", "Protéger les personnes avant de publier des images."),
        "ethique": [
            ("user", "Consentement écrit", "Le consentement écrit est requis pour toute photo ou tout témoignage, "
                                           "et peut être retiré à tout moment."),
            ("lock", "Protection de l'identité", "L'identité des enfants et des personnes vulnérables est protégée, "
                                                 "y compris lorsque les images sont nécessaires au récit."),
        ],
        "head_gal": section_head("Galerie", "La Fondation en images.",
                                 "Ateliers, formations, santé et actions de terrain."),
        "gal": gal,
        "cta": cta_band("Vous voulez être informé des résultats ?",
                        "Recevez nos publications et notre rapport annuel.", "Nous écrire", "contact.html",
                        "Voir les actualités", "actualites.html"),
    }
    return page(
        "impact.html",
        "Impact et galerie — Fondation Thierno Ahmad Barro",
        "Méthode de mesure, traçabilité, éthique et galerie d'images de la Fondation Thierno Ahmad Barro.",
        body,
        "impact.html",
    )


# ------------------------------------------------------------------------ AGIR
def render_agir():
    body = page_hero(
        "Agir",
        "Soutenir la Fondation,<br>c'est soutenir une éducation.",
        "Donateurs, parrains, bénévoles et entreprises : plusieurs façons d'accompagner nos programmes "
        "et de contribuer à une éducation de qualité pour tous.",
        "home-hero-main.jpg",
        [("Accueil", "index.html"), ("Agir", None)],
    ) + """
<section class="section" id="don">
  <div class="shell split">
    <div class="split__body reveal">
      %(e_don)s
      <h2>Faire un don</h2>
      <p class="lead">Chaque don soutient un programme identifié : l'éducation et la formation, la santé et
        l'hygiène, la nutrition des apprenants ou l'assistance aux personnes les plus vulnérables.</p>
      %(dons)s
      <div class="callout"><p><strong>Avant tout don, vérifiez le mode de paiement.</strong> La Fondation communique
        ses coordonnées officielles de don par ses canaux vérifiés uniquement. Écrivez-nous si vous avez
        le moindre doute.</p></div>
      <div class="actions-row">
        <a class="btn btn--ochre" href="contact.html">Nous écrire pour donner %(arrow)s</a>
        <a class="btn btn--outline" href="actualites.html#rapport">Demander le rapport annuel</a>
      </div>
    </div>
    <div class="split__media reveal">
      <img src="assets/img/photos/don-bg.jpg" alt="Soutien aux enfants de la Fondation">
      <span class="split__caption">Chaque geste compte</span>
    </div>
  </div>
</section>

<section class="section section--sand" id="parrainage">
  <div class="shell">
    %(head_parr)s
    <div class="split">
      <div class="split__media reveal">
        <img src="assets/img/photos/gal-don-gsd-2.jpg" alt="Remise de fournitures">
        <span class="split__caption">Parrainer un apprenant</span>
      </div>
      <div class="split__body reveal">
        <p class="lead">Le parrainage accompagne un apprenant dans son parcours : scolarité, formation,
          matériel et suivi.</p>
        <p>Un parrain s'engage sur une durée, reçoit des nouvelles régulières du parcours soutenu et peut,
          s'il le souhaite, rencontrer les équipes.</p>
        %(obj_parr)s
      </div>
    </div>
  </div>
</section>

<section class="section" id="benevolat">
  <div class="shell">
    %(head_ben)s
    <div class="grid grid--3 cards">%(ben)s</div>
  </div>
</section>

<section class="section section--sand" id="partenaires">
  <div class="shell">
    %(head_partenaires)s
    <div class="accordion">%(acc)s</div>
    <div class="logo-grid" style="margin-top:44px">%(logos)s</div>
  </div>
</section>

%(cta)s
""" % {
        "e_don": eyebrow("Don"),
        "dons": checklist([
            "Éducation et formation des enfants et des jeunes",
            "Accès aux soins, hygiène et information sanitaire",
            "Alimentation et nutrition des apprenants",
            "Assistance aux orphelins, veuves et personnes à mobilité réduite",
        ]),
        "arrow": icon("arrow"),
        "head_parr": section_head("Parrainer un apprenant", "Accompagner un jeune vers un métier.",
                                  "Le parrainage est l'un des moyens les plus directs de soutenir un parcours."),
        "obj_parr": checklist([
            "Un engagement de durée, formalisé par une convention",
            "Des nouvelles régulières du parcours soutenu",
            "Un suivi assuré par les équipes de la Fondation",
            "La possibilité de soutenir un projet complet",
        ]),
        "head_ben": section_head("Bénévolat", "Donner du temps et de l'expertise.",
                                 "La relance a besoin de compétences autant que de moyens."),
        "ben": [
            ("book", "Appui pédagogique", "Accompagner les apprenants, soutenir les formateurs, "
                                          "aider à structurer les apprentissages."),
            ("chart", "Compétences techniques", "Comptabilité, audit, droit, communication, gestion de projet : "
                                                "des expertises précieuses pour la gouvernance."),
            ("heart", "Soutien aux actions de terrain", "Participer aux campagnes de santé, aux actions de "
                                                        "sensibilisation et aux événements."),
        ],
        "head_partenaires": section_head("Partenariats", "Associer votre organisation.",
                                         "Entreprises, institutions, agences et organisations de la société civile : "
                                         "plusieurs formes de partenariat sont possibles."),
        "acc": accordion([
            ("Mécénat d'entreprise",
             "Associer une entreprise à un programme identifié, avec un cadre conventionnel clair, des "
             "indicateurs partagés et un rapport d'exécution. Le mécénat peut porter sur un programme, une "
             "cohorte ou une action ponctuelle."),
            ("Partenariat institutionnel",
             "Conventions, cofinancements et programmes communs avec les ministères, les agences publiques et "
             "les collectivités, dans le respect des compétences de chacun."),
            ("Partenariat technique",
             "Mise à disposition d'expertise, de locaux, d'équipements ou d'un accompagnement professionnel "
             "pour la formation des jeunes."),
            ("Parrainage d'événement",
             "Soutenir l'événement public de relance et les actions de communication de la Fondation."),
        ], "partner"),
        "logos": logos_block(),
        "cta": cta_band("Une question sur les modalités ?",
                        "Nous répondons à chaque demande de don, de parrainage et de partenariat.",
                        "Nous contacter", "contact.html"),
    }
    return page(
        "agir.html",
        "Agir — Fondation Thierno Ahmad Barro",
        "Faire un don, parrainer un apprenant, devenir bénévole ou signer un partenariat avec la Fondation "
        "Thierno Ahmad Barro.",
        body,
        "agir.html",
    )


# ------------------------------------------------------------------ ACTUALITÉS
def render_news():
    body = page_hero(
        "Actualités",
        "La Fondation publie<br>ce qu'elle fait.",
        "Communiqués, documents et étapes de la relance : la redevabilité commence par l'information.",
        "actus-bg.jpg",
        [("Accueil", "index.html"), ("Actualités", None)],
    ) + """
<section class="section" id="relance">
  <div class="shell article">
    <span class="eyebrow">Communiqué</span>
    <h1 class="article__title">Une nouvelle étape pour la Fondation Thierno Ahmad Barro</h1>
    <p class="article__meta">Reconnue d'utilité publique · Accord de siège avec l'État du Sénégal · Mbour</p>
    <p class="lead">La Fondation Thierno Ahmad Barro engage une relance de son action. Ce communiqué présente
      les principes, les organes et les jalons de cette étape, avec une conviction : l'éducation ouvre
      tout le reste.</p>
    <h2>Réaffirmer la mission</h2>
    <p>La Fondation a pour mission de lutter contre l'ignorance et la pauvreté, en agissant prioritairement sur
      les facteurs qui fragilisent les environnements socioéconomiques des populations les plus démunies. Elle
      agit sans distinction de genre, d'âge, d'ethnie, de région ni de religion.</p>
    <h2>Cinq principes directeurs</h2>
    %(pilliers)s
    <h2>Une gouvernance renforcée</h2>
    <p>La Fondation se dote d'organes clairement définis : une assemblée générale annuelle, un conseil
      d'administration de sept à neuf membres nommés pour trois ans renouvelables une fois, un bureau, et des
      comités spécialisés qui instruisent les dossiers avant toute décision. Les décisions sont écrites et
      conservées.</p>
    <div class="callout"><p><strong>Conséquence concrète :</strong> le nombre de programmes exécutés est
      volontairement limité, pour concentrer les efforts et garantir un suivi réel.</p></div>
    <h2>Les jalons des douze prochains mois</h2>
    %(jalons)s
    <h2>Nos engagements de transparence</h2>
    <p>Des comptes révisés par un auditeur externe, des procédures écrites, un rapport annuel public et des
      publications régulières. Les questions des donateurs, partenaires et bénéficiaires trouvent une
      réponse documentée.</p>
  </div>
</section>

<section class="section section--sand" id="rapport">
  <div class="shell">
    %(head_rap)s
    %(docs)s
    <p class="center-note">Les documents seront publiés sur cette page au fur et à mesure de leur validation.</p>
  </div>
</section>

%(cta)s
""" % {
        "pilliers": numlist([(t, d) for _n, t, d in PILLIERS]),
        "jalons": timeline([
            ("Mois 1 à 2", "Diagnostic : état des lieux institutionnel, financier et opérationnel."),
            ("Mois 2 à 5", "Refondation institutionnelle : conseil d'administration, mandat, manuel de procédures."),
            ("Mois 4 à 9", "Systèmes de gestion et programme pilote : cohortes, outils de suivi, évaluation."),
            ("Mois 6", "Événement public de relance, en présence des partenaires."),
            ("Mois 6 à 12", "Mobilisation de financements : dossiers complets et conventions signées."),
            ("Mois 12", "Rapport annuel public et comptes audités."),
        ]),
        "head_rap": section_head("Documents", "Publier nos documents.",
                                 "Les pièces utiles aux partenaires et au public."),
        "docs": doc_cards([
            ("Document de référence", "En préparation", "Rapport annuel",
             "Bilan des programmes, des comptes et des perspectives. Publié après validation des comptes."),
            ("Document de référence", "En préparation", "Manuel de procédures",
             "Les règles de gouvernance, de finances et de programmes, opposables dès le premier jour."),
            ("Document public", "Sur demande", "Documents de reconnaissance",
             "Décret d'utilité publique (2014) et accord de siège avec l'État du Sénégal (2021)."),
        ]),
        "cta": cta_band("Recevoir nos publications ?",
                        "Écrivez-nous pour être informé des prochaines étapes de la relance.",
                        "Nous écrire", "contact.html"),
    }
    return page(
        "actualites.html",
        "Actualités — Fondation Thierno Ahmad Barro",
        "Communiqué de relance, jalons et documents publics de la Fondation Thierno Ahmad Barro.",
        body,
        "actualites.html",
    )


# --------------------------------------------------------------------- CONTACT
def render_contact():
    body = page_hero(
        "Contact",
        "Écrivez-nous.",
        "Que vous soyez un partenaire institutionnel, une entreprise, un donateur ou un bénévole, "
        "nous répondons à votre demande.",
        "contact-bg.jpg",
        [("Accueil", "index.html"), ("Contact", None)],
    ) + """
<section class="section">
  <div class="shell contact-layout">
    <div class="contact-card reveal">
      <h2>Nos coordonnées</h2>
      <ul class="contact-list">
        <li><span class="contact-list__icon">%(map)s</span><div><strong>Siège</strong><span>Mbour, Sénégal</span></div></li>
        <li><span class="contact-list__icon">%(mail)s</span><div><strong>Courriel</strong>
          <a href="mailto:%(email)s">%(email)s</a></div></li>
        <li><span class="contact-list__icon">%(phone)s</span><div><strong>Téléphone</strong>
          <a href="tel:+221338254813">%(phone_s)s</a></div></li>
        <li><span class="contact-list__icon">%(clock)s</span><div><strong>Horaires</strong>
          <span>Du lundi au vendredi, de 8h30 à 17h00</span></div></li>
      </ul>
      <div class="callout"><p><strong>Statut.</strong> Reconnue d'utilité publique par décret n° 721-2014 du
        6 juin 2014 ; accord de siège avec l'État du Sénégal depuis 2021.</p></div>
    </div>
    <div class="contact-form-wrap reveal">
      <h2>Formulaire de contact</h2>
      <p class="muted">Les champs marqués d'un astérisque sont obligatoires.</p>
      <form class="contact-form" method="post" action="mailto:%(email)s" enctype="text/plain" data-contact-form>
        <div class="form-row">
          <label class="field"><span>Prénom et nom *</span>
            <input type="text" name="nom" autocomplete="name" required></label>
          <label class="field"><span>Courriel *</span>
            <input type="email" name="email" autocomplete="email" required></label>
        </div>
        <div class="form-row">
          <label class="field"><span>Téléphone</span>
            <input type="tel" name="telephone" autocomplete="tel"></label>
          <label class="field"><span>Organisation</span>
            <input type="text" name="organisation" autocomplete="organization"></label>
        </div>
        <label class="field"><span>Objet *</span>
          <select name="objet" required>
            <option value="">Choisir un objet</option>
            <option>Faire un don</option>
            <option>Parrainer un apprenant</option>
            <option>Devenir bénévole</option>
            <option>Partenariat institutionnel</option>
            <option>Mécénat d'entreprise</option>
            <option>Presse et communication</option>
            <option>Autre demande</option>
          </select></label>
        <label class="field"><span>Message *</span>
          <textarea name="message" rows="6" required></textarea></label>
        <label class="field field--check"><input type="checkbox" name="consentement" required>
          <span>J'accepte que mes données soient utilisées pour traiter ma demande *</span></label>
        <button class="btn btn--ochre" type="submit">Envoyer le message %(arrow)s</button>
        <p class="form-note" data-form-note hidden></p>
      </form>
    </div>
  </div>
</section>

%(cta)s
""" % {
        "map": icon("map"),
        "mail": icon("mail"),
        "phone": icon("phone"),
        "clock": icon("clock"),
        "email": EMAIL,
        "phone_s": PHONE,
        "arrow": icon("arrow"),
        "cta": cta_band("Soutenir un programme identifié.",
                        "Découvrez les modalités de don, de parrainage et de partenariat.",
                        "Agir avec la Fondation", "agir.html", "Voir les programmes", "programmes.html"),
    }
    return page(
        "contact.html",
        "Contact — Fondation Thierno Ahmad Barro",
        "Contacter la Fondation Thierno Ahmad Barro : siège à Mbour, courriel, téléphone et formulaire de contact.",
        body,
        "contact.html",
    )


# ---------------------------------------------------------------- MENTIONS
def render_legal():
    body = page_hero(
        "Informations légales",
        "Mentions légales<br>et confidentialité",
        "Les informations institutionnelles de la Fondation et les règles applicables aux données "
        "et aux images publiées sur ce site.",
        "contact-bg.jpg",
        [("Accueil", "index.html"), ("Mentions légales", None)],
    ) + """
<section class="section">
  <div class="shell article article--narrow">
    <h2>Éditeur du site</h2>
    <ul class="info-list">
      <li><span>Dénomination</span><strong>Fondation Thierno Ahmad Barro</strong></li>
      <li><span>Siège</span><strong>Mbour, Sénégal</strong></li>
      <li><span>Statut</span><strong>Reconnue d'utilité publique — décret n° 721-2014 du 6 juin 2014</strong></li>
      <li><span>Accord de siège</span><strong>Signé avec l'État du Sénégal en 2021</strong></li>
      <li><span>Courriel</span><strong><a href="mailto:%(email)s">%(email)s</a></strong></li>
      <li><span>Téléphone</span><strong><a href="tel:+221338254813">%(phone)s</a></strong></li>
    </ul>

    <h2>Ce que contient ce site</h2>
    <p>Ce site ne publie aucune information financière confidentielle. Il présente la mission de la Fondation,
      ses programmes, sa gouvernance, ses partenaires et les jalons de sa relance. Les documents contractuels
      et les données personnelles des bénéficiaires ou des partenaires ne sont pas publiés ici.</p>

    <h2 id="confidentialite">Données personnelles</h2>
    <p>Les données transmises via le formulaire de contact sont utilisées uniquement pour répondre à la demande.
      Elles ne sont ni revendues ni transmises à des tiers. Vous pouvez demander la consultation, la
      rectification ou la suppression de vos données en écrivant à
      <a href="mailto:%(email)s">%(email)s</a>.</p>

    <h2>Images et consentement</h2>
    <p>Le consentement écrit est requis pour toute photographie ou tout témoignage publié, conformément aux
      principes de la Fondation. L'identité des enfants et des personnes vulnérables est protégée. Un retrait
      de consentement est possible à tout moment : la demande entraîne le retrait de l'image publiée.</p>

    <h2>Propriété intellectuelle</h2>
    <p>Le nom, les logos, le sceau et les contenus de la Fondation sont protégés. Les reproductions à des fins
      institutionnelles sont autorisées sur demande écrite ; les utilisations commerciales sont soumises
      à accord préalable.</p>

    <h2>Liens vers d'autres sites</h2>
    <p>Les liens vers les sites des partenaires sont fournis à titre d'information. La Fondation n'exerce aucun
      contrôle sur le contenu de ces sites et décline toute responsabilité à leur égard.</p>

    <h2>Crédits</h2>
    <p>Photographies : archives de la Fondation. Identité visuelle et sceau : Fondation Thierno Ahmad Barro.
      Conception et développement du site : à partir des contenus fournis par la Fondation.</p>
  </div>
</section>
""" % {"email": EMAIL, "phone": PHONE}
    return page(
        "mentions-legales.html",
        "Mentions légales — Fondation Thierno Ahmad Barro",
        "Mentions légales, protection des données et droits à l'image de la Fondation Thierno Ahmad Barro.",
        body,
        "mentions-legales.html",
    )


# -------------------------------------------------------------------- 404
def render_404():
    body = """
<section class="section section--tall">
  <div class="shell notfound">
    <span class="eyebrow">Erreur 404</span>
    <h1>Cette page n'existe pas.</h1>
    <p class="lead">Le lien est peut-être erroné ou la page a été déplacée. Retournez à l'accueil
      ou explorez nos programmes.</p>
    <div class="actions-row">
      <a class="btn btn--ochre" href="index.html">Retour à l'accueil %(arrow)s</a>
      <a class="btn btn--outline" href="programmes.html">Voir les programmes</a>
    </div>
  </div>
</section>
""" % {"arrow": icon("arrow")}
    return page("404.html", "Page introuvable — Fondation Thierno Ahmad Barro",
                "La page demandée est introuvable.", body)


BUILD = [
    render_home,
    render_about,
    render_programmes,
    render_impact,
    render_agir,
    render_news,
    render_contact,
    render_legal,
    render_404,
]


