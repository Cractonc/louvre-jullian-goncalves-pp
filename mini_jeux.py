from utils import charger_fichier
import random


def _charger_enigme(identifiant):
    enigmes = charger_fichier("enigmes.json")

    for enigme in enigmes:
        if enigme["id"] == identifiant :
            return enigme
    return {}


def _normaliser(texte):
    texte = texte.strip()
    texte = texte.lower()

    accents = "àâäéèêëîïôöùûüçÿ"
    lettres = "aaaeeeeiioouuucy"

    for i in range(len(accents)):
        texte = texte.replace(accents[i], lettres[i])

    return texte

def enigme_logique(detective):
    enigme = _charger_enigme("E01")

    print(enigme["titre"])
    print(enigme["question"])

    for i in range(3):
        reponse = input("Entrez le code ici : ").strip()

        if reponse == enigme["reponse"]:
            print("Bien joué , bonne réponse !")
            detective["score"] += 10
            return True

        print("Mauvaise réponse. Indice :", enigme["indice"])

    print("BOOOOM vous forcez la porte avec le pied de biche ! ")
    detective["score"] -= 10
    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")

    print(enigme["titre"])
    print(enigme["texte"])
    print("Quel mot-clé revient le plus souvent dans ce registre ?")

    for i in range(3):
        reponse = input("Hmmm Quelle est la clé ? ")

        if _normaliser(reponse) == _normaliser(enigme["reponse"]):
            detective["score"] += 10
            print("Bonne réponse !")
            return True

        detective["score"] -= 2
        print("Mauvaise réponse. Indice :", enigme["indice"])

    print("La bonne réponse était :", enigme["reponse"])
    return False

def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    type_affaire = verite["type_affaire"]

    version = None
    for v in enigme["versions"]:
        if v["type"] == type_affaire:
            version = v

    if version is None:
        return False

    print(enigme["titre"])
    print(version["question"])

    choix = version["choix"]
    for lettre, texte in choix.items():
        print(lettre + ".", texte)

    tentatives = 0
    while tentatives < 3:
        reponse = input("Votre choix (A, B ou C) : ").strip().upper()

        if reponse in choix:
            if reponse == version["bonne_reponse"]:
                detective["score"] += 10
                print("Bonne réponse !")
                return True

            tentatives += 1
            detective["score"] -= 3
            print("Mauvaise réponse.")
        else:
            print("Choix invalide.")

    print("La bonne réponse était :", version["bonne_reponse"])
    return False

def horaires(detective):
    enigme = _charger_enigme("E04")

    print(enigme["titre"])
    print("Remettez ces événements dans l'ordre chronologique en tapant leurs lettres (ex: abcdef).")

    chronologie = enigme["evenements"]
    melange = list(chronologie)
    random.shuffle(melange)

    lettres = "abcdef"
    for i in range(len(melange)):
        print(lettres[i] + ")", melange[i]["evenement"])

    ordre_correct = ""
    for ev in chronologie:
        for i in range(len(melange)):
            if melange[i] == ev:
                ordre_correct += lettres[i]

    for i in range(3):
        reponse = input("Ordre chronologique : ").strip().lower()

        if reponse == ordre_correct:
            detective["score"] += 10
            print("Chronologie validée :")
            for ev in chronologie:
                print(ev["heure"], "-", ev["evenement"])
            return True

        detective["score"] -= 3
        print("Mauvaise réponse. Indice :", enigme["indice"])

    print("Voici la chronologie correcte :")
    for ev in chronologie:
        print(ev["heure"], "-", ev["evenement"])

    return False