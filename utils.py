import json

def chemin(nom):
    return "data/" + nom

def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        donnees = json.load(f)
    return donnees

def ecrire_json(donnees, nom):
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

def noter_au_journal(message):
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as f:
        f.write(message + "\n")

def remplacer_rapport(contenu):
     with open(chemin("rapport_final.txt"),"w", encoding = "utf-8") as f:
         f.write(contenu)

def trier(scores):
    liste = list(scores.items())

    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[i][1]:
                liste[i], liste[j] = liste[j], liste[i]

    return liste