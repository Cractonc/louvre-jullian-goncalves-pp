import time
from jeu import debuter_enquete

def titre():
    print("==================================== LE MYSTÈRE DU LOUVRE ====================================")
    print("                            Quatre Bijoux ont disparu du Louvre.")
    time.sleep(2)
    print("                             A vous de résoudre cette enquête!")




def main():
    nom = input("Quel est votre nom ? ").strip()
    while nom == "":
        nom = input("Veuillez saisir un nom non vide dans le registre : ").strip()

    detective = {
        "nom": nom,
        "chapitre": 1,
        "score": 0,
        "suspects_identifies": [],
        "indices_trouves": []
    }
    titre()
    time.sleep(1.5)
    print("Bonne chance à vous Inspecteur",nom)
    debuter_enquete(detective)

if __name__ == "__main__":
    main()

