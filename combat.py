# combat.py
# Gestion des combats de SAVE LAWRENCE
# Dépend de donnees.py et inventaire.py

from donnees import ENNEMIS, DEGATS_SILVIO, SOIN_POMME, DEGAT_FEU_DIVIN, GAIN_XP_VICTOIRE
from inventaire import afficher_inventaire, utiliser_pomme, utiliser_feu_divin


def creer_ennemi(nom_ennemi):
    """Crée une copie fraîche d'un ennemi depuis donnees.ENNEMIS."""
    modele = ENNEMIS[nom_ennemi]
    return {
        "NOM": nom_ennemi,
        "XP": modele["XP"],
        "VIES": modele["VIES"],
        "DEGATS": modele["DEGATS"],
    }


def xp_suffisant(joueur, ennemi):
    """Vérifie si Silvio possède assez d'XP pour affronter l'ennemi."""
    return joueur["XP"] >= ennemi["XP"]


def gagner_xp(joueur):
    """Ajoute l'XP de victoire au joueur."""
    joueur["XP"] = joueur["XP"] + GAIN_XP_VICTOIRE
    print(f"Silvio gagne {GAIN_XP_VICTOIRE} XP ! Total : {joueur['XP']} XP.")


def armes_disponibles(joueur):
    """Retourne la liste des attaques disponibles selon l'inventaire du joueur."""
    options = []
    for arme, degats in DEGATS_SILVIO.items():
        if joueur["INVENTAIRE"].get(arme, 0) > 0:
            options.append((arme, degats, None))

    nb_feu = joueur["INVENTAIRE"].get("Feu divin", 0)
    if nb_feu > 0:
        options.append(("Feu divin", DEGAT_FEU_DIVIN, nb_feu))

    return options


def choisir_attaque(joueur):
    """Affiche les attaques disponibles et retourne le nom de l'attaque choisie (ou None)."""
    options = armes_disponibles(joueur)

    while True:
        print("\nAvec quoi veux-tu attaquer ?")
        for index, (nom, degats, quantite) in enumerate(options, start=1):
            if quantite is None:
                print(f"{index}. {nom} (fait perdre {degats} vie(s))")
            else:
                print(f"{index}. {nom} (fait perdre {degats} vies - {quantite} en stock)")
        print("0. Retour")

        choix = input("> ").strip()
        if choix == "0":
            return None
        if choix.isdigit() and 1 <= int(choix) <= len(options):
            return options[int(choix) - 1][0]

        print("Choix invalide, réessaie.")


def attaquer_ennemi(joueur, ennemi, nom_attaque):
    """Applique l'attaque choisie par Silvio sur l'ennemi."""
    if nom_attaque == "Feu divin":
        utiliser_feu_divin(joueur, ennemi)
        print(f"Vies restantes de {ennemi['NOM']} : {ennemi['VIES']}")
    else:
        degats = DEGATS_SILVIO[nom_attaque]
        ennemi["VIES"] = ennemi["VIES"] - degats
        if ennemi["VIES"] < 0:
            ennemi["VIES"] = 0
        print(f"Silvio attaque avec {nom_attaque} et fait perdre {degats} vie(s) à {ennemi['NOM']} !")
        print(f"Vies restantes de {ennemi['NOM']} : {ennemi['VIES']}")


def riposte_ennemi(ennemi, joueur):
    """L'ennemi riposte contre Silvio."""
    degats = ennemi["DEGATS"]
    joueur["VIES"] = joueur["VIES"] - degats
    if joueur["VIES"] < 0:
        joueur["VIES"] = 0
    print(f"{ennemi['NOM']} riposte ! Silvio perd {degats} vie(s).")
    print(f"Vies restantes de Silvio : {joueur['VIES']}")


def combat(joueur, nom_ennemi, autoriser_fuite=True, ennemi_existant=None):
    """
    Lance un combat au tour par tour entre Silvio et un ennemi de donnees.ENNEMIS.
    Retourne : "victoire", "defaite", "fuite" ou "trop_faible".
    """
    ennemi = ennemi_existant if ennemi_existant is not None else creer_ennemi(nom_ennemi)

    print("\n" + "=" * 45)
    print(f"COMBAT : Silvio contre {ennemi['NOM']}")
    print("=" * 45)

    if not xp_suffisant(joueur, ennemi):
        print(
            f"Tu n'as pas assez d'XP pour affronter {ennemi['NOM']} ! "
            f"(Requis : {ennemi['XP']} XP, actuel : {joueur['XP']} XP)"
        )
        return "trop_faible"

    while joueur["VIES"] > 0 and ennemi["VIES"] > 0:
        nb_pommes = joueur["INVENTAIRE"].get("Pomme", 0)
        nb_feu = joueur["INVENTAIRE"].get("Feu divin", 0)

        print(
            f"\nSilvio : {joueur['VIES']} vie(s) | {joueur['XP']} XP  VS  "
            f"{ennemi['NOM']} : {ennemi['VIES']} vie(s) (Dégâts : {ennemi['DEGATS']})"
        )
        print("Que veux-tu faire ?")
        print("1. Attaquer (Poing / Pied / Epee / Feu divin)")
        print(f"2. Utiliser une pomme (+{SOIN_POMME} vies | {nb_pommes} en stock)")
        print(f"3. Utiliser le Feu divin (-{DEGAT_FEU_DIVIN} vies à l'ennemi | {nb_feu} en stock)")
        print("4. Voir l'inventaire")
        if autoriser_fuite:
            print("5. Fuir")

        choix = input("> ").strip()

        if choix == "1":
            attaque = choisir_attaque(joueur)
            if attaque is None:
                continue
            attaquer_ennemi(joueur, ennemi, attaque)
        elif choix == "2":
            if nb_pommes > 0:
                utiliser_pomme(joueur)
                print(f"Vies actuelles de Silvio : {joueur['VIES']}")
            else:
                utiliser_pomme(joueur)
                continue
        elif choix == "3":
            if nb_feu > 0:
                utiliser_feu_divin(joueur, ennemi)
                print(f"Vies restantes de {ennemi['NOM']} : {ennemi['VIES']}")
            else:
                utiliser_feu_divin(joueur, ennemi)
                continue
        elif choix == "4":
            afficher_inventaire(joueur["INVENTAIRE"])
            continue
        elif choix == "5" and autoriser_fuite:
            print("Silvio prend la fuite ! Aucun gain d'XP.")
            return "fuite"
        else:
            print("Choix invalide, réessaie.")
            continue

        if ennemi["VIES"] > 0:
            riposte_ennemi(ennemi, joueur)

    if joueur["VIES"] <= 0:
        print(f"\nSilvio a été vaincu par {ennemi['NOM']}...")
        return "defaite"

    print(f"\nBravo ! Silvio a vaincu {ennemi['NOM']} !")
    gagner_xp(joueur)
    return "victoire"


if __name__ == "__main__":
    from donnees import initialiser_joueur

    joueur_test = initialiser_joueur()
    print("Résultat du combat :", combat(joueur_test, "Serpents"))
