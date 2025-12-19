from utils.input_utils import demander_choix
from utils.input_utils import demander_texte
from utils.input_utils import demander_nombre
from utils.input_utils import load_fichier
from Univers.personnages import initialiser_personnage
from Univers.personnages import afficher_personnage
from Univers.personnages import modifier_argent
from Univers.personnages import ajouter_objet


def introduction():
    print("Bienvenue dans le monde magique de Poudlard !")
    print("Tu vas créer ton personnage et vivre ta première journée de sorcier.")
    input("Appuie sur Entrée pour commencer ton aventure")


def creer_personnage():
    print("=== Création de ton personnage ===")
    nom = demander_texte("Entrez le nom de votre personnage : ")
    prenom = demander_texte("Entrez le prénom de votre personnage : ")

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


def recevoir_lettre():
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

    if choix == "Non, je préfère rester avec l'oncle Vernon...":
        print(
            "\nVous déchirez la lettre, l’oncle Vernon pousse un cri de joie :\n"
            "« EXCELLENT ! Enfin quelqu’un de NORMAL dans cette maison ! »\n"
            "Le monde magique ne saura jamais que vous existiez... Fin du jeu."
        )
        exit(0)


def rencontrer_hagrid(personnage):
    print("\n=== Rencontre avec Hagrid ===")
    print(
        f"Un géant à la barbe broussailleuse frappe à la porte et se présente :\n"
        f"« Salut {personnage['Prenom']} ! Je suis Rubeus Hagrid, "
        f"garde-chasse à Poudlard. »"
    )
    print("« Je suis venu t’aider à faire tes achats sur le Chemin de Traverse. »\n")

    choix = demander_choix("Voulez-vous suivre Hagrid ?", ["Oui", "Non"])

    if choix == "Non":
        print(
            "Hagrid insiste gentiment et vous entraîne quand même avec lui !\n"
            "« Allez, tu ne vas pas rater ta première année à Poudlard ! »"
        )
    else:
        print("Vous suivez Hagrid avec enthousiasme vers le Chemin de Traverse.")

    print("Vous arrivez tous les deux devant l'entrée du Chemin de Traverse...\n")


def acheter_fournitures(personnage, chemin_fichier="data/inventaire.json"):
    """
    Utilise data/inventaire.json :
    {
        "1": ["Baguette magique", 35],
        ...
    }
    pour afficher le catalogue et gérer les achats.
    """
    catalogue = load_fichier(chemin_fichier)

    print("=== Chemin de Traverse ===")
    print("Bienvenue sur le Chemin de Traverse !")
    print("Catalogue des objets disponibles :")

    numeros = sorted(catalogue.key(), key=lambda x: int(x))
#trier le catalogue puis on l'afffiche
    for num in numeros:
        nom_objet, prix = catalogue[num]
        print(f"{num}. {nom_objet} - {prix} galions")

    obligatoires = {"Baguette magique", "robe de sorcier", "Manuel de potions"}
# objet qu'il doit acheter
    while obligatoires:
        argent = personnage["Argent"]

        # Prix minimum des objets obligatoires restant
        prix_obligatoires = [
            catalogue[num][1]
            for num in numeros
            if catalogue[num][0] in obligatoires
        ]
        min_obligatoire = min(prix_obligatoires)

        # Si on n'a même plus assez pour le moins cher des obligatoires → game over
        if argent < min_obligatoire:
            print(
                "\nVous n'avez plus assez d'argent pour acheter toutes les "
                "fournitures obligatoires. Fin du jeu."
            )
            exit(0)

        print(f"\nVous avez {argent} galions.")
        print(
            "Objets obligatoires restant à acheter : "
            + ", ".join(obligatoires)
        )

        choix_num = demander_nombre(
            "Entrez le numéro de l'objet à acheter : ",
            1,
            len(numeros),
        )
        num_str = str(choix_num)

        if num_str not in catalogue:
            print("Cet objet n'existe pas, veuillez choisir un numéro valide.")
            continue

        nom_choisi, prix = catalogue[num_str]

        # Vérifier budget pour cet objet précis
        if personnage["Argent"] < prix:
            print(
                f"\nVous n'avez pas assez d'argent pour acheter {nom_choisi} "
                f"({prix} galions). Fin du jeu."
            )
            exit(0)

        # Achat
        modifier_argent(personnage, -prix)
        ajouter_objet(personnage, "Inventaire", nom_choisi)
        print(f"Vous avez acheté : {nom_choisi} (-{prix} galions).")

        # Si c'était un objet obligatoire, on le retire de la liste à acheter
        if nom_choisi in obligatoires:
            obligatoires.remove(nom_choisi)

    print("\nTous les objets obligatoires ont été achetés !")
    print("Il est temps de choisir votre animal de compagnie pour Poudlard !\n")

    # Choix de l'animal
    animaux = [
        ("Chouette", 20),
        ("Chat", 15),
        ("Rat", 10),
        ("Crapaud", 5),
    ]

    print(f"Vous avez {personnage['Argent']} galions.")
    print("Voici les animaux disponibles :")
    for i, (nom, prix) in enumerate(animaux, start=1):
        print(f"{i}. {nom} - {prix} galions")

    choix_animal = demander_nombre(
        "Quel animal voulez-vous ? ",
        1,
        len(animaux),
    )
    nom_animal, prix_animal = animaux[choix_animal - 1]

    if personnage["Argent"] < prix_animal:
        print(
            f"\nVous n'avez pas assez d'argent pour acheter {nom_animal} "
            f"({prix_animal} galions). Fin du jeu."
        )
        exit(0)

    modifier_argent(personnage, -prix_animal)
    ajouter_objet(personnage, "Inventaire", nom_animal)
    print(f"Vous avez choisi : {nom_animal} (-{prix_animal} galions).")

    print(
        "\nTous les objets obligatoires ont été achetés avec succès ! "
        "Voici votre inventaire final :"
    )
    afficher_personnage(personnage)


def lancer_chapitre_1():
    introduction()
    personnage = creer_personnage()
    recevoir_lettre()
    rencontrer_hagrid(personnage)
    acheter_fournitures(personnage)
    print("\nFin du Chapitre 1 ! Votre aventure commence à Poudlard...")
    return personnage
