#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fix_site_ios.py — 26 novembre 2026

Le site vitrine annoncait JamProof comme une app Android seule, avec un badge
"COMING SOON . PLAY STORE". L'app est desormais soumise a l'App Store, et
l'URL d'assistance declaree dans App Store Connect pointe sur ce site : un
acheteur iPhone qui la suit pour se rassurer y trouvait son app annoncee chez
le concurrent, et rien chez Apple.

TROIS MODIFICATIONS
-------------------
1. la description nomme les deux plateformes ;
2. l'etiquette ANDROID devient IPHONE + ANDROID ;
3. le badge nomme les deux boutiques.

"COMING SOON" EST CONSERVE, ET C'EST VOULU
------------------------------------------
L'app est en examen, pas publiee. Ecrire "disponible" serait faux, et un
visiteur qui cliquerait ne trouverait rien. Le badge se changera le jour de la
publication manuelle — une ligne.

Echoue proprement : chaque motif doit apparaitre exactement une fois, sinon
rien n'est ecrit.
"""

import os
import sys

CIBLE = 'index.html'

REMPLACEMENTS = [
    (
        'GPS traffic evidence report &middot; Android',
        'GPS traffic evidence report &middot; iPhone &amp; Android',
    ),
    (
        '<span class="tag">ANDROID</span>',
        '<span class="tag">IPHONE</span>\n          <span class="tag">ANDROID</span>',
    ),
    (
        '<div class="app-badge badge-soon">COMING SOON &middot; PLAY STORE</div>',
        '<div class="app-badge badge-soon">COMING SOON &middot; APP STORE &amp; PLAY STORE</div>',
    ),
]

# Variantes sans entite HTML : le fichier peut porter le point median brut.
VARIANTES = [
    (
        'GPS traffic evidence report · Android',
        'GPS traffic evidence report · iPhone & Android',
    ),
    (
        '<span class="tag">ANDROID</span>',
        '<span class="tag">IPHONE</span>\n          <span class="tag">ANDROID</span>',
    ),
    (
        '<div class="app-badge badge-soon">COMING SOON · PLAY STORE</div>',
        '<div class="app-badge badge-soon">COMING SOON · APP STORE &amp; PLAY STORE</div>',
    ),
]


def choisir(contenu):
    """Renvoie la liste de remplacements dont tous les motifs sont presents
    exactement une fois. Aucune ecriture si aucune ne convient."""
    for nom, liste in (('entites HTML', REMPLACEMENTS), ('caracteres bruts', VARIANTES)):
        if all(contenu.count(a) == 1 for a, _ in liste):
            print('Motifs trouves : %s' % nom)
            return liste
    return None


def main():
    if not os.path.isfile(CIBLE):
        print('ECHEC : %s introuvable.' % CIBLE)
        print('Lancer le script depuis ~/Dev/whitelife-studio.')
        return 1

    with open(CIBLE, 'r', encoding='utf-8', newline='') as f:
        contenu = f.read()

    liste = choisir(contenu)
    if liste is None:
        print('ECHEC : les trois motifs ne sont pas tous presents exactement une fois.')
        for a, _ in REMPLACEMENTS:
            print('  %d x  %s' % (contenu.count(a), a[:60]))
        print('Aucune ecriture.')
        return 1

    nouveau = contenu
    for avant, apres in liste:
        nouveau = nouveau.replace(avant, apres)

    with open(CIBLE, 'w', encoding='utf-8', newline='') as f:
        f.write(nouveau)

    print('OK : %s' % CIBLE)
    print('  description  -> iPhone & Android')
    print('  etiquettes   -> IPHONE + ANDROID')
    print('  badge        -> COMING SOON . APP STORE & PLAY STORE')
    print('')
    print('Verification :')
    print('  grep -n "COMING SOON\\|iPhone\\|IPHONE" index.html')
    return 0


if __name__ == '__main__':
    sys.exit(main())
