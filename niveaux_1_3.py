# niveaux_1_3.py
# Niveaux 1, 2 et 3 de SAVE LAWRENCE
# Dépend de donnees.py, inventaire.py et combat.py

from donnees import NIVEAUX, CARTE, GAIN_VIES_NIVEAU
from inventaire import piocher_objet, ajouter_objet, afficher_inventaire
from combat import combat


def trouver_position_niveau(numero_niveau):
    """Retourne les coordonnées (ligne, colonne) du niveau sur donnees.CARTE."""
    cible = str(numero_niveau)
    for ligne_idx, ligne in enumerate(CARTE):
        for col_idx, case in enumerate(ligne):
            if case == cible:
                return (ligne_idx, col_idx)
    return (0, 0)


def recompense_fin_niveau(joueur, numero):
    """Donne le bonus de vies et pioche un objet à la fin d'un niveau réussi."""
    joueur["VIES"] = joueur["VIES"] + GAIN_VIES_NIVEAU
    print(f"\nNiveau {numero} terminé ! Bonus : +{GAIN_VIES_NIVEAU} vies (Total : {joueur['VIES']} vies).")

    objet = piocher_objet()
    ajouter_objet(joueur["INVENTAIRE"], objet)
    print(f"En fouillant les lieux, Silvio trouve un objet : {objet} !")
    afficher_inventaire(joueur["INVENTAIRE"])


def jouer_niveau(joueur, numero, nom_ennemi, description):
    """Déroule un niveau de combat. Retourne True si réussi, False sinon."""
    joueur["POSITION"] = trouver_position_niveau(numero)

    print("\n" + "#" * 45)
    print(f"NIVEAU {numero} : {NIVEAUX[numero]}")
    print("#" * 45)
    print(description)

    while True:
        resultat = combat(joueur, nom_ennemi)

        if resultat == "victoire":
            recompense_fin_niveau(joueur, numero)
            return True

        if resultat == "fuite":
            choix = input("Veux-tu réessayer ce niveau ? (oui/non) : ").strip().lower()
            if choix == "oui":
                continue
            return False

        # Défaite ou XP insuffisant
        return False


def niveau_1(joueur):
    """Niveau 1 : La Forêt — Serpents."""
    description = (
        "Silvio s'enfonce dans la forêt sombre de l'île Royale.\n"
        "Un groupe de Serpents surgit des buissons et bloque le passage !"
    )
    return jouer_niveau(joueur, 1, "Serpents", description)


def niveau_2(joueur):
    """Niveau 2 : Le Cimetière — Zombies."""
    description = (
        "Silvio traverse un vieux cimetière enveloppé de brume.\n"
        "Des Zombies sortent de terre pour l'arrêter !"
    )
    return jouer_niveau(joueur, 2, "Zombies", description)


def niveau_3(joueur):
    """Niveau 3 : Entrée d'une grotte — Nains et Gobelins."""
    description = (
        "Une grotte inquiétante s'ouvre devant Silvio.\n"
        "Des Nains et Gobelins en gardent férocement l'entrée !"
    )
    return jouer_niveau(joueur, 3, "Nains et Gobelins", description)


def jouer_niveaux_1_a_3(joueur):
    """Enchaîne les niveaux 1, 2 et 3. Retourne True si les 3 sont réussis."""
    if not niveau_1(joueur):
        return False
    if not niveau_2(joueur):
        return False
    if not niveau_3(joueur):
        return False

    print("\nBravo ! Silvio a franchi les niveaux 1 à 3 !")
    return True


if __name__ == "__main__":
    from donnees import initialiser_joueur

    joueur_test = initialiser_joueur()
    jouer_niveaux_1_a_3(joueur_test)
