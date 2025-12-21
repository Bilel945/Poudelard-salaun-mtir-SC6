from utils.input_utils import demander_nombre


def actualiser_points_maison(maisons, nom_maison, points):
    if nom_maison in maisons:
        ancien_score = maisons[nom_maison]
        maisons[nom_maison] = ancienscore = ancien_score + points
        print(
            f"Les points de {nom_maison} ont été modifiés de {points}. "
            f"Nouveau total : {maisons[nom_maison]}."
        )
    else:
        print(f"Maison {nom_maison} introuvable.")


def afficher_maison_gagnante(maisons):
    if not maisons:
        print("Aucune maison disponible.")
        return

    score_max = None
    for score in maisons.values():
        if score_max is None or score > score_max:
            score_max = score

    gagnantes = []
    for nom, score in maisons.items():
        if score == score_max:
            gagnantes.append(nom)

    if len(gagnantes) == 1:
        print(f"La maison gagnante est {gagnantes[0]} avec {score_max} points !")
    else:
        print("Égalité entre les maisons suivantes :")
        for nom in gagnantes:
            print(f"- {nom} avec {score_max} points")


def repartition_maison(joueur, questions):
    scores = {
        "Gryffondor": 0,
        "Serpentard": 0,
        "Poufsouffle": 0,
        "Serdaigle": 0,
    }

    attributs = joueur.get("Attributs", {})

    courage = attributs.get("courage", 0)
    ambition = attributs.get("ambition", 0)
    loyaute = attributs.get("loyauté", 0)
    intelligence = attributs.get("intelligence", 0)

    scores["Gryffondor"] = scores["Gryffondor"] + courage * 2
    scores["Serpentard"] = scores["Serpentard"] + ambition * 2
    scores["Poufsouffle"] = scores["Poufsouffle"] + loyaute * 2
    scores["Serdaigle"] = scores["Serdaigle"] + intelligence * 2

    for question in questions:
        texte_question = question[0]
        options = question[1]
        maisons_associees = question[2]

        print(texte_question)
        for i, option in enumerate(options, start=1):
            print(f"{i}. {option}")

        choix = demander_nombre("Ton choix :", 1, len(options))
        maison_choisie = maisons_associees[choix - 1]
        scores[maison_choisie] = scores[maison_choisie] + 3

    print("Résumé des scores :")
    for nom, score in scores.items():
        print(f"{nom} : {score} points")

    score_max = None
    maison_finale = None
    for nom, score in scores.items():
        if score_max is None or score > score_max:
            score_max = score
            maison_finale = nom

    return maison_finale