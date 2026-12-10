"""Équipe : postes renommés depuis la feuille de route + fiche au clic.

- « Directeur exécutif » devient « Administrateur ».
- Chaque carte ouvre une fiche (dialog) : fonction, mission, périmètre, et
  pour l'administration/personnel, l'état de nomination lié à la relance.
- Aucun montant.
"""
import io

p = 'pages_content.py'
s = io.open(p, encoding='utf-8').read()

# 1) Table des niveaux : ajout du détail de fiche pour chaque poste.
start = s.index('EQUIPE_NIVEAUX = [')
end = s.index(']\n\n\n', start) + 2
new_table = '''# Équipe par niveaux (feuille de route) — un seul poste nominatif : le Président.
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
     "exécutent les décisions du conseil et assurent la coordination courante.",
     [(None, "Vice-président", None, "Remplace le président et préside en son absence",
       "Suppléance du président, coordination de l'ordre du jour et suivi des décisions.",
       ["Suppléance", "Ordre du jour"], "Présidence", "À pourvoir"),
      (None, "Secrétaire général", None, "Procès-verbaux, courriers et archives",
       "Tient les procès-verbaux du conseil et du bureau, gère les courriers et conserve les archives.",
       ["Procès-verbaux", "Courriers", "Archives"], "Conseil d'administration", "À pourvoir"),
      (None, "Trésorier", None, "Comptes, budget et contrôle des dépenses",
       "Tient les comptes, prépare le budget et contrôle les dépenses avant visa du bureau.",
       ["Budget", "Comptes", "Contrôle des dépenses"], "Bureau", "À pourvoir"),
      (None, "Administrateur", None, "Coordination détaillée de l'action de la Fondation",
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


'''
s = s[:start] + new_table + s[end:]
io.open(p, 'w', encoding='utf-8').write(s)
print('table mise à jour')
