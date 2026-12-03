# fix_sous_titre_non_traduit.py
# Le sous-titre de la marque, INDEPENDENT SOFTWARE, fait partie du logo :
# il n'est plus traduit automatiquement. Le motif doit apparaitre
# exactement une fois, sinon rien n'est ecrit.
import sys

CHEMIN = "index.html"
AVANT = '<div class="nav-sub">INDEPENDENT SOFTWARE</div>'
APRES = '<div class="nav-sub" translate="no">INDEPENDENT SOFTWARE</div>'

with open(CHEMIN, encoding="utf-8", newline="") as f:
    texte = f.read()
n = texte.count(AVANT)
if n != 1:
    sys.exit(f"ECHEC : motif trouve {n} fois. Rien n'est ecrit.")
with open(CHEMIN, "w", encoding="utf-8", newline="") as f:
    f.write(texte.replace(AVANT, APRES))
print("OK : INDEPENDENT SOFTWARE protege de la traduction automatique.")
