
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

    attributs = joueur["Attributs"]

    scores["Gryffondor"] += attributs["courage"] * 2
    scores["Serpentard"] += attributs["ambition"] * 2
    scores["Poufsouffle"] += attributs["loyauté"] * 2
    scores["Serdaigle"] += attributs["intelligence"] * 2


    for question, choix, maisons_associees in questions:
        print(question)
        for i in range(len(choix)):
            print(f"{i + 1}. {choix[i]}")

        rep = int(input("Ton choix : ")) - 1

        maison_choisie = maisons_associees[rep]
        scores[maison_choisie] += 3

    print("\nRésumé des scores:")
    for maison, score in scores.items():
        print(f"{maison} : {score} points")

    maison_finale = None
    score_max = -1

    for maison, score in scores.items():
        if score > score_max:
            score_max = score
            maison_finale = maison

    return maison_finale