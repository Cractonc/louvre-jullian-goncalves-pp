import os
import time
from utils import chemin, charger_fichier, ecrire_json

def verifier():
    if not os.path.exists(chemin("sauvegarde.json")):
        return False

    with open(chemin("sauvegarde.json"), "r", encoding="utf-8") as f:
        if f.read().strip() == "":
            return False

    sauvegarde = charger_fichier("sauvegarde.json")

    for cle in ["detective", "contexte", "verite"]:
        if cle not in sauvegarde:
            return False

        if sauvegarde[cle] is None:
            return False

    return True

def charger():
    sauvegarde = charger_fichier("sauvegarde.json")

    detective = sauvegarde["detective"]
    contexte = sauvegarde["contexte"]
    verite = sauvegarde["verite"]

    return detective, contexte, verite


def sauvegarder(detective, contexte, verite):
    sauvegarde = {
        "detective": detective,
        "contexte": contexte,
        "verite": verite,
        "sauvegarde_le": time.strftime("%d/%m/%Y %H:%M:%S")
    }

    ecrire_json(sauvegarde, "sauvegarde.json")

def effacer():
    sauvegarde = {
        "detective": None,
        "contexte": None,
        "verite": None,
        "sauvegarde_le": None
    }

    ecrire_json(sauvegarde, "sauvegarde.json")