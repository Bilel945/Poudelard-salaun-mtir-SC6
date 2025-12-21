import random
from utils.input_utils import load_fichier, demander_texte
from univers.personnages import ajouter_objet, afficher_personnage
from univers.maison import actualiser_points_maison, afficher_maison_gagnante


def charger_sorts(chemin_fichier):
    donnees = load_fichier(chemin_fichier)

    sorts = []

    if isinstance(donnees, list):
        # liste directe
        i = 0
        while i < len(donnees):
            sorts.append(donnees[i])
            i = i + 1
    else:
        # dict : on prend les valeurs
        for cle in donnees:
            sorts.append(donnees[cle])

    return sorts


def apprendre_sorts(joueur, chemin_fichier="data/sorts.json"):
    print("\n=== Chapitre 3 : Les premiers cours de magie ===")

    sorts = charger_sorts(chemin_fichier)

    offensif = 0
    defensif = 0
    utilitaire = 0

    appris = []

    # objectif : 1 offensif, 1 defensif, 3 utilitaires
    while offensif < 1 or defensif < 1 or utilitaire < 3:
        sort = random.choice(sorts)

        nom = ""
        type_sort = ""
        description = ""

        # sort peut être dict ou liste
        if isinstance(sort, dict):
            if "nom" in sort:
                nom = str(sort["nom"])
            if "type" in sort:
                type_sort = str(sort["type"])
            if "description" in sort:
                description = str(sort["description"])
        else:
            if len(sort) >= 1:
                nom = str(sort[0])
            if len(sort) >= 2:
                type_sort = str(sort[1])
            if len(sort) >= 3:
                description = str(sort[2])

        # sécurité simple : si le sort n'a pas de nom/type, on recommence
        if nom == "" or type_sort == "":
            continue

        # éviter les doublons
        deja = False
        i = 0
        while i < len(appris):
            if appris[i]["nom"] == nom:
                deja = True
            i = i + 1

        if deja:
            continue

        t = type_sort.lower().strip()

        # ne pas dépasser les quotas
        if t == "offensif":
            if offensif >= 1:
                continue
        elif t == "defensif" or t == "défensif":
            if defensif >= 1:
                continue
        else:
            if utilitaire >= 3:
                continue

        # valider l'apprentissage
        appris.append({"nom": nom, "type": type_sort, "description": description})
        ajouter_objet(joueur, "Sortilèges", nom)

        if t == "offensif":
            offensif = offensif + 1
        elif t == "defensif" or t == "défensif":
            defensif = defensif + 1
        else:
            utilitaire = utilitaire + 1

        print("\nTu apprends un nouveau sort : " + nom + " (" + type_sort + ")")
        if description != "":
            print("Description : " + description)
        input("Appuie sur Entrée pour continuer...")

    print("\nTu as appris assez de sortilèges pour commencer l’année !")
    print("Récapitulatif :")
    j = 0
    while j < len(appris):
        s = appris[j]
        print("- " + s["nom"] + " (" + s["type"] + ")")
        j = j + 1

    input("Appuie sur Entrée pour continuer...")


def charger_questions(chemin_fichier):
    donnees = load_fichier(chemin_fichier)
    questions = []

    if isinstance(donnees, list):
        k = 0
        while k < len(donnees):
            questions.append(donnees[k])
            k = k + 1
    else:
        for cle in donnees:
            questions.append(donnees[cle])

    return questions


def quiz_magie(joueur, chemin_fichier="data/quiz_magie.json"):
    print("\n=== Quiz de magie ===")
    print("Tu dois répondre à 4 questions. Chaque bonne réponse rapporte 25 points.")

    questions = charger_questions(chemin_fichier)

    # sélectionner 4 questions différentes
    selection = []
    while len(selection) < 4:
        q = random.choice(questions)

        existe = False
        i = 0
        while i < len(selection):
            if selection[i] == q:
                existe = True
            i = i + 1

        if not existe:
            selection.append(q)

    score = 0
    numero = 1

    # poser les questions
    i = 0
    while i < len(selection):
        q = selection[i]

        question = ""
        reponse = ""

        if isinstance(q, dict):
            if "question" in q:
                question = str(q["question"])
            if "reponse" in q:
                reponse = str(q["reponse"])
        else:
            if len(q) >= 1:
                question = str(q[0])
            if len(q) >= 2:
                reponse = str(q[1])

        print("\n" + str(numero) + ". " + question)
        saisie = demander_texte("> ")

        if saisie.lower().strip() == reponse.lower().strip():
            print("Bonne réponse ! +25 points")
            score = score + 25
        else:
            print("Mauvaise réponse. La bonne réponse était : " + reponse)

        numero = numero + 1
        i = i + 1

    print("\nScore total : " + str(score) + " points")
    input("Appuie sur Entrée pour continuer...")
    return score


def lancer_chapitre_3(personnage, maisons):
    apprendre_sorts(personnage)
    points = quiz_magie(personnage)

    nom_maison = personnage.get("Maison", "")
    if nom_maison != "":
        actualiser_points_maison(maisons, nom_maison, points)
        afficher_maison_gagnante(maisons)

    afficher_personnage(personnage)
    print("\nFin du Chapitre 3 : ton année commence vraiment !")
    return personnage, maisons
