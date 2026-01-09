
from chapitre_1 import lancer_chapitre_1
from chapitre_2 import lancer_chapitre_2
from chapitre_3 import lancer_chapitre_3
from chapitre_4 import match_quidditch

from utils.input_utils import load_fichier


def main():
    joueur = None

    maisons = {
        "Gryffondor": 1,
        "Serpentard": 12,
        "Poufsouffle": 6,
        "Serdaigle": 0
    }

    equipes = load_fichier("data/equipes_quidditch.json")

    while True:
        choix = afficher_menu()

        if choix == 1:
            joueur = lancer_chapitre_1()

        elif choix == 2:
            if joueur is None:
                print(" Fais d’abord le chapitre 1")
            else:
                joueur = lancer_chapitre_2(joueur)

        elif choix == 3:
            if joueur is None:
                print(" Fais d’abord le chapitre 1")
            else:
                joueur, maisons = lancer_chapitre_3(joueur, maisons)

        elif choix == 4:
            if joueur is None or "Maison" not in joueur:
                print(" Tu dois avoir une maison")
            else:
                match_quidditch(joueur, maisons, equipes)

        elif choix == 5:
            print("👋 Au revoir")
            break

        else:
            print("Choix invalide")


if __name__ == "__main__":
    main()