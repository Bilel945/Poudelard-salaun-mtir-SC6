import random
from utils.input_utils import load_fichier

def creer_equipe(maison, equipe_data, est_joueur=False, joueur=None):
    equipe = {
        "maison": maison,
        "joueurs": equipe_data[maison],
        "score": 0,
        "est_joueur": est_joueur
    }

    if est_joueur and joueur is not None:
        equipe["joueurs"]["Attrapeur"] = joueur["Prenom"]

    return equipe
def tentative_marque(equipe_attaque, equipe_defense):
    chance = random.randint(1,100)

    if chance <= 60:
        equipe_attaque["score"] += 10
        print(equipe_attaque["maison"], "marque 10 points !")
    else:
        print(equipe_defense["maison"], "défend avec succès !")
def apparition_vifdor():
    chance = random.randint(1, 100)
    return chance <= 20
def attraper_vifdor(equipe1, equipe2):
    gagnant = random.choice([equipe1, equipe2])
    gagnant["score"] += 150
    print(" Le Vif d'Or est attrapé par", gagnant["maison"], "!")
    return gagnant
def afficher_score(e1, e2):
    print("Score actuel :")
    print(e1["maison"], ":", e1["score"], "points")
    print(e2["maison"], ":", e2["score"], "points")


def match_quidditch(joueur, maisons, equipes_data):
    maison_joueur = joueur.get("Maison") or joueur.get("maison") or "Gryffondor"
    maison_adverse = random.choice([m for m in maisons if m != maison_joueur])

    equipe_joueur = creer_equipe(maison_joueur, equipes_data, True, joueur)
    equipe_adverse = creer_equipe(maison_adverse, equipes_data)

    print(" Match de Quidditch :", maison_joueur, "VS", maison_adverse)

    tours = 0
    vif_attrape = False

    while tours < 5 and not vif_attrape:
        print(f"\n--- Tour {tours + 1} ---")
        tentative_marque(equipe_joueur, equipe_adverse)
        tentative_marque(equipe_adverse, equipe_joueur)

        if apparition_vifdor():
            attraper_vifdor(equipe_joueur, equipe_adverse)
            vif_attrape = True
        tours += 1

    afficher_score(equipe_joueur, equipe_adverse)
    print(" Fin du match !")

def lancer_chapitre_4(personnage, maisons_points):
    print("\n=== CHAPITRE 4 : Le Match de Quidditch ===")

    equipes_data = load_fichier("data/equipes_quidditch.json")

    if not equipes_data:
        print("Erreur : Impossible de charger les équipes.")
        return personnage, maisons_points
    match_quidditch(personnage, maisons_points.keys(), equipes_data)
    return personnage, maisons_points
