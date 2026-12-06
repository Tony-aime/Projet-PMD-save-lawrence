import random

objets = ["pommes guérisseuses", "feu divin"]


def niveau_4():
    print("bienvenu au niveau 4\n")
    print("lac de la devinette\n")


def sauter_cour_eau(vie):
    i = 1

    while i <= 3:
        print("Cours d'eau numéro\n", i)
        choix = input("Réussis-tu à sauter ? (oui/non) :\n ")

        if choix == "non":
            vie = vie - 2
            print("tu es tombé dans le lac ! tu perds 2 vie.\n")

        print("vie restante :\n", vie)

        if vie <= 0:
            print("Game Over ! Silvio est mort.\n")
            return vie

        if i < 3:
            print("Tu passes au cours d'eau suivant.\n")

        i = i + 1

    print("Tu as terminé les trois cours d'eau !\n")
    print("Tu rencontres maintenant la femme à l'énigme.\n")

    return vie


def devinette():
    i = 1

    while i <= 3:
        reponse = input("que il y-t-il entre le ciel et la terre ?\n ")

        if reponse == "et":
            print("bravo ! tu a donné la bonne reponse.\n ")
            print("tu as gagné le droit de piocher un objet !\n ")
            return True
        else:
            print("mauvaise reponse ! Reessaie.\n ")
            i = i + 1

    return False


def piocher_objet():
    print("tu arrives devant un coffre mysterieux.\n ")
    objet = random.choice(objets)
    print("tu as obtenu :", objet)


def jouer_niveau_4():
    niveau_4()

    vie = 6
    reussite = False

    while reussite == False:
        vie = sauter_cour_eau(vie)

        if vie <= 0:
            break

        reussite = devinette()

        if reussite == True:
            piocher_objet()

    print("Vies restantes après le niveau 4 :", vie)

    return vie