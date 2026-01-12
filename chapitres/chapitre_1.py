from utils.input_utils import demander_choix, demander_texte, demander_nombre, load_fichier
from univers.personnages import initialiser_personnage, afficher_personnage, modifier_argent, ajouter_objet
import time

def introduction():
    print("Bienvenue dans le monde magique de Poudlard !")
    time.sleep(2)
    print("Tu vas créer ton personnage et vivre ta première journée de sorcier.")
    input("Appuie sur Entrée pour commencer ton aventure")


def creer_personnage():
    nom = input("Entrer le nom de votre personnage : ")
    valide = False

    while not valide:
        valide = True
        for c in nom:
            if not (('a' <= c <= 'z') or ('A' <= c <= 'Z')):
                valide = False
                break
        if not valide or nom == "":
            print("Erreur : le nom ne doit contenir que des lettres.")
            nom = input("Entrer le nom de votre personnage : ")

    prenom = input("Entrez le prénom de votre personnage : ")
    valide = False

    while not valide:
        valide = True
        for c in prenom:
            if not (('a' <= c <= 'z') or ('A' <= c <= 'Z')):
                valide = False
                break
        if not valide or prenom == "":
            print("Erreur : le prénom ne doit contenir que des lettres.")
            prenom = input("Entrer le prénom de votre personnage : ")

    print("\nChoisissez vos attributs :")
    courage = demander_nombre("Niveau de courage (1-10) : ", 1, 10)
    intelligence = demander_nombre("Niveau d'intelligence (1-10) : ", 1, 10)
    loyaute = demander_nombre("Niveau de loyauté (1-10) : ", 1, 10)
    ambition = demander_nombre("Niveau d'ambition (1-10) : ", 1, 10)

    attributs = {
        "courage": courage,
        "intelligence": intelligence,
        "loyauté": loyaute,
        "ambition": ambition,
    }

    personnage = initialiser_personnage(nom, prenom, attributs)

    print("\n=== Profil du personnage créé ===")
    afficher_personnage(personnage)

    return personnage



def recevoir_lettre(personnage):
    print("\n=== La lettre de Poudlard ===")
    print("Une chouette traverse la fenêtre et vous apporte une lettre scellée")
    print("du sceau de Poudlard...\n")
    print("« Cher élève,")
    print("Nous avons le plaisir de vous informer que vous avez été admis à")
    print("l’école de sorcellerie de Poudlard ! »\n")

    choix = demander_choix(
        "Souhaitez-vous accepter cette invitation et partir pour Poudlard ?",
        ["Oui, bien sûr !", "Non, je préfère rester avec l'oncle Vernon..."],
    )
    if choix == "Oui, bien sûr !":
        personnage["Attributs"]["courage"] += 2
        print("Bravo ! Vous avez gagné +2 de courage pour votre détermination.")
    else :
        print("Vous déchirez la lettre... Fin du jeu.")
        exit(0)



    if choix == "Non, je préfère rester avec l'oncle Vernon...":
        print("\nVous déchirez la lettre... Fin du jeu.")
        exit(0)


def rencontrer_hagrid(personnage):
    print("\n=== Rencontre avec Hagrid ===")
    print(f"« Salut {personnage['Prenom']} ! Je suis Rubeus Hagrid. »")
    demander_choix("Voulez-vous suivre Hagrid ?", ["Oui", "Non"])

def acheter_fournitures(personnage, chemin_fichier="data/inventaire.json"):
    catalogue = load_fichier(chemin_fichier)
    print("\n=== Chemin de Traverse ===")
    numeros = sorted(catalogue.keys(), key=lambda x: int(x))

    for num in numeros:
        nom_objet, prix = catalogue[num]
        print(f"{num}. {nom_objet} - {prix} galions")

    obligatoires = {"Baguette magique", "Manuel de potions"}

    while obligatoires:
        print(f"\nArgent : {personnage['Argent']} galions. Reste à acheter : {', '.join(obligatoires)}")
        choix_num = demander_nombre("Numéro de l'objet : ", 1, len(numeros))
        num_str = str(choix_num)
        nom_choisi, prix = catalogue[num_str]

        if personnage["Argent"] < prix:
            print("(!) Pas assez d'argent pour cet objet ! Choisis-en un autre.")
            if personnage["Argent"] < prix and personnage["Argent"] < 5:
                print("vous n'avez plus assez d'argent")
            continue

        modifier_argent(personnage, -prix)
        ajouter_objet(personnage, "Inventaire", nom_choisi)
        if nom_choisi in obligatoires:
            obligatoires.remove(nom_choisi)

    animaux = [("Chouette", 20), ("Chat", 15), ("Rat", 10), ("Crapaud", 5)]
    print(f"\nSouhaitez-vous un animal ? (Argent : {personnage['Argent']})")
    print("0. Ne pas acheter d'animal et continuer")

    for i, (nom, prix) in enumerate(animaux, start=1):
        print(f"{i}. {nom} - {prix} galions")

    choix_a = demander_nombre("Quel animal (0 pour aucun) ? ", 0, len(animaux))

    if choix_a != 0:
        nom_a, prix_a = animaux[choix_a - 1]
        if personnage["Argent"] >= prix_a:
            modifier_argent(personnage, -prix_a)
            ajouter_objet(personnage, "Inventaire", nom_a)
            print(f"Félicitations pour votre {nom_a} !")

            if nom_a == "Chouette":
                personnage["Attributs"]["intelligence"] += 4
                print("la chouette est un très bon choix ! : +4 d'intelligence !")
        else:
            print("(!) Argent insuffisant pour un animal.")



def lancer_chapitre_1():
    introduction()
    p = creer_personnage()
    recevoir_lettre(p)
    rencontrer_hagrid(p)
    acheter_fournitures(p)
    print("\nFin du Chapitre 1 !")
    return p


if __name__ == "__main__":
    lancer_chapitre_1()
