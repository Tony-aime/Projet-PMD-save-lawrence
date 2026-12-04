def niveau_4():
    print("bienvenu au niveau 4\n")
    print("lac de la devinette\n")


def sauter_cour_eau(vie):
    i = 1
    
    while i <= 3:
        print("Cours d'eau numéro", i)
        choix = input("Réussis-tu à sauter ? (oui/non) : ")

        if choix == "non":
            vie = vie - 2
            print("tu es tombé dans le lac ! tu perds 2 vie.")

        print("vie restante :", vie)
        if vie <= 0:
            print("Game Over ! Silvio est mort.")
            return vie

        print("Tu passes au cours d'eau suivant.")    
        i = i + 1

    print("Tu as terminé les trois cours d'eau !")
    print("Tu rencontres maintenant la femme à l'énigme.")

    return vie

niveau_4()
sauter_cour_eau(12)