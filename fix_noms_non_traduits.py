# fix_noms_non_traduits.py
# Empeche la traduction automatique (Chrome, Google Traduction) des noms de
# marque : WHITELIFE STUDIO, JAMPROOF, l'icone JAM et la devise
# SIMPLE. USEFUL. PROOF. Le reste de la page reste traduisible.
# Chaque motif doit apparaitre exactement une fois, sinon rien n'est ecrit.
import sys

CHEMIN = "index.html"
MODIFS = [
    ('<div class="logo">WHITELIFE STUDIO</div>',
     '<div class="logo" translate="no">WHITELIFE STUDIO</div>'),
    ('<h1 class="hero-title">SIMPLE.',
     '<h1 class="hero-title" translate="no">SIMPLE.'),
    ('<div class="app-icon-text">JAM</div>',
     '<div class="app-icon-text" translate="no">JAM</div>'),
    ('<div class="app-name">JAMPROOF</div>',
     '<div class="app-name" translate="no">JAMPROOF</div>'),
    ('© 2026 WHITELIFE STUDIO ·',
     '© 2026 <span translate="no">WHITELIFE STUDIO</span> ·'),
]

with open(CHEMIN, encoding="utf-8", newline="") as f:
    texte = f.read()
for avant, apres in MODIFS:
    n = texte.count(avant)
    if n != 1:
        sys.exit(f"ECHEC : motif trouve {n} fois : {avant!r}. Rien n'est ecrit.")
    texte = texte.replace(avant, apres)
with open(CHEMIN, "w", encoding="utf-8", newline="") as f:
    f.write(texte)
print("OK : 5 noms proteges de la traduction automatique.")
