from chapitres.chapitre_1 import lancer_chapitre_1
from chapitres.chapitre_2 import lancer_chapitre_2
from chapitres.chapitre_3 import lancer_chapitre_3
from chapitres.chapitre_4 import lancer_chapitre_4

def demarrer_jeu():
    maisons_points = {"Gryffondor": 0, "Serpentard": 0, "Poufsouffle": 0, "Serdaigle": 0}
    mon_sorcier = lancer_chapitre_1()
    mon_sorcier = lancer_chapitre_2(mon_sorcier)
    mon_sorcier, maisons_points = lancer_chapitre_3(mon_sorcier, maisons_points)
    mon_sorcier, maisons_points = lancer_chapitre_4(mon_sorcier, maisons_points)

    print(f"\nRésumé : {mon_sorcier['Prenom']} est à {mon_sorcier['maison']}.")


def jouer():
    mon_sorcier = lancer_chapitre_1()
    lancer_chapitre_2(mon_sorcier)

if __name__ == "__main__":
    demarrer_jeu()


