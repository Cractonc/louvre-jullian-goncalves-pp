from utils import charger_fichier

def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    personnages = []
    for i in donnees:
        personnages.append((i["code"], i["nom"], i["role"]))
    return tuple(personnages)