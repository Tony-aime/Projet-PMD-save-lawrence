import random

from donnees import SOIN_POMME, DEGAT_FEU_DIVIN

def ajouter_objet(inventaire, nom_objet):
    if nom_objet in inventaire:
        inventaire[nom_objet] = inventaire[nom_objet] + 1
    else:
        inventaire[nom_objet] =  1
    return inventaire

def piocher_objet():

    objets_possibles = ["Pomme", "Feu divin"]

    objet_gagne = random.choice(objets_possibles)

    return objet_gagne

def afficher_inventaire(inventaire):

    print("--------- INVENTAIRE ---------")

    for nom_objet, quantite in inventaire.items():
        print(nom_objet, ":", quantite)

    print("------------------------------")

# ETAPE 4 : UTILISER UNE POMME
def utiliser_pomme(joueur):

    if joueur["INVENTAIRE"]["Pomme"] > 0:

        joueur["INVENTAIRE"]["Pomme"] = joueur["INVENTAIRE"]["Pomme"] - 1

        joueur["VIES"] = joueur["VIES"] + SOIN_POMME

        print("Silvio a utilisé une pomme et récupère 3 vies !")

    else:

        print("Silvio ne possède aucune pomme !")


# ETAPE 5 : UTILISER LE FEU DIVIN
def utiliser_feu_divin(joueur, ennemi):

    if joueur["INVENTAIRE"]["Feu divin"] > 0:

        joueur["INVENTAIRE"]["Feu divin"] = joueur["INVENTAIRE"]["Feu divin"] - 1

        ennemi["VIES"] = ennemi["VIES"] - DEGAT_FEU_DIVIN

        if ennemi["VIES"] < 0:
            ennemi["VIES"] = 0

        print("Le feu divin a été utilisé °°°°°° !")
        print("L'ennemi a perdu 6 vies !")

    else:

        print("Silvio ne possède aucun feu divin !")
