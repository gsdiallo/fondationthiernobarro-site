"""Rendu de l'équipe : cartes cliquables + fiches (dialog) imprimées en fin de section."""
import io

p = 'pages_content.py'
s = io.open(p, encoding='utf-8').read()

start = s.index('    def membre(key, name, role, resp):')
end = s.index('    valeurs = "".join(', start)

new = '''    fiches = []

    def carte(niveau, k, name, role, resp, text, tags, ratt, etat):
        slug = ("membre-" + (k or role.lower().replace(" ", "-").replace("'", "-")))
        for a, b in (("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ô", "o"), ("û", "u"), ("ç", "c")):
            slug = slug.replace(a, b)
        if k:
            media = '<img src="assets/img/team/%s.jpg" alt="%s" loading="lazy">' % (k, name)
            fiches.append(
                '<dialog class="team-modal" id="%s" aria-labelledby="%s-t">'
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
            '<dialog class="team-modal" id="%s" aria-labelledby="%s-t">'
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

'''
s = s[:start] + new + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)

# section : ajout du bloc des fiches + script
s = io.open(p, encoding='utf-8').read()
old_sec = '''<section class="section" id="equipe">
  <div class="shell">
    %(head_team)s
    <div class="team-levels">%(equipe)s</div>
  </div>
</section>'''
new_sec = '''<section class="section" id="equipe">
  <div class="shell">
    %(head_team)s
    <div class="team-levels">%(equipe)s</div>
    <div class="team-fiches">%(equipe_fiches)s</div>
  </div>
</section>
<script src="assets/js/team-modal.js?v=%(v)s" defer></script>'''
assert old_sec in s
s = s.replace(old_sec, new_sec)
s = s.replace('        "equipe": equipe,', '        "equipe": equipe,\n        "equipe_fiches": equipe_fiches,\n        "v": ASSET_V,')
io.open(p, 'w', encoding='utf-8').write(s)
print('rendu équipe + fiches')
