VIES_DEPART = 5
XP_DEPART = 3

ENNEMIS = {

"Serpents" : {
    "XP" : 3,
    "VIES" : 2,
    "DEGATS" :2
} ,

"Zombies" : {
    "XP" : 4,
    "VIES" : 4,
    "DEGATS" :3
} ,
 
"Nains et Gobelins" : {
    "XP" : 0,
    "VIES" : 1,
    "DEGATS" : 4
} ,

"Yann" : {
    "XP" : 20,
    "VIES" : 20,
    "DEGATS" :5
} 


}

DEGATS_SILVIO = {
    "Poing" : 1,
    "Pied"  : 1,
    "Epee"  : 2 
}

SOIN_POMME = 3
DEGAT_FEU_DIVIN = 6

GAIN_XP_VICTOIRE = 5
GAIN_VIES_NIVEAU = 5

NIVEAUX = {
    1 : "La Forêt",
    2 : "Le Cimetière",
    3 : "Entrée d'une grotte",
    4 : "Le Lac de la devinette",
    5 : "La Prison maudite"
}

CARTE = [
    ["S","1",".","#","5"],
    ["#","#",".","2","."],
    ["#","#",".",".","3"],
    ["4",".",".",".","#"]
]

DESCRIPTION_CASE = {
    "S" : "La case depart",
    "." : "Chemin libre",
    "#" :  "Chemin Fermé",
     "1"  : "Niveau  1",
     "2"  : "Niveau 2",
     "3"  : "Niveau 3",
     "4"  : "Niveau 4",
     "5"  : "Niveau 5"
}

def initialiser_joueur():
    joueur = {
        "VIES" : VIES_DEPART,
        "XP" : XP_DEPART,
        "INVENTAIRE": {
    "Poing": 1,
    "Pied": 1,
    "Epee": 1,
    "Pomme": 0,
    "Feu divin": 0
},
        "POSITION" : (0,0)

    }
    return joueur
