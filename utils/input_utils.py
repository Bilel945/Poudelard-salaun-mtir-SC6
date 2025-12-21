import json


def demander_texte(message):
    while True:
        texte = input(message)
        texte = texte.strip()
        if texte != "":
            return texte
        print("Veuillez entrer un texte non vide.")


def _est_entier(valeur):
    if valeur == "":
        return False
    if valeur[0] == "-":
        if len(valeur) == 1:
            return False
        chiffres = valeur[1:]
    else:
        chiffres = valeur

    for c in chiffres:
        if c < "0" or c > "9":
            return False
    return True


def _chaine_vers_entier(valeur):
    signe = 1
    indice = 0
    if valeur[0] == "-":
        signe = -1
        indice = 1

    resultat = 0
    while indice < len(valeur):
        c = valeur[indice]
        chiffre = ord(c) - ord("0")
        resultat = resultat * 10 + chiffre
        indice += 1
    return signe * resultat


def demander_nombre(message, min_val=None, max_val=None):
    while True:
        texte = input(message)
        texte = texte.strip()

        if not _est_entier(texte):
            print("Veuillez entrer un nombre entier valide.")
            continue

        nombre = _chaine_vers_entier(texte)

        if min_val is not None and max_val is not None:
            if nombre < min_val or nombre > max_val:
                print(f"Veuillez entrer un nombre entre {min_val} et {max_val}.")
                continue
        elif min_val is not None:
            if nombre < min_val:
                print(f"Veuillez entrer un nombre supérieur ou égal à {min_val}.")
                continue
        elif max_val is not None:
            if nombre > max_val:
                print(f"Veuillez entrer un nombre inférieur ou égal à {max_val}.")
                continue

        return nombre


def demander_choix(message, options):
    print(message)
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    choix = demander_nombre("Votre choix : ", 1, len(options))
    return options[choix - 1]


def load_fichier(chemin_fichier):
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        donnees = json.load(f)
    return donnees