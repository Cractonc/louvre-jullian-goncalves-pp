from utils import charger_fichier, trier
from personnages import VISITEURS, CODES

def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        return ["I01", "I07", "I09", "I10"]
    indices = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]
    if type_affaire == "mise_en_scene":
        indices.append("I08")
    return indices

def cibles(role, verite):
    implique = []
    innocente = []
    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if verite["complice"] is not None:
            implique.append(verite["complice"])
        elif verite["coupable_principal"] is not None:
            implique.append(verite["coupable_principal"])
    elif role == "empreinte_gants" or role == "chronologie_trou":
        if verite["coupable_principal"] is not None:
            implique.append(verite["coupable_principal"])
    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if verite["innocente"] is not None:
                implique.append(verite["innocente"])
        else:
            if verite["coupable_principal"] is not None:
                implique.append(verite["coupable_principal"])
    elif role == "mise_en_scene":
        if verite["innocente"] is not None:
            implique.append(verite["innocente"])
    elif role == "alibi_solide":
        for v in VISITEURS:
            code = v[0]
            if code != verite["coupable_principal"] and code != verite["innocente"]:
                innocente.append(code)
    elif role == "faux_vol":
        for v in VISITEURS:
            innocente.append(v[0])
    return implique, innocente

def cartes_trouvees(detective, verite):
    toutes = charger_fichier("indices.json")
    resultat = []
    for code in detective["indices_trouves"]:
        for carte in toutes:
            if carte["id"] == code:
                implique, innocente = cibles(carte["role"], verite)
                carte_enrichie = {
                    "id": carte["id"],
                    "titre": carte["titre"],
                    "texte": carte["texte"],
                    "role": carte["role"],
                    "implique": implique,
                    "innocente": innocente
                }
                resultat.append(carte_enrichie)
    return resultat

def analyser(detective, verite):
    scores = {}
    for code in verite["scores_de_base"].keys():
        scores[code] = verite["scores_de_base"][code]

    cartes = cartes_trouvees(detective, verite)
    for carte in cartes:
        for code in carte["implique"]:
            if code in scores:
                scores[code] += 15
        for code in carte["innocente"]:
            if code in scores:
                scores[code] -= 20

    for code in scores.keys():
        if scores[code] < 0:
            scores[code] = 0
        elif scores[code] > 100:
            scores[code] = 100

    hypotheses = []
    classement = trier(scores)
    for code, score in classement:
        nom = CODES[code]
        if score >= 70:
            hypotheses.append("{} : très suspect — concentrez vos recherches.".format(nom))
        elif score >= 45:
            hypotheses.append("{} : suspect — à interroger en priorité.".format(nom))
        elif score <= 10:
            hypotheses.append("{} : quasiment innocenté.".format(nom))
    detective["hypotheses"] = hypotheses

    return scores

def afficher_cartes(detective, verite):
    cartes = cartes_trouvees(detective, verite)
    if len(cartes) == 0:
        print("Aucun indice découvert pour le moment.")
        return
    for carte in cartes:
        print("\n◆ {}".format(carte["titre"]))
        print("  {}".format(carte["texte"]))


def afficher_scores(scores):
    print("\nScores de suspicion (sur 100) :")
    classement = trier(scores)
    for code, score in classement:
        print("  {:<20} : {}".format(CODES[code], score))