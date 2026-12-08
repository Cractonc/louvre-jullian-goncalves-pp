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
    print(enigme["indice"])

    for i in range(3):
        reponse = input("Entrez le code ici : ")

        if reponse == enigme["reponse"]:
            print("Bien joué , bonne réponse !")
            detective["score"] += 10
            return True

        print("Mauvaise réponse.")

    print("BOOOOM vous forcez la porte avec le pied de biche ! ")
    detective["score"] -= 10
    return False

def mots_cles(detective):
    enigme = _charger_enigme("E02")

    print(enigme["titre"])
    print(enigme["question"])
    print(enigme["indice"])

    for i in range(3):
        reponse = input("Hmmm Quelle est la clé ? ")

        if _normaliser(reponse) == _normaliser(enigme["reponse"]):
            detective["score"] += 10
            print("Bonne réponse !")
            return True

        detective["score"] -= 2
        print("Mauvaise réponse.")

    print("La bonne réponsen était :", enigme["reponse"])
    return False

def incoherence(detective, verite):
    enigme = _charger_enigme("E03")
    type_affaire = verite["type_affaire"]

    if type_affaire not in enigme["versions"]:
        return False

    version = enigme["versions"][type_affaire]

    print(enigme["titre"])
    print(version["question"])

    choix = version["choix"]

    for i in range(len(choix)):
        print(i + 1, "-", choix[i])

    tentatives = 0

    while tentatives < 3:
        reponse = input("Votre choix : ")

        if reponse.isdigit():
            numero = int(reponse)

            if 1 <= numero <= len(choix):
                if choix[numero - 1] == version["reponse"]:
                    detective["score"] += 10
                    print("Bonne réponse !")
                    return True

                tentatives += 1
                detective["score"] -= 3
                print("Mauvaise réponse.")
            else:
                print("Choix invalide.")
        else:
            print("Choix invalide.")

    print("La bonne réponse était :", version["reponse"])
    return False

def horaires(detective):
    enigme = _charger_enigme("E04")

    print(enigme["titre"])
    print(enigme["question"])

    chronologie = enigme["reponse"]
    evenements = list(chronologie)

    random.shuffle(evenements)

    for i in range(len(evenements)):
        print(i + 1, "-", evenements[i])

    ordre_correct = []

    for evenement in chronologie:
        for i in range(len(evenements)):
            if evenement == evenements[i]:
                ordre_correct.append(str(i + 1))

    for i in range(3):
        reponse = input("Entrez les numéros dans l'ordre : ")
        ordre = reponse.split()

        if ordre == ordre_correct:
            detective["score"] += 10
            print("Bien joué  !")

            for evenement in chronologie:
                print(evenement)

            return True

        detective["score"] -= 3
        print("Mauvaise réponse :/")

    print("Voici l'ordre correcte :")

    for evenement in chronologie:
        print(evenement)

    return False