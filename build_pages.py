# -*- coding: utf-8 -*-
"""Génère les pages HTML du site Fondation Thierno Ahmad Barro.

Un seul endroit pour l'en-tête (mega-menu), le pied de page et les symboles SVG,
afin que toutes les pages restent cohérentes. Exécution :

    python build_pages.py

Le site produit est 100 % statique : aucun montant, aucune donnée privée.
"""
import os
import pathlib

ROOT = pathlib.Path(__file__).parent
BASE = ""
SITE_NAME = "Fondation Thierno Ahmad Barro"
EMAIL = "contact@fondationthiernobarro.org"
PHONE = "+221 33 825 48 13"

# --------------------------------------------------------------------------- SVG
SYMBOLS = """
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></symbol>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-arrow-up-right" viewBox="0 0 24 24"><path d="M7 17 17 7M8 7h9v9"/></symbol>
<symbol id="i-chevron-down" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M3 6h18M3 12h18M3 18h18"/></symbol>
<symbol id="i-close" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-star" viewBox="0 0 24 24"><path d="M12 2.6 14.6 9l6.9.5-5.3 4.5 1.7 6.7-5.9-3.7-5.9 3.7 1.7-6.7L2.5 9.5 9.4 9z"/></symbol>
<symbol id="i-medal" viewBox="0 0 24 24"><circle cx="12" cy="9" r="6.2"/><path d="M9.1 14.4 7.6 21.6l4.4-2.5 4.4 2.5-1.5-7.2"/><path d="m12 6 1 2 2.1.3-1.5 1.5.4 2.1-2-1-2 1 .4-2.1L8.9 8.3 11 8z"/></symbol>
<symbol id="i-feather" viewBox="0 0 24 24"><path d="M20.5 3.5c-4.4 0-8.6 2.3-10.9 6.1-1.3 2.2-1.9 4.7-1.7 7.2L3.5 20.5"/><path d="M17.5 6.5c-3.7.2-7 2-9.2 4.9"/><path d="M15.8 9.6c-2.6.3-4.9 1.6-6.4 3.7"/><path d="M8 17c1.9.5 4 .1 5.6-1.1 3.5-2.6 5.4-6.5 5.9-10.6z"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="m20 6-11 11-5-5"/></symbol>
<symbol id="i-book" viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5"/></symbol>
<symbol id="i-heart-pulse" viewBox="0 0 24 24"><path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.6l-1-1a5.5 5.5 0 0 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/><path d="M3.5 10.5h3l1.5-2 2 4 1.5-2h3"/></symbol>
<symbol id="i-wheat" viewBox="0 0 24 24"><path d="M12 22V9"/><path d="M12 9c0-3 2-5 4-5 0 3-2 5-4 5zm0 0c0-3-2-5-4-5 0 3 2 5 4 5z"/><path d="M12 14c0-3 2-5 4-5 0 3-2 5-4 5zm0 0c0-3-2-5-4-5 0 3 2 5 4 5z"/></symbol>
<symbol id="i-hand-heart" viewBox="0 0 24 24"><path d="M12 8.5a2.5 2.5 0 0 1 5 0c0 2.5-5 5-5 5s-5-2.5-5-5a2.5 2.5 0 0 1 5 0z"/><path d="M2 15.5l4 2 3-1.5 6 2.5 7-3"/><path d="M18 13.5l4-1.5"/></symbol>
<symbol id="i-users" viewBox="0 0 24 24"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></symbol>
<symbol id="i-scale" viewBox="0 0 24 24"><path d="M12 3v18M5 7h14M7 7l-3 7h6zM17 7l-3 7h6zM8 21h8"/></symbol>
<symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.4"/></symbol>
<symbol id="i-compass" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="m16 8-2.5 6.5L7 17l2.5-6.5z"/></symbol>
<symbol id="i-chart" viewBox="0 0 24 24"><path d="M3 3v18h18"/><path d="M7 15l4-5 3 3 5-7"/></symbol>
<symbol id="i-file" viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/></symbol>
<symbol id="i-lock" viewBox="0 0 24 24"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></symbol>
<symbol id="i-mail" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m3 6 9 7 9-7"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="i-map" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-quote" viewBox="0 0 24 24"><path d="M9 7H5a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h2v3H5"/><path d="M21 7h-4a2 2 0 0 0-2 2v4a2 2 0 0 0 2 2h2v3h-2"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M20.8 5.6a5.5 5.5 0 0 0-7.8 0L12 6.6l-1-1a5.5 5.5 0 0 0-7.8 7.8L12 22l8.8-8.6a5.5 5.5 0 0 0 0-7.8z"/></symbol>
<symbol id="i-community" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a15 15 0 0 1 0 18M12 3a15 15 0 0 0 0 18"/></symbol>
"""

ICONS = """
<svg class="svg-sprite" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden">%s</svg>
""" % SYMBOLS


def icon(name, cls="icon"):
    return '<svg class="%s" aria-hidden="true" focusable="false"><use href="#i-%s"></use></svg>' % (cls, name)


# ------------------------------------------------------------------ NAVIGATION
# Chaque entrée : (libellé, url, groupe, description, boîte visuelle)
NAV = [
    {
        "label": "La Fondation",
        "href": "a-propos.html",
        "cols": 3,
        "groups": [
            ("Identité", [
                ("Qui sommes-nous", "a-propos.html", "Mission, objectifs, statut reconnu d'utilité publique"),
                ("Notre histoire", "a-propos.html#histoire", "L'œuvre familiale depuis 1894"),
                ("Vision et valeurs", "a-propos.html#vision", "Ce que nous poursuivons"),
            ]),
            ("Le cadre", [
                ("Gouvernance", "a-propos.html#gouvernance", "Conseil, bureau et comités"),
                ("Notre équipe", "a-propos.html#equipe", "Les visages du terrain"),
                ("Nos partenaires", "a-propos.html#partenaires", "Ministères, collectivités, ONG"),
            ]),
            ("Le renouveau", [
                ("Diagnostic et expérience", "renouveau.html#diagnostic", "Ce que l'état des lieux a mis au jour"),
                ("Nouvelles approches", "renouveau.html#approches", "Nourrir, soigner, éduquer, préserver"),
                ("Réorganisation stratégique", "renouveau.html#gouvernance", "Une gouvernance qui rend compte"),
            ]),
        ],
        "all": ("Découvrir la Fondation", "a-propos.html"),
        "promo": ("photos/portrait-thierno.jpg", "La Fondation", "Une œuvre<br>familiale", "Mbour · Sénégal"),
    },
    {
        "label": "Programmes",
        "href": "programmes.html",
        "cols": 3,
        "groups": [
            ("Nos domaines", [
                ("Éducation et formation", "programmes.html#education", "Daaras modernes et qualification professionnelle"),
                ("Santé et hygiène", "programmes.html#sante", "Accès aux soins, hygiène dans les daaras"),
                ("Sécurité alimentaire", "programmes.html#nutrition", "Alimentation et nutrition des apprenants"),
                ("Assistance humanitaire", "programmes.html#humanitaire", "Aide aux personnes les plus exposées"),
            ]),
            ("Nos programmes", [
                ("Projet D.E.F.I.", "programmes.html#defi", "Daara d'excellence et de formation pour l'insertion"),
                ("D.E.F.I. FITE", "programmes.html#fite", "Insertion des jeunes par l'apprentissage"),
                ("D.E.F.I. Genre", "programmes.html#genre", "Autonomisation des filles et des femmes"),
                ("Renforcer les capacités", "agir.html#partenaires", "Partenariats et mécénat de compétences"),
            ]),
            ("Campagnes", [
                ("Campagne en cours — Ziarra", "campagne.html", "Dépistage de l'hypertension, du diabète et de la prostate"),
                ("Le parcours de dépistage", "campagne.html#parcours", "Six étapes, un même conseil"),
                ("Le suivi après campagne", "campagne.html#apres", "Le suivi fait partie de la campagne"),
            ]),
        ],
        "all": ("Tous les programmes", "programmes.html"),
        "promo": ("photos/gal-formation-plomberie-3.jpg", "Formation", "Apprendre<br>un métier", "Jeunes en qualification"),
    },
    {
        "label": "Impact",
        "href": "impact.html",
        "cols": 3,
        "groups": [
            ("Ce que nous installons", [
                ("Une mesure avant tout", "impact.html#methode", "Décrire ce que nous faisons, sans promesse"),
                ("Traçabilité", "impact.html#tracabilite", "Des dépenses documentées et vérifiables"),
                ("Éthique et consentement", "impact.html#ethique", "Protection des enfants et des personnes vulnérables"),
            ]),
            ("Galerie", [
                ("Ateliers et réunions", "impact.html#galerie", "Travail avec les ministères et partenaires"),
                ("Formations professionnelles", "impact.html#galerie", "Images des parcours de qualification"),
                ("Visites de santé", "impact.html#galerie", "Dépistage et sensibilisation"),
            ]),
        ],
        "all": ("Voir l'impact et la galerie", "impact.html"),
        "promo": ("photos/gal-sante-3.jpg", "Santé", "Aller<br>vers les gens", "Visites médicales"),
    },
    {
        "label": "Agir",
        "href": "agir.html",
        "cols": 3,
        "groups": [
            ("Soutenir", [
                ("Faire un don", "agir.html#don", "Soutenir les programmes de la Fondation"),
                ("Parrainer un apprenant", "agir.html#parrainage", "Accompagner un jeune vers un métier"),
                ("Bénévolat", "agir.html#benevolat", "Donner du temps et de l'expertise"),
            ]),
            ("S'associer", [
                ("Mécénat d'entreprise", "agir.html#partenaires", "Associer une entreprise à nos programmes"),
                ("Partenariat institutionnel", "agir.html#partenaires", "Conventions et cofinancements"),
                ("Nous contacter", "contact.html", "Écrire à la Fondation"),
            ]),
        ],
        "all": ("Agir avec la Fondation", "agir.html"),
        "promo": ("photos/home-hero-main.jpg", "Soutenir", "Éducation<br>pour tous", "Agir avec nous"),
    },
    {
        "label": "Actualités",
        "href": "actualites.html",
        "cols": 1,
        "groups": [
            ("Communiqués", [
                ("Communiqué de la relance", "actualites.html#relance", "Une nouvelle étape pour la Fondation"),
                ("Rapport annuel", "actualites.html#rapport", "Redevabilité et transparence"),
            ]),
            ("Documents", [
                ("Mentions légales et statut", "mentions-legales.html", "Décret, accord de siège, contact"),
                ("Confidentialité", "mentions-legales.html#confidentialite", "Protection des données et des images"),
            ]),
        ],
        "all": ("Toutes les actualités", "actualites.html"),
        "promo": ("photos/gal-atelier-3.jpg", "Transparence", "Ce que nous<br>publions", "Documents publics"),
    },
]

PLAIN = [("Contact", "contact.html")]


def nav_html(current):
    items = []
    for entry in NAV:
        is_current = current == entry["href"]
        groups = ""
        for gname, links in entry["groups"]:
            groups += '<div class="nav__col"><span class="nav__group">%s</span><ul class="nav__list">' % gname
            for label, href, desc in links:
                groups += (
                    '<li><a href="%s" role="menuitem"><strong>%s</strong><span>%s</span></a></li>'
                    % (href, label, desc)
                )
            groups += '</ul></div>'
        groups += '<a class="nav__all" href="%s" role="menuitem"><strong>%s</strong>%s</a>' % (
            entry["all"][1], entry["all"][0], icon("arrow"))
        img, em, strong, sub = entry["promo"]
        panel_cls = "nav__panel nav__panel--sm" if entry["cols"] == 1 else "nav__panel"
        # largeur du panneau selon le contenu de la rubrique
        PANEL_SIZE = {"Programmes": "wide", "La Fondation": "medium",
                      "Impact": "medium", "Agir": "medium", "Actualités": "standard"}
        panel_size = entry.get("panel") or PANEL_SIZE.get(entry["label"], "medium")
        n_groups = len(entry["groups"])
        links_cls = "nav__links" 
        NAV_SHORT = {"La Fondation": "Fondation"}
        nav_label = NAV_SHORT.get(entry["label"], entry["label"])
        promo = (
            '<a class="nav__promo" href="%s" tabindex="0">'
            '<img src="assets/img/%s" alt="" loading="lazy">'
            '<span class="nav__promo-body"><em>%s</em><strong>%s</strong><span>%s</span></span>'
            '</a>'
        ) % (entry["href"], img, em, strong, sub)
        items.append(
            '<div class="nav__item has-panel" data-has-panel role="none" tabindex="0">'
            '<a class="nav__link" href="%s" role="menuitem" aria-haspopup="true" aria-expanded="false" aria-label="%s"%s>%s%s</a>'
            '<div class="%s" data-panel="%s" role="menu" aria-label="%s">'
            '<div class="%s">%s</div>%s</div></div>' % (
            entry["href"],
            entry["label"],
            ' aria-current="page"' if is_current else "",
            nav_label,
            icon("chevron-down", "chev"),
            panel_cls,
            panel_size,
            entry["label"],
            links_cls,
            groups,
            promo and ('<div class="nav__column">' + promo + '</div>') or '',
        ))
    for label, href in PLAIN:
        cur = ' aria-current="page"' if current == href else ""
        items.append(
            '<div class="nav__item" role="none"><a class="nav__link" href="%s" role="menuitem"%s>%s</a></div>'
            % (href, cur, label)
        )
    return "".join(items)


def mobile_nav(current):
    out = ['<a class="mobile-link" href="index.html">Accueil %s</a>' % icon("arrow")]
    for entry in NAV:
        subs = "".join('<a href="%s">%s</a>' % (h, l) for _, links in entry["groups"] for l, h, _d in links)
        subs += '<a href="%s">%s</a>' % (entry["all"][1], entry["all"][0])
        out.append(
            '<details class="mobile-group"><summary>%s</summary><div class="mobile-sub">%s</div></details>'
            % (entry["label"], subs)
        )
    out.append('<a class="mobile-link" href="contact.html">Contact %s</a>' % icon("arrow"))
    return "".join(out)


def header_html(current):
    return f"""
<header class="site-header" data-header data-ftab-header>
  <div class="topbar" aria-label="Coordonnées">
    <div class="topbar__inner">
      <ul class="topbar__contact">
        <li><a href="mailto:contact@fondationthiernobarro.org">
          <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.4 6.4 8.6 6.3 8.6-6.3"/></svg>
          <span>contact@fondationthiernobarro.org</span></a></li>
        <li><a href="tel:+221338254813">
          <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5.2 3.8h3.1l1.5 3.9-1.9 1.4a11.2 11.2 0 0 0 5.9 5.9l1.4-1.9 3.9 1.5v3.1a2 2 0 0 1-2.2 2A16.6 16.6 0 0 1 3.2 6a2 2 0 0 1 2-2.2Z"/></svg>
          <span>+221 33 825 48 13</span></a></li>
      </ul>
      <div class="topbar__social" aria-label="Nos réseaux">
        <span class="topbar__follow">Suivez-nous&nbsp;:</span>
        <a href="https://www.facebook.com/" aria-label="Facebook" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.25-1.5 1.5-1.5H16.7V4.3c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2H7.4v3H10V21h3.5Z"/></svg></a>
        <a href="https://x.com/" aria-label="X (Twitter)" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.5 3h3.2l-7 8 8.2 10h-6.4l-5-6.1L4.7 21H1.5l7.5-8.6L1.2 3h6.6l4.5 5.6L17.5 3Zm-1.1 16h1.8L7.7 4.9H5.8L16.4 19Z"/></svg></a>
        <a href="https://www.youtube.com/" aria-label="YouTube" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4a2.5 2.5 0 0 0-1.8 1.8A26 26 0 0 0 2 12c0 1.7.1 3.4.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.3-1.4.4-3.1.4-4.8s-.1-3.4-.4-4.8ZM10 15.2V8.8L15.5 12 10 15.2Z"/></svg></a>
        <a href="https://www.instagram.com/" aria-label="Instagram" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.9"/><circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" stroke="none"/></svg></a>
      </div>
    </div>
  </div>
  <div class="shell header__inner">
    <a class="brand" href="index.html" aria-label="{SITE_NAME} — accueil">
      <span class="brand__mark">
        <img src="assets/img/logo-embleme-blanc.png" alt="" width="160" height="176">
      </span>
      <span class="brand__text">
        <span class="brand__name">Fondation<small>Thierno Ahmad Barro</small></span>
        <span class="brand__tag">Reconnue d'utilité publique · Sénégal</span>
      </span>
    </a>
    <div class="nav-slot" aria-hidden="true"></div>
    <div class="header__actions">
      <a class="header__search" href="contact.html#formulaire" aria-label="Rechercher / contacter">{icon("search")}<span>Rechercher</span></a>
      <a class="lang-switch" href="https://fondationthiernobarro.org/" hreflang="fr" lang="fr">FR</a>
      <a class="btn btn--ochre btn--sm" href="agir.html">Soutenir {icon("arrow")}</a>
      <button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="site-nav" aria-label="Ouvrir le menu">
        {icon("menu", "icon icon-menu")}{icon("close", "icon icon-close")}
      </button>
    </div>
  </div>
</header>
<nav class="nav site-nav" id="site-nav" aria-label="Navigation principale">
  {nav_html(current)}
</nav>

"""


def assistant_html():
    return """
<div class="gh" data-assistant data-delay="3000">
  <button class="gh-launcher" type="button" data-gh-launcher aria-expanded="false" aria-controls="gh-assistant" aria-label="Ouvrir l'assistante virtuelle" aria-hidden="true" tabindex="0">
    <img src="assets/img/assistant/animation.png" alt="" width="264" height="600" loading="lazy">
    <span class="gh-launcher__bubble" data-gh-bubble role="status">
      <p>Bonjour, moi c'est <strong>Aminata</strong>, l'assistante virtuelle de la Fondation. Comment puis-je vous aider&nbsp;?</p>
      <em>Cliquez pour me parler</em>
    </span>
  </button>
  <section class="gh-panel" id="gh-assistant" data-gh-panel aria-hidden="true" aria-label="Assistante virtuelle de la Fondation" hidden>
    <div class="gh-panel__figure" aria-hidden="true">
      <img data-gh-figure src="assets/img/assistant/debout.png" data-stand="assets/img/assistant/debout.png" data-read="assets/img/assistant/lit.png" data-write="assets/img/assistant/ecrit.png" data-walk="assets/img/assistant/marche.png" data-call="assets/img/assistant/repond.png" alt="" width="264" height="600" loading="lazy">
    </div>
    <div class="gh-chat">
      <header class="gh-chat__head">
        <span class="gh-chat__avatar" aria-hidden="true"><img src="assets/img/assistant/debout.png" alt="" width="26" height="59"></span>
        <span class="gh-chat__meta">
          <strong>Aminata — assistante virtuelle</strong>
          <span>Fondation Thierno Ahmad Barro</span>
        </span>
        <button class="gh-chat__close" type="button" aria-label="Fermer l'assistante">%(close)s</button>
      </header>
      <div class="gh-chat__body" data-gh-body role="log" aria-live="polite" aria-label="Conversation"></div>
      <div class="gh-chat__chips" data-gh-chips>
        <button class="gh-chip" type="button" data-q="Quels programmes proposez-vous ?">Quels programmes proposez-vous ?</button>
        <button class="gh-chip" type="button" data-q="Comment soutenir la Fondation ?">Comment soutenir la Fondation ?</button>
        <button class="gh-chip" type="button" data-q="Comment mesurez-vous votre impact ?">Comment mesurez-vous votre impact ?</button>
        <button class="gh-chip" type="button" data-q="Où se trouve la Fondation ?">Où se trouve la Fondation ?</button>
      </div>
      <form class="gh-chat__form" data-gh-form novalidate>
        <label class="sr-only" for="gh-input">Posez votre question</label>
        <input class="gh-chat__input" id="gh-input" type="text" data-gh-input placeholder="Posez votre question…" autocomplete="off" maxlength="240">
        <button class="gh-chat__send" type="submit" aria-label="Envoyer">%(send)s</button>
      </form>
      <p class="gh-chat__note">Réponses indicatives. Ne partagez pas de données sensibles. Pour un engagement, <a href="contact.html#formulaire">écrivez à la Fondation</a>.</p>
    </div>
  </section>
</div>
""" % {"close": icon("close"), "send": icon("arrow")}


def footer_html():
    return """
<footer class="site-footer footer">
  <div class="shell">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="brand" href="index.html" aria-label="%(site)s — accueil">
          <img class="footer__logo" src="assets/img/logo-banniere-blanc-cuivre.png" alt="Fondation Thierno Ahmad Barro — reconnue d'utilité publique" width="320" height="68">
        </a>
        <p class="footer__pitch">Lutter contre l'ignorance et la pauvreté, en agissant sur les facteurs qui fragilisent la vie des populations les plus démunies.</p>
        <p class="footer__sig">L'éducation ouvre tout le reste.</p>
      </div>
      <div>
        <h4>La Fondation</h4>
        <ul>
          <li><a href="a-propos.html">Qui sommes-nous</a></li>
          <li><a href="a-propos.html#histoire">Notre histoire</a></li>
          <li><a href="a-propos.html#gouvernance">Gouvernance</a></li>
          <li><a href="a-propos.html#equipe">Notre équipe</a></li>
          <li><a href="a-propos.html#partenaires">Nos partenaires</a></li>
          <li><a href="renouveau.html">Le renouveau</a></li>
          <li><a href="actualites.html">Actualités</a></li>
        </ul>
      </div>
      <div>
        <h4>Programmes</h4>
        <ul>
          <li><a href="programmes.html#defi">Projet D.E.F.I.</a></li>
          <li><a href="programmes.html#fite">D.E.F.I. FITE</a></li>
          <li><a href="programmes.html#genre">D.E.F.I. Genre</a></li>
          <li><a href="programmes.html#sante">Santé et hygiène</a></li>
          <li><a href="programmes.html#nutrition">Sécurité alimentaire</a></li>
          <li><a href="campagne.html">Campagne en cours</a></li>
          <li><a href="impact.html">Impact et galerie</a></li>
        </ul>
      </div>
      <div>
        <h4>Agir</h4>
        <ul>
          <li><a href="agir.html#don">Faire un don</a></li>
          <li><a href="agir.html#parrainage">Parrainer un apprenant</a></li>
          <li><a href="agir.html#benevolat">Bénévolat</a></li>
          <li><a href="agir.html#partenaires">Mécénat d'entreprise</a></li>
        </ul>
        <div style="margin-top:26px">
          <h4>Contact</h4>
          <div class="footer__contact">
            <a href="mailto:%(email)s">%(email)s</a>
            <a href="tel:+221338254813">%(phone)s</a>
            <span>Mbour, Sénégal</span>
          </div>
        </div>
      </div>
    </div>
    <div class="footer__bottom">
      <p>© <span data-year>2026</span> %(site)s. Tous droits réservés.</p>
      <div class="footer__legal">
        <a href="mentions-legales.html">Mentions légales</a>
        <a href="mentions-legales.html#confidentialite">Confidentialité et images</a>
        <a href="contact.html">Contact</a>
      </div>
    </div>
    <div class="footer__word" aria-hidden="true">Fondation T.A. Barro</div>
  </div>
</footer>
<button class="to-top" type="button" data-to-top aria-label="Revenir en haut de la page">%(arrow)s</button>
""" % {"site": SITE_NAME, "email": EMAIL, "phone": PHONE, "arrow": icon("arrow")}


def page(filename, title, description, body, current=None, extra_head=""):
    current = current or filename
    html = """<!doctype html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(description)s">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b1b33">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%(site)s">
<meta property="og:locale" content="fr_SN">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(description)s">
<meta property="og:image" content="assets/img/logo.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="48x48" href="assets/img/favicon-48.png">
<link rel="icon" type="image/png" sizes="64x64" href="assets/img/favicon-64.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/img/icon-192.png">
<link rel="manifest" href="assets/site.webmanifest">
<link rel="apple-touch-icon" sizes="180x180" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/Fraunces-normal-300_700-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/Inter-normal-300_700-latin.woff2" as="font" type="font/woff2" crossorigin>
<script>document.documentElement.className = document.documentElement.className.replace("no-js","js");</script>
<link rel="stylesheet" href="assets/css/fonts.css">
  <link rel="stylesheet" href="assets/css/styles.css?v=5.32">
  <link rel="stylesheet" href="assets/css/system.css?v=5.32">
  <link rel="stylesheet" href="assets/css/header-menu.css?v=5.32">
<link rel="stylesheet" href="assets/css/docs.css?v=5.32">
<link rel="stylesheet" href="assets/css/hero-motto.css?v=5.32">
<link rel="stylesheet" href="assets/css/timeline-mobile.css?v=5.32">
  <script src="assets/js/header.js?v=5.32" defer></script>
  <link rel="stylesheet" href="assets/css/assistant.css?v=5.32">
  <link rel="stylesheet" href="assets/css/brand.css?v=5.32">
<link rel="stylesheet" href="assets/css/assistant-bubble.css?v=5.32">
%(extra)s
</head>
<body class="%(bodycls)s">
<a class="skip-link" href="#main">Aller au contenu</a>
%(icons)s
%(header)s
<main id="main">
%(body)s
</main>
%(assistant)s
%(footer)s
<script src="assets/js/main.js?v=5.32" defer></script>
<script src="assets/js/assistant.js?v=5.32" defer></script>
<script>
  /* Affiche de la video selon la largeur : fichier leger sur telephone. */
  (function () {
    var v = document.querySelector('.video-block video');
    if (!v) return;
    var maj = function () {
      var petit = window.matchMedia('(max-width: 640px)').matches;
      v.setAttribute('poster', petit ? 'assets/img/video-presentation-mobile.jpg' : 'assets/img/video-presentation.jpg');
    };
    maj();
    window.addEventListener('resize', maj);
  })();
</script>
</body>
</html>
""" % {
        "title": title,
        "description": description,
        "site": SITE_NAME,
        "extra": extra_head,
        "icons": ICONS,
        "header": header_html(current),
        "body": body,
        "bodycls": "has-hero" if "hero--full" in body else "",
        "footer": footer_html(),
        "assistant": assistant_html(),
    }
    (ROOT / filename).write_text(html, encoding="utf-8")
    print("écrit :", filename)
    return html


import pages_content
import pages_extras  # noqa: E402  (le module reutilise les helpers définis ci-dessus)

pages_content.__dict__.update({
    "page": page,
    "icon": icon,
    "ICONS": ICONS,
    "EMAIL": EMAIL,
    "PHONE": PHONE,
    "SITE_NAME": SITE_NAME,
})

# Les deux pages annexes réutilisent tous les helpers ci-dessus.
pages_extras.__dict__.update(pages_content.__dict__)
for _fn in (pages_extras.render_renouveau, pages_extras.render_campagne):
    if _fn not in pages_content.BUILD:
        pages_content.BUILD.append(_fn)

if __name__ == "__main__":
    for _fn in pages_content.BUILD:
        _fn()
    print("Termine :", len(pages_content.BUILD), "pages")

