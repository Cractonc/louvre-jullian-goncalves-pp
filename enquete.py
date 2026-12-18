from personnages import VISITEURS, EMPLOYES
import random
from utils import charger_fichier

def trouver_personne(code):
    for personne in VISITEURS:
        if personne[0] == code:
            return "visiteur", personne[1], personne[2]

    for personne in EMPLOYES:
        if personne[0] == code:
            return "employe", personne[1], personne[2]

    return None,None,None


def interroger(detective, code, verite, contexte):
    categorie, nom, role = trouver_personne(code)

    if categorie is None:
        print("Personnage introuvable.")
        return

    temoignages = charger_fichier("temoignages.json")

    for personne in temoignages:
        if personne["code"] == code:

            if code == verite["coupable_principal"] or code == verite["complice"]:
                temoignage = random.choice(personne["coupable"])
                attitude = "nerveux"
            else:
                temoignage = random.choice(personne["innocent"])
                attitude = "calme"

            if random.randint(1, 10) <= 3:
                if attitude == "nerveux":
                    attitude = "calme"
                else:
                    attitude = "nerveux"

            print(nom, "-", role)
            print("Témoignage :", temoignage)
            print("Attitude :", attitude)

            if code not in contexte["interroges"]:
                contexte["interroges"].append(code)
                detective["score"] += 5

            if categorie == "visiteur":
                if code not in detective["suspects_identifies"]:
                    detective["suspects_identifies"].append(code)

            return