def initialiser_joueur():
    return {
        "nom": "Silvio",
        "vies": 5,
        "xp": 3,
        "niveau": 1,
        "inventaire": {"Épée": 1}
    }

def afficher_statut(joueur):
    print("\n=== STATUT DE SILVIO ===")
    print("Nom :", joueur["nom"])
    print("Niveau :", joueur["niveau"])
    print("Vies :", joueur["vies"])
    print("XP :", joueur["xp"])
    print("Inventaire :", joueur["inventaire"])
    print("========================\n")

if __name__ == "__main__":
    joueur = initialiser_joueur()
    afficher_statut(joueur)