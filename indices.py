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