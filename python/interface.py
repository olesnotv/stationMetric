"""Menu de lancement provisoire des traitements existants."""
from donnees import extraire_prix
from fonctions_hugo import afficher_statistiques_prix


def menu_principal():
    while True:
        print("\n1 - Extraire les prix\n2 - Afficher les statistiques\n0 - Quitter")
        choix = input("Votre choix : ")
        if choix == "1":
            extraire_prix()
        elif choix == "2":
            try:
                afficher_statistiques_prix()
            except FileNotFoundError:
                print("Effectuez d'abord l'extraction des prix (option 1).")
        elif choix == "0":
            break
        else:
            print("Choix invalide.")
