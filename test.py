from utils.input_utils import demander_choix
from utils.input_utils import demander_nombre
from utils.input_utils import load_fichier
from univers.personnages import afficher_personnage,initialiser_personnage
from univers.maison import repartition_maison


def rencontrer_amis(joueur):
    print("\n=== Chapitre 2 : Le Poudlard Express ===")
    print("Tu montes dans le train. Les couloirs sont remplis d’élèves excités.")
    print("Un garçon roux arrive :")
    print("— Salut ! Moi c’est Ron Weasley. Je peux m’asseoir ?")

    choix = demander_choix(
        "Que fais-tu ?",
        ["Oui, bien sûr !", "Non, je préfère être seul."]
    )

    if choix == "Oui, bien sûr !":
        joueur["Attributs"]["loyauté"] = joueur["Attributs"]["loyauté"] + 1
        print("Ron : — Super ! J’espère que tu seras dans une bonne maison.")
    else:
        joueur["Attributs"]["ambition"] = joueur["Attributs"]["ambition"] + 1
        print("Ron : — D’accord... (il a l’air un peu déçu)")

    print("\nUne fille avec beaucoup de livres arrive :")
    print("— Je suis Hermione Granger. Vous avez vu un crapaud perdu ?")

    choix2 = demander_choix(
        "Que réponds-tu ?",
        ["Je t’aide à chercher.", "Je ne sais pas, désolé."]
    )

    if choix2 == "Je t’aide à chercher.":
        joueur["Attributs"]["intelligence"] = joueur["Attributs"]["intelligence"] + 1
        print("Hermione : — Merci, c’est gentil !")
    else:
        joueur["Attributs"]["courage"] = joueur["Attributs"]["courage"] + 1
        print("Hermione : — Bon... Je vais chercher toute seule alors.")

    print("\nUn garçon blond arrive avec un sourire bizarre :")
    print("— Drago Malefoy. Si tu veux éviter les mauvaises fréquentations, tu peux venir avec moi.")

    choix3 = demander_choix(
        "Tu fais quoi ?",
        ["Je refuse calmement.", "Je l’ignore.", "Je réponds sèchement."]
    )

    if choix3 == "Je refuse calmement.":
        joueur["Attributs"]["loyauté"] = joueur["Attributs"]["loyauté"] + 1
        print("Drago : — Dommage…")
    elif choix3 == "Je l’ignore.":
        joueur["Attributs"]["ambition"] = joueur["Attributs"]["ambition"] + 1
        print("Drago : — Très bien, fais comme tu veux.")
    else:
        joueur["Attributs"]["courage"] = joueur["Attributs"]["courage"] + 1
        print("Drago : — Insolent !")

    print("\nTes attributs ont un peu évolué :")
    print(joueur["Attributs"])
    input("Appuie sur Entrée pour continuer...")


def mot_de_bienvenue():
    print("\n=== Arrivée à Poudlard ===")
    print("Le château est immense. Tu entres dans la Grande Salle.")
    print("Dumbledore se lève et dit :")
    print("« Bienvenue à Poudlard ! Que cette année soit pleine de découvertes. »")
    input("Appuie sur Entrée pour continuer...")


def ceremonie_repartition(joueur):
    print("\n=== Cérémonie de répartition ===")
    print("Le Choixpeau magique descend sur ta tête et te pose des questions...")

    questions = [
        (
            "Tu vois quelqu’un en difficulté. Que fais-tu ?",
            ["Je fonce", "Je réfléchis", "Je demande de l’aide", "J’observe"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        ),
        (
            "Qu’est-ce qui compte le plus pour toi ?",
            ["Le courage", "La réussite", "L’amitié", "Le savoir"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        ),
        (
            "Quel type de personne es-tu ?",
            ["Audacieux", "Ambitieux", "Patient", "Curieux"],
            ["Gryffondor", "Serpentard", "Poufsouffle", "Serdaigle"]
        )
    ]

    maison = repartition_maison(joueur, questions)
    joueur["Maison"] = maison

    print("\nLe Choixpeau crie :")
    print(maison + " !!!")
    input("Appuie sur Entrée pour continuer...")


def installation_salle_commune(joueur, chemin_fichier="data/maisons.json"):
    print("\n=== Installation dans la salle commune ===")

    maisons = load_fichier(chemin_fichier)
    maison_joueur = joueur.get("Maison", "")

    if maison_joueur not in maisons:
        print("Erreur : maison introuvable dans maisons.json")
        return

    infos = maisons[maison_joueur]

    description = ""
    message = ""
    couleurs = []

    # On reste simple : soit c’est un dict, soit une liste
    if isinstance(infos, dict):
        if "description" in infos:
            description = infos["description"]
        if "message" in infos:
            message = infos["message"]
        if "couleurs" in infos:
            couleurs = infos["couleurs"]
    else:
        # si c'est une liste : [description, message, couleurs]
        if len(infos) >= 1:
            description = infos[0]
        if len(infos) >= 2:
            message = infos[1]
        if len(infos) >= 3:
            couleurs = infos[2]

    if description != "":
        print(description)
    if message != "":
        print(message)

    if isinstance(couleurs, list) and len(couleurs) > 0:
        print("Couleurs de la maison : " + ", ".join(couleurs))

    input("Appuie sur Entrée pour continuer...")


def lancer_chapitre_2(personnage):
    rencontrer_amis(personnage)
    mot_de_bienvenue()
    ceremonie_repartition(personnage)
    installation_salle_commune(personnage)
    afficher_personnage(personnage)

    print("\nFin du Chapitre 2 : tu es maintenant officiellement élève à Poudlard !")
    return personnage

joueur = initialiser_personnage("nom","prenom", None)
ceremonie_repartition(joueur)
installation_salle_commune(joueur)