# niveaux_4_5.py
# Niveaux 4 et 5 de SAVE LAWRENCE
# Dépend de donnees.py, inventaire.py et combat.py

import random
from donnees import NIVEAUX, CARTE, GAIN_VIES_NIVEAU, GAIN_XP_VICTOIRE, VIES_DEPART
from inventaire import piocher_objet, ajouter_objet, afficher_inventaire
from combat import combat, creer_ennemi


def trouver_position_niveau(numero_niveau):
    """Retourne les coordonnées (ligne, colonne) du niveau sur donnees.CARTE."""
    cible = str(numero_niveau)
    for ligne_idx, ligne in enumerate(CARTE):
        for col_idx, case in enumerate(ligne):
            if case == cible:
                return (ligne_idx, col_idx)
    return (0, 0)


# ==================== NIVEAU 4 : LE LAC DE LA DEVINETTE ====================

def sauter_cours_eau(joueur):
    """Silvio doit franchir 3 cours d'eau. Chaque chute coûte 2 vies."""
    for numero_cours in range(1, 4):
        print(f"\nCours d'eau numéro {numero_cours} / 3")

        while True:
            choix = input("Réussis-tu à sauter ? (oui/non) : ").strip().lower()
            if choix in ("oui", "non"):
                break
            print("Réponds par 'oui' ou 'non'.")

        if choix == "non":
            joueur["VIES"] = joueur["VIES"] - 2
            if joueur["VIES"] < 0:
                joueur["VIES"] = 0
            print("Tu es tombé dans le lac ! Silvio perd 2 vies.")
        else:
            print("Super saut ! Silvio franchit le cours d'eau sans encombre.")

        print(f"Vies restantes : {joueur['VIES']}")

        if joueur["VIES"] <= 0:
            print("Game Over ! Silvio est mort dans le lac.")
            return False

        if numero_cours < 3:
            print("Tu passes au cours d'eau suivant.")

    print("\nTu as franchi les trois cours d'eau !")
    print("Tu rencontres maintenant Audrey, la femme lucide.")
    return True


def devinette():
    """Devinette posée par Audrey la femme lucide (3 essais)."""
    print("\nAudrey la femme lucide te pose une énigme (3 essais) :")

    for essai in range(1, 4):
        reponse = input(f"Essai {essai}/3 - Qu'y a-t-il entre le ciel et la terre ? : ").strip().lower()
        if reponse == "et":
            print("Bravo ! Tu as donné la bonne réponse !")
            return True
        print("Mauvaise réponse !")

    print("Tu as épuisé tes 3 essais... Tu dois retraverser les cours d'eau !")
    return False


def jouer_niveau_4(joueur):
    """Déroule le niveau 4. Retourne True si réussi, False si Game Over."""
    joueur["POSITION"] = trouver_position_niveau(4)

    print("\n" + "#" * 45)
    print(f"NIVEAU 4 : {NIVEAUX[4]}")
    print("#" * 45)
    print("Pour traverser le lac, Silvio doit franchir 3 cours d'eau puis résoudre l'énigme d'Audrey.")

    while True:
        if not sauter_cours_eau(joueur):
            return False

        if devinette():
            break

    # Récompenses de fin de niveau 4 (XP pour atteindre les 20 XP requis contre Yann + vies + objet)
    joueur["XP"] = joueur["XP"] + GAIN_XP_VICTOIRE
    joueur["VIES"] = joueur["VIES"] + GAIN_VIES_NIVEAU
    print(
        f"\nNiveau 4 terminé ! Silvio gagne +{GAIN_XP_VICTOIRE} XP (Total : {joueur['XP']} XP) "
        f"et +{GAIN_VIES_NIVEAU} vies (Total : {joueur['VIES']} vies)."
    )

    print("Tu arrives devant un coffre mystérieux...")
    objet = piocher_objet()
    ajouter_objet(joueur["INVENTAIRE"], objet)
    print(f"Tu as obtenu : {objet} !")
    afficher_inventaire(joueur["INVENTAIRE"])
    return True


# ==================== NIVEAU 5 : LA PRISON MAUDITE ====================

def piocher_carte_ailes():
    """
    Tire parmi 3 cartes (1 'Ailes angéliques', 2 'Vide') avec 2 essais sans remise.
    Retourne True si les ailes angéliques sont trouvées, False sinon.
    """
    cartes = ["Ailes angéliques", "Vide", "Vide"]
    random.shuffle(cartes)
    cartes_restantes = [1, 2, 3]

    print("\nYann est à terre ! La clé de la prison flotte hors de portée...")
    print("Tu dois trouver les Ailes angéliques parmi 3 cartes mystérieuses (2 essais) !")

    for essai in range(1, 3):
        while True:
            choix = input(f"Essai {essai}/2 - Choisis une carte {cartes_restantes} : ").strip()
            if choix.isdigit() and int(choix) in cartes_restantes:
                index = int(choix)
                cartes_restantes.remove(index)
                break
            print(f"Choix invalide. Choisis parmi {cartes_restantes}.")

        carte = cartes[index - 1]
        print(f"Tu retournes la carte {index} : {carte} !")

        if carte == "Ailes angéliques":
            print("Bravo ! Tu as trouvé les Ailes angéliques !")
            return True

        if essai < 2:
            print("Carte vide ! Il te reste un dernier essai.")

    print("Tu n'as pas trouvé les Ailes angéliques... Game Over !")
    return False


def jouer_niveau_5(joueur):
    """
    Déroule le niveau 5 (Boss final : Yann + tirage des ailes angéliques).
    Retourne : "victoire", "defaite" ou "recommencer" (après 3 défaites contre Yann).
    """
    joueur["POSITION"] = trouver_position_niveau(5)

    print("\n" + "#" * 45)
    print(f"NIVEAU 5 : {NIVEAUX[5]} - BOSS FINAL")
    print("#" * 45)
    print("Yann apparaît devant Silvio ! Le prince Lawrence est enfermé juste derrière lui.")

    yann = creer_ennemi("Yann")
    defaites = 0

    while defaites < 3:
        resultat = combat(joueur, "Yann", autoriser_fuite=False, ennemi_existant=yann)

        if resultat == "trop_faible":
            return "defaite"

        if resultat == "victoire":
            if piocher_carte_ailes():
                print("\nTu récupères la clé grâce aux Ailes angéliques !")
                print("Lawrence est maintenant libre !")
                print('Lawrence : "Merci de m\'avoir libéré et d\'avoir fini le jeu."')
                return "victoire"
            return "defaite"

        if resultat == "defaite":
            defaites = defaites + 1
            print(f"Nombre de défaites contre Yann : {defaites} / 3")

            if defaites < 3:
                joueur["VIES"] = VIES_DEPART + GAIN_VIES_NIVEAU
                print(
                    f"Silvio reprend ses forces ({joueur['VIES']} vies) "
                    f"pour retourner affronter Yann ({yann['VIES']} vie(s) restante(s)) !"
                )

    print("\nGAME OVER ! Tu as perdu 3 fois contre Yann !")
    print("La partie recommence depuis le début !")
    return "recommencer"


if __name__ == "__main__":
    from donnees import initialiser_joueur

    joueur_test = initialiser_joueur()
    joueur_test["XP"] = 18
    joueur_test["VIES"] = 15
    if jouer_niveau_4(joueur_test):
        print("Résultat niveau 5 :", jouer_niveau_5(joueur_test))
