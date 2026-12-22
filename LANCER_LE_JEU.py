# LANCER_LE_JEU.py
# Point d'entrée principal du jeu complet SAVE LAWRENCE
# Relie RPG.py, donnees.py, inventaire.py, combat.py, niveaux_1_3.py et niveaux_4_5.py
# Intègre le système de déplacement interactif sur donnees.CARTE.

import sys

from donnees import CARTE, DESCRIPTION_CASE, NIVEAUX, initialiser_joueur
from inventaire import afficher_inventaire, utiliser_pomme
from niveaux_1_3 import niveau_1, niveau_2, niveau_3
from niveaux_4_5 import jouer_niveau_4, jouer_niveau_5


DEPLACEMENTS = {
    "z": (-1, 0),
    "haut": (-1, 0),
    "s": (1, 0),
    "bas": (1, 0),
    "q": (0, -1),
    "gauche": (0, -1),
    "d": (0, 1),
    "droite": (0, 1),
}

FONCTIONS_NIVEAUX_1_3 = {
    1: niveau_1,
    2: niveau_2,
    3: niveau_3,
}


class _EspionSortie:
    """Enregistre la sortie affichée par RPG.py lors de son import sans rien masquer."""

    def __init__(self, sortie_reelle):
        self.sortie_reelle = sortie_reelle
        self.tampon = []

    def write(self, texte):
        self.tampon.append(texte)
        return self.sortie_reelle.write(texte)

    def flush(self):
        return self.sortie_reelle.flush()


def decrire_case(case):
    """Retourne une description lisible d'une case en utilisant DESCRIPTION_CASE et NIVEAUX."""
    if case.isdigit() and int(case) in NIVEAUX:
        num = int(case)
        return f"Niveau {num} : {NIVEAUX[num]}"
    return DESCRIPTION_CASE.get(case, "Zone inconnue")


def afficher_carte(joueur, niveaux_termines):
    """Affiche la carte graphique en console avec la position de Silvio et sa progression."""
    ligne_j, col_j = joueur["POSITION"]
    case_actuelle = CARTE[ligne_j][col_j]
    description = decrire_case(case_actuelle)

    nb_cols = len(CARTE[0])
    separateur = "+" + "-----+" * nb_cols

    print("\n================ CARTE DE L'ÎLE ROYALE ================")
    print(separateur)
    for i, ligne in enumerate(CARTE):
        cellules = []
        for j, case in enumerate(ligne):
            if (i, j) == (ligne_j, col_j):
                symbole = f"P({case})"
            elif case == "#":
                symbole = " ### "
            elif case.isdigit() and int(case) in niveaux_termines:
                symbole = f" {case}*  "
            else:
                symbole = f"  {case}  "
            cellules.append(symbole.center(5))
        print("|" + "|".join(cellules) + "|")
        print(separateur)

    prochain = len(niveaux_termines) + 1
    print(f"Position : {description} {joueur['POSITION']}  |  Vies : {joueur['VIES']}  |  XP : {joueur['XP']}")
    if prochain <= 5:
        print(f"Objectif actuel : Niveau {prochain} - {NIVEAUX[prochain]} (case '{prochain}')")
    print("Légende : P = Silvio | S = Départ | . = Chemin libre | ### = Chemin fermé | 1-5 = Niveaux (* = terminé)")
    print("=======================================================")


def afficher_statut(joueur):
    """Affiche les statistiques actuelles de Silvio et son inventaire."""
    print("\n========= STATUT DE SILVIO =========")
    print(f"Vies : {joueur['VIES']} | XP : {joueur['XP']} | Position : {joueur['POSITION']}")
    afficher_inventaire(joueur["INVENTAIRE"])


def deplacer_joueur(joueur, direction):
    """
    Tente de déplacer Silvio sur donnees.CARTE selon la direction choisie.
    Retourne True si le déplacement a réussi, False si bloqué.
    """
    dl, dc = DEPLACEMENTS[direction]
    ligne, col = joueur["POSITION"]
    nouv_l = ligne + dl
    nouv_c = col + dc

    if nouv_l < 0 or nouv_l >= len(CARTE) or nouv_c < 0 or nouv_c >= len(CARTE[0]):
        print("Déplacement impossible : tu es au bord de la carte !")
        return False

    case_cible = CARTE[nouv_l][nouv_c]
    if case_cible == "#":
        print(f"Impossible d'avancer : {DESCRIPTION_CASE['#']} (#) !")
        return False

    joueur["POSITION"] = (nouv_l, nouv_c)
    print(f"Silvio avance vers la case ({nouv_l}, {nouv_c}) -> {decrire_case(case_cible)}.")
    return True


def annoncer_et_lancer_niveau(joueur, numero, niveaux_termines):
    """
    Annonce le niveau et son nom avant de le lancer.
    Retourne : "continuer", "victoire", "defaite" ou "recommencer".
    """
    nom_niveau = NIVEAUX[numero]
    prochain = len(niveaux_termines) + 1

    if numero in niveaux_termines:
        print(f"Tu repasses par le Niveau {numero} : {nom_niveau} (déjà terminé).")
        return "continuer"

    if numero > prochain:
        print(
            f"Tu arrives devant le Niveau {numero} : {nom_niveau}, mais il est encore verrouillé !\n"
            f"Termine d'abord le Niveau {prochain} : {NIVEAUX[prochain]}."
        )
        return "continuer"

    # Annonce explicite du niveau et de son nom avant de commencer
    print("\n" + "=" * 55)
    print(f"TU ES DANS LE NIVEAU {numero} : {nom_niveau.upper()}")
    print("=" * 55)
    choix = input(
        f"Veux-tu commencer le Niveau {numero} ({nom_niveau}) maintenant ? "
        f"(Entrée/oui pour lancer, non pour explorer) : "
    ).strip().lower()
    if choix == "non":
        print("Très bien, tu peux te soigner, voir ton inventaire ou taper 'E' pour commencer ce niveau.")
        return "continuer"

    if numero in FONCTIONS_NIVEAUX_1_3:
        reussi = FONCTIONS_NIVEAUX_1_3[numero](joueur)
        if reussi:
            niveaux_termines.add(numero)
            return "continuer"
        if joueur["VIES"] <= 0:
            return "defaite"
        # Fuite sans mort : Silvio reste sur la carte
        return "continuer"

    if numero == 4:
        reussi = jouer_niveau_4(joueur)
        if reussi:
            niveaux_termines.add(4)
            return "continuer"
        return "defaite"

    if numero == 5:
        resultat = jouer_niveau_5(joueur)
        if resultat == "victoire":
            niveaux_termines.add(5)
            return "victoire"
        return resultat

    return "continuer"


def gerer_resultat_niveau(etat, joueur, niveaux_termines):
    """Traite le retour de annoncer_et_lancer_niveau. Retourne 'continuer', 'terminer' ou 'recommencer'."""
    if etat == "victoire":
        print("\n" + "*" * 55)
        print("FÉLICITATIONS ! TU AS TERMINÉ SAVE LAWRENCE !")
        print("*" * 55)
        afficher_carte(joueur, niveaux_termines)
        afficher_statut(joueur)
        return "terminer"

    if etat == "defaite":
        print("\nFin de la partie. Retour au menu principal...")
        return "terminer"

    if etat == "recommencer":
        print("\nNouvelle tentative depuis le départ de la carte...")
        return "recommencer"

    return "continuer"


def lancer_partie():
    """Déroule une partie complète de SAVE LAWRENCE avec déplacement sur la carte."""
    while True:
        joueur = initialiser_joueur()
        niveaux_termines = set()

        print("\n" + "=" * 55)
        print("DÉBUT DE L'AVENTURE : SAUVE LE PRINCE LAWRENCE !")
        print("Déplace-toi sur la carte pour atteindre les niveaux 1 à 5.")
        print("=" * 55)
        afficher_statut(joueur)

        recommencer = False

        while True:
            afficher_carte(joueur, niveaux_termines)
            ligne, col = joueur["POSITION"]
            case_actuelle = CARTE[ligne][col]
            prochain = len(niveaux_termines) + 1
            sur_niveau_pret = case_actuelle.isdigit() and int(case_actuelle) == prochain

            print("Déplacements : Z (haut) | S (bas) | Q (gauche) | D (droite)")
            actions = "Actions      : I (inventaire) | P (manger une pomme)"
            if sur_niveau_pret:
                actions += f" | E (commencer Niveau {prochain} : {NIVEAUX[prochain]})"
            actions += " | X (menu principal)"
            print(actions)

            commande = input("> ").strip().lower()

            if commande == "x":
                print("Retour au menu principal...")
                return

            if commande == "i":
                afficher_statut(joueur)
                continue

            if commande == "p":
                utiliser_pomme(joueur)
                continue

            if commande == "e" and sur_niveau_pret:
                etat = annoncer_et_lancer_niveau(joueur, prochain, niveaux_termines)
                suite = gerer_resultat_niveau(etat, joueur, niveaux_termines)
                if suite == "terminer":
                    return
                if suite == "recommencer":
                    recommencer = True
                    break
                continue

            if commande not in DEPLACEMENTS:
                print("Commande invalide. Utilise Z, S, Q, D (ou haut/bas/gauche/droite), I, P, E ou X.")
                continue

            if not deplacer_joueur(joueur, commande):
                continue

            ligne, col = joueur["POSITION"]
            case = CARTE[ligne][col]

            if case.isdigit():
                numero = int(case)
                etat = annoncer_et_lancer_niveau(joueur, numero, niveaux_termines)
                suite = gerer_resultat_niveau(etat, joueur, niveaux_termines)
                if suite == "terminer":
                    return
                if suite == "recommencer":
                    recommencer = True
                    break

        if not recommencer:
            return


def main():
    """Lance le menu principal depuis RPG.py puis gère le cycle complet du jeu."""
    # RPG.py exécute main_menu() dès son import : on observe quel choix a été pris.
    espion = _EspionSortie(sys.stdout)
    sys.stdout = espion
    try:
        import RPG
    finally:
        sys.stdout = espion.sortie_reelle

    sortie_initiale = "".join(espion.tampon)

    if "A la prochaine" in sortie_initiale:
        return

    if "ALLONS Y, Bonne chance!!" in sortie_initiale:
        lancer_partie()

    # Une fois RPG importé, on branche ses actions pour les retours au menu principal.
    etat = {"action": None}
    new_game_orig = RPG.new_game
    load_game_orig = RPG.load_game
    exit_game_orig = RPG.exit_game

    def _new_game():
        new_game_orig()
        etat["action"] = "jouer"

    def _load_game():
        load_game_orig()
        etat["action"] = "charger"

    def _exit_game():
        exit_game_orig()
        etat["action"] = "quitter"

    RPG.new_game = _new_game
    RPG.load_game = _load_game
    RPG.exit_game = _exit_game

    while True:
        print("\n--- MENU PRINCIPAL ---")
        etat["action"] = None
        RPG.main_menu()

        if etat["action"] == "jouer":
            lancer_partie()
        elif etat["action"] == "quitter":
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPartie interrompue. À la prochaine !")
