import time

def titre():
    print("==================================== LE MYSTÈRE DU LOUVRE ====================================")
    print("                            Quatre Bijoux ont disparu du Louvre.")
    time.sleep(2)
    print("                             A vous de résoudre cette enquête!")




def main():
    nom = input("Quelle est votre nom? ")

    while nom == "" or  not nom.isalpha():
        nom= input("Veuillez saisir un nom correcte dans le registre. ")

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

main()

