from utils.input_utils import demander_choix

def rencontrer_amis(joueur):
    print("\n=== Le Poudlard Express ===")
    choix = demander_choix("Veux-tu t'asseoir avec Ron ?", ["Oui", "Non"])

    if choix == "Oui":
        joueur["Attributs"]["loyauté"] += 1
        print("Ron est ravi !")
    else:
        joueur["Attributs"]["ambition"] += 1
        print("Tu restes seul dans ton compartiment.")


# --- 2. LE DISCOURS ---
def mot_de_bienvenue():
    print("\n=== La Grande Salle ===")
    print("Dumbledore : « Bienvenue à Poudlard ! »")
    input("Appuie sur Entrée pour la répartition...")

def ceremonie_repartition(joueur):
    print("\n=== Le Choixpeau Magique ===")
    stats = joueur["Attributs"]

    if stats["courage"] >= 7:
        maison = "Gryffondor"
    elif stats["ambition"] >= 7:
        maison = "Serpentard"
    elif stats.get("loyauté", 0) >= 5:
        maison = "Poufsouffle"
    else:
        maison = "Serdaigle"

    joueur["maison"] = maison
    print(f"Le Choixpeau crie : {maison.upper()} !")

def installation_salle_commune(joueur):
    print(f"\n=== Salle commune de {joueur['maison']} ===")
    print(f"Tu découvres ton nouveau lit chez les {joueur['maison']}.")

def lancer_chapitre_2(personnage):
    if not personnage:
        print("Erreur : personnage vide.")
        return

    rencontrer_amis(personnage)
    mot_de_bienvenue()
    ceremonie_repartition(personnage)
    installation_salle_commune(personnage)

    print("\nFin du Chapitre 2 !")
    return personnage

def lancer_chapitre_2(personnage):
    if not personnage:
        print("Erreur : Aucun personnage n'a été créé !")
        return None

    print(f"\n=== Début du Chapitre 2 pour {personnage['Prenom']} ===")

    rencontrer_amis(personnage)
    mot_de_bienvenue()
    ceremonie_repartition(personnage)
    installation_salle_commune(personnage)

    print("\nFin du Chapitre 2 !")
    return personnage

if __name__ == "__main__":
    test_p = {
        "Prenom": "Harry",
        "Attributs": {"courage": 10, "ambition": 5, "intelligence": 5, "loyauté": 8}
    }
    lancer_chapitre_2(test_p)