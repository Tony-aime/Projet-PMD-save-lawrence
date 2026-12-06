
import random


cartes = ["ailes angéliques", "vide", "vide"]


def niveau_5():
    print("Bienvenue au niveau 5\n")
    print("La prison maudite - The Final Boss\n")


def piocher_carte():
    i = 1

    while i <= 2:
        carte = random.choice(cartes)

        print("pioche une carte")

        if carte == "ailes angéliques":
            print("Bravo ! Tu as trouvé les ailes angéliques.")
            return True

        else:
            print("Carte vide ! Réessaie.")
            i = i + 1

    print("Tu n'as pas trouvé les ailes angéliques. Game Over !")
    return False


def combat_yann(vie_silvio, defaites, vie_yann):

    print("Yann apparait devant Silvio !")

    degats_yann = 5

    print("Yann possède", vie_yann, "vies.")
    print("Yann inflige", degats_yann, "points de dégâts.")

    while vie_silvio > 0 and vie_yann > 0:

        choix = input("Veux-tu attaquer Yann ? (oui/non) : ")

        if choix == "oui":

            vie_yann = vie_yann - 5

            print("Silvio attaque Yann ! Yann perd 5 vies.")
            print("Vies restantes de Yann :", vie_yann)

            if vie_yann > 0:

                vie_silvio = vie_silvio - degats_yann

                print("Yann riposte ! Silvio perd", degats_yann, "vies.")
                print("Vies restantes de Silvio :", vie_silvio)

        else:
            print("Silvio hésite et ne frappe pas Yann.")

        if vie_silvio <= 0:

            print("Game Over ! Yann a vaincu Silvio.")

            defaites = defaites + 1

            print("Nombre de défaites :", defaites)

        if vie_yann <= 0:

            print("Bravo ! Silvio a vaincu Yann !")

            reussite = piocher_carte()

            if reussite == True:

                print("Tu obtiens la clé !")
                print("Lawrence est maintenant libre !")
                print("Lawrence : Merci de m'avoir libéré et d'avoir fini le jeu.")

            else:
                print("Game Over ! Tu n'as pas pu libérer Lawrence.")

    return [vie_silvio, defaites, vie_yann]


def jouer_niveau_5(vie):

    niveau_5()

    xp = 3
    defaites = 0
    vie_yann = 20

    while defaites < 3:

        resultat = combat_yann(vie, defaites, vie_yann)

        vie = resultat[0]
        defaites = resultat[1]
        vie_yann = resultat[2]

        if vie_yann <= 0:
            break

        if vie <= 0 and defaites < 3:

            vie = 5

            print("Silvio récupère 5 vies pour recommencer le combat.")
            print("Silvio possède maintenant", vie, "vies.")

    if defaites >= 3:

        print("Tu as perdu 3 fois contre Yann !")
        print("La partie recommence depuis le début.")

        vie = 5
        xp = 3
        defaites = 0
        vie_yann = 20

        print("Silvio recommence avec", vie, "vies.")
        print("Silvio possède", xp, "XP.")

    print("Vies finales de Silvio :", vie)

    return vie


