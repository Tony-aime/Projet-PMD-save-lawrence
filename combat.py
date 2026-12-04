DEGATS_ATTAQUES = {
    "poing": 1,
    "pied": 1
    "epee": 2,
}
SOIN_POMME = 3
DEGATS_FEU_DIVIN = 6
XP_VICTOIRE = 5

def verifier_xp(joueur, ennemi):
    """Retourne True si Silvio a assez d'XP pour affronter l'ennemi."""
    return joueur["xp"] >= ennemi["xp"]