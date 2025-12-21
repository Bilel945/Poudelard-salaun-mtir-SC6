def initialiser_personnage(nom, prenom, attributs):
    if attributs is None:
        attributs = {
            "courage": 0,
            "intelligence": 0,
            "loyauté": 0,
            "ambition": 0
        }
    joueur = {
        "Nom": nom,
        "Prenom": prenom,
        "Argent": 100,
        "Inventaire": [],
        "Sortilèges": [],
        "Attributs": attributs,
    }
    return joueur


def afficher_personnage(joueur):
    print("Profil du personnage :")
    for cle in joueur:
        valeur = joueur[cle]

        if isinstance(valeur, dict):
            print(f"{cle} :")
            for sous_cle in valeur:
                print(f"- {sous_cle} : {valeur[sous_cle]}")
        elif isinstance(valeur, list):
            if len(valeur) == 0:
                print(f"{cle} : ")
            else:
                elements = [str(x) for x in valeur]
                texte = ", ".join(elements)
                print(f"{cle} : {texte}")
        else:
            print(f"{cle} : {valeur}")


def modifier_argent(joueur, montant):
    joueur["Argent"] = joueur["Argent"] + montant


def ajouter_objet(joueur, cle, objet):
    if cle not in joueur:
        joueur[cle] = []
    joueur[cle].append(objet)