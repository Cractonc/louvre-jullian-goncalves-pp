from utils import charger_fichier

def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    personnages = []
    for i in donnees:
        personnages.append((i["code"], i["nom"], i["role"]))
    return tuple(personnages)

VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")

CODES = {}
for j in VISITEURS + EMPLOYES:
    CODES[j[0]] = j[1]