import niveau4
import niveau5
vie = niveau4.jouer_niveau_4()
if vie > 0:
    vie = vie + 5
    print("Bonus de 5 vies !")
    print("Vies disponibles pour le niveau 5 :", vie)
    vie = niveau5.jouer_niveau_5(vie)