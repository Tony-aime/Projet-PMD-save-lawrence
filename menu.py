print("SAVE LAWRENCE")
def main_menu():

    print("1.New Game")
    print("2.Load Game")
    print("3.About")
    print("4.Exit")

    choix = input("> ")
    if choix == "1":
        new_game()
    elif choix == "2":
        load_game()
    elif choix == "3":
        about()
        main_menu()
    elif choix == "4":
        exit_game()
    else: 
        main_menu()                          



def new_game():
    print("ALLONS Y, Bonne chance!!")
def load_game():
    print("Chargement indisponible pour le moment")

def about():
    print("Save Lawrence est un Jeu cree par 3 scientifiques")
    print("(Yann, Lawrence et Silvio) ou le but est de sauver le prince")
    print("Lawrence qui a ete capture par le puissant Mechant Yann")
    print("Silvio parviendra t-il a le faire??")

def exit_game():
    print(" A la prochaine !")

main_menu()    
            
