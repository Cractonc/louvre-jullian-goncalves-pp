from personnages import VISITEURS, EMPLOYES

def trouver_personne(code):
    for personne in VISITEURS:
        if personne[0] == code:
            return "visiteur", personne[1], personne[2]

    for personne in EMPLOYES:
        if personne[0] == code:
            return "employe", personne[1], personne[2]

    return None, None, None