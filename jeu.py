import random
from utils import charger_fichier, ecrire_json, noter_au_journal
from personnages import VISITEURS, EMPLOYES, CODES
from indices import choisir_indices, afficher_cartes, analyser, afficher_scores
from mini_jeux import enigme_logique, mots_cles, incoherence, horaires
from enquete import interroger, trouver_personne
from sauvegarde import verifier, charger, sauvegarder


def entrer():
    input("\nAppuyez sur Entrée pour continuer...")


def _generer_partie():
    types = ["voleur_unique", "voleur_complice", "mise_en_scene", "faux_vol"]
    type_affaire = random.choice(types)

    codes_visiteurs = []
    for v in VISITEURS:
        codes_visiteurs.append(v[0])

    codes_employes = []
    for e in EMPLOYES:
        codes_employes.append(e[0])

    if type_affaire == "faux_vol":
        coupable_principal = None
    else:
        coupable_principal = random.choice(codes_visiteurs)

    if type_affaire == "voleur_complice":
        complice = random.choice(codes_employes)
    else:
        complice = None

    if type_affaire == "mise_en_scene":
        autres_visiteurs = []
        for code in codes_visiteurs:
            if code != coupable_principal:
                autres_visiteurs.append(code)
        innocente = random.choice(autres_visiteurs)
    else:
        innocente = None

    objets = charger_fichier("objets_voles.json")
    vol_au_depart = 0
    for objet in objets:
        vol_au_depart += objet["valeur_estimee"]

    scores_de_base = {}
    for code in codes_visiteurs + codes_employes:
        scores_de_base[code] = random.randint(5, 30)

    verite = {
        "coupable_principal": coupable_principal,
        "complice": complice,
        "type_affaire": type_affaire,
        "innocente": innocente,
        "vol_au_depart": vol_au_depart,
        "scores_de_base": scores_de_base
    }

    ecrire_json(verite, "verite_partie.json")
    return verite


def _afficher_etat(detective, verite):
    print("\n--- État de l'enquête (Chapitre {}) ---".format(detective["chapitre"]))
    print("Score du détective : {}".format(detective["score"]))

    noms_suspects = []
    for code in detective["suspects_identifies"]:
        if code in CODES:
            noms_suspects.append(CODES[code])

    if len(noms_suspects) == 0:
        texte_suspects = "aucun"
    else:
        texte_suspects = ", ".join(noms_suspects)

    print("Suspects identifiés ({}/{}) : {}".format(len(detective["suspects_identifies"]), len(VISITEURS), texte_suspects))

    indices_disponibles = choisir_indices(verite["type_affaire"])
    if len(detective["indices_trouves"]) == 0:
        texte_indices = "aucun"
    else:
        texte_indices = ", ".join(detective["indices_trouves"])

    print("Indices trouvés ({}/{}) : {}".format(len(detective["indices_trouves"]), len(indices_disponibles), texte_indices))


def _relever_indice(detective, code, verite):
    disponibles = choisir_indices(verite["type_affaire"])
    if code in disponibles and code not in detective["indices_trouves"]:
        detective["indices_trouves"].append(code)
        print("[+ Indice {} ajouté à votre dossier]".format(code))


def _chapitre1(detective, contexte, verite):
    print("\n============================================================")
    print("CHAPITRE 1 — DÉCOUVERTE DU VOL")
    print("============================================================")
    print("Paris, 8 h 05. Une nuit froide de mars vient de s'achever.")
    print("Le téléphone sonne : le directeur du musée du Louvre est au bout du fil.")
    print("« Détective {}, il faut venir immédiatement ! Cette nuit, la Galerie d'Apollon a été dérobée. Quatre pièces majeures ont disparu. »".format(detective["nom"]))

    objets = charger_fichier("objets_voles.json")
    print("\nListe des pièces disparues :")
    for objet in objets:
        print("  {} — {} (vitrine {}, {}) : {} €".format(
            objet["id"],
            objet["nom"],
            objet["vitrine"],
            objet["emplacement"],
            objet["valeur_estimee"]
        ))

    print("\nValeur totale estimée : {} €".format(verite["vol_au_depart"]))
    print("Vous gagnez la Galerie d'Apollon : quatre vitrines vides, un sas d'alarme neutralisé et un personnel sous le choc. L'enquête commence.")

    noter_au_journal("Chapitre 1 terminé : découverte du vol par le détective {}.".format(detective["nom"]))
    detective["chapitre"] = 2
    entrer()


def _chapitre2(detective, contexte, verite):
    print("\n============================================================")
    print("CHAPITRE 2 — INSPECTION DE LA SCÈNE")
    print("============================================================")
    print("La scène est bouclée, rubalises déployées. Vous examinez les vitrines :")
    print("les serrures V12, V14, V16 et V18 présentent des micro-rayures récentes,")
    print("et le système d'alarme a été neutralisé de 23 h 52 à 00 h 01.")

    _relever_indice(detective, "I01", verite)

    print("Seule une personne connaissant le code de maintenance a pu agir ainsi.")
    print("Le directeur vous confie les accès : « Ouvrez la salle des caméras pour consulter les enregistrements de la nuit. »\n")

    reussi = enigme_logique(detective)
    if reussi:
        print("La salle des caméras est ouverte avec le code. Les images sont copiées pour analyse.")
    else:
        print("La porte a été forcée. Les images des caméras sont tout de même copiées pour analyse.")

    noter_au_journal("Chapitre 2 terminé : inspection de la scène (énigme logique : {}).".format(reussi))
    detective["chapitre"] = 3
    entrer()


def _chapitre3(detective, contexte, verite):
    print("\n============================================================")
    print("CHAPITRE 3 — INTERROGATOIRES")
    print("============================================================")
    print("Sept visiteurs étaient présents au musée durant la nuit :")
    for v in VISITEURS:
        print("  {} — {} ({})".format(v[0], v[1], v[2]))

    print("\nCinq employés étaient de service :")
    for e in EMPLOYES:
        print("  {} — {} ({})".format(e[0], e[1], e[2]))

    print("\nInterrogez les personnes une à une. Tapez un code (V01 à V07, E01 à E05), 'aide' pour rappeler la liste, ou 'suite' pour passer au chapitre suivant.")

    while True:
        saisie = input("\nCode : ").strip()
        if saisie.lower() == "suite":
            break
        elif saisie.lower() == "aide":
            print("Visiteurs : V01 à V07. Employés : E01 à E05.")
        else:
            code = saisie.upper()
            categorie, nom, role = trouver_personne(code)
            if categorie is None:
                print("Code inconnu. Tapez un code valide (V01 à V07, E01 à E05), 'aide' ou 'suite'.")
            else:
                interroger(detective, code, verite, contexte)

    print("\nAvant de quitter le musée, un gardien vous remet le registre de nuit retrouvé sur une clé USB dans le bureau de la sécurité.")
    _relever_indice(detective, "I03", verite)

    print()
    reussi = mots_cles(detective)
    if reussi:
        _relever_indice(detective, "I04", verite)
    else:
        print("Le registre de nuit reste inexploitable.")

    if "I05" in choisir_indices(verite["type_affaire"]):
        print("En recoupant les déclarations, vous repérez une contradiction nette.")
        _relever_indice(detective, "I05", verite)

    noter_au_journal("Chapitre 3 terminé : {} personne(s) interrogée(s).".format(len(contexte["interroges"])))
    detective["chapitre"] = 4
    entrer()


def _chapitre4(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 4 - ANALYSE DES INDICES")
    print("==============================================================")

    print("Le laboratoire et le service vidéo rendent leurs conclusions :")

    _relever_indice(detective, "I02", verite)
    _relever_indice(detective, "I06", verite)

    if verite["type_affaire"] == "mise_en_scene":
        _relever_indice(detective, "I08", verite)

    afficher_cartes(detective, verite)

    print("Examinez les incohérences dans le dossier.")

    incoherence(detective, verite)

    scores = analyser(detective, verite)

    afficher_scores(scores)

    noter_au_journal("Chapitre 4 : analyse des indices terminée.")

    detective["chapitre"] = 5

def _chapitre5(detective, contexte, verite):
    print("==============================================================")
    print("CHAPITRE 5 - RECONSTITUTION CHRONOLOGIQUE")
    print("==============================================================")

    print("Reconstituez le déroulement des événements de la nuit.")

    reussi = horaires(detective)

    if reussi:
        _relever_indice(detective, "I07", verite)

        if verite["type_affaire"] == "faux_vol":
            _relever_indice(detective, "I09", verite)
    else:
        print("Aucun nouvel indice n'a été découvert.")

    afficher_cartes(detective, verite)

    noter_au_journal("Chapitre 5 terminé : chronologie réussie : {}.".format(reussi))

    detective["chapitre"] = 6

    entrer()

def debuter_enquete(detective):
    reprise = False

    if verifier():
        choix = input("Une sauvegarde existe. Voulez-vous reprendre la partie ? (o/n) : ").strip().lower()

        while choix != "o" and choix != "n":
            choix = input("Veuillez répondre par 'o' ou 'n' : ").strip().lower()

        if choix == "o":
            detective, contexte, verite = charger()
            reprise = True

            print("\nReprise de l'enquête pour le détective {}.".format(detective["nom"]))
            _afficher_etat(detective, verite)
            entrer()

    if not reprise:
        verite = _generer_partie()
        contexte = {"interroges": []}
        noter_au_journal("Nouvelle enquête lancée par le détective {}.".format(detective["nom"]))

    if detective["chapitre"] == 1:
        _chapitre1(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 2:
        _chapitre2(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 3:
        _chapitre3(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 4:
        _chapitre4(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    if detective["chapitre"] == 5:
        _chapitre5(detective, contexte, verite)
        sauvegarder(detective, contexte, verite)

    print("\nProgression sauvegardée (Chapitre {} atteint).".format(detective["chapitre"]))