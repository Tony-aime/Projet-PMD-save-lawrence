# SAVE LAWRENCE — Jeu RPG en Python

**Projet de groupe — Algorithmique & Logique de Programmation (HETIC)**  
**Réalisateurs :** Yann, Lawrence et Silvio

---

## 1. Présentation du jeu

**SAVE LAWRENCE** est un jeu d'aventure (RPG) textuel en Python qui se joue dans la console.

Le prince **Lawrence** de l'Île Royale a été capturé et enfermé par le puissant méchant **Yann**.  
Le joueur incarne **Silvio**, qui doit se déplacer sur la carte de l'île, traverser **5 niveaux** dans l'ordre, combattre des ennemis, récolter des objets et vaincre Yann pour libérer Lawrence.

---

## 2. Comment lancer le jeu

1. Ouvre un terminal dans le dossier du projet (`PROJETS GROUPE PMD`).
2. Lance la commande :
   ```bash
   python LANCER_LE_JEU.py
   ```
3. Le menu principal s'affiche (`RPG.py`) :
   - `1. New Game` : démarre une nouvelle partie
   - `2. Load Game` : chargement (indisponible pour le moment)
   - `3. About` : présente le jeu et ses créateurs
   - `4. Exit` : quitte le jeu

---

## 3. Comment jouer (carte et commandes)

### La carte de l'Île Royale (`CARTE` dans `donnees.py`)
Le jeu utilise une **grille 4×5** (liste de listes) sur laquelle Silvio se déplace case par case :

```text
+-----+-----+-----+-----+-----+
| P(S)|  1  |  .  | ### |  5  |
+-----+-----+-----+-----+-----+
| ### | ### |  .  |  2  |  .  |
+-----+-----+-----+-----+-----+
| ### | ### |  .  |  .  |  3  |
+-----+-----+-----+-----+-----+
|  4  |  .  |  .  |  .  | ### |
+-----+-----+-----+-----+-----+
```

- `P` : position actuelle de Silvio
- `S` : case de départ `(0, 0)`
- `.` : chemin libre
- `###` (`#`) : chemin fermé (mur infranchissable)
- `1` à `5` : les 5 niveaux du jeu (`*` apparaît à côté d'un niveau une fois terminé)

### Commandes sur la carte
- **Déplacements** : `Z` (haut), `S` (bas), `Q` (gauche), `D` (droite) — ou `haut`, `bas`, `gauche`, `droite`
- `I` : afficher le statut de Silvio et son inventaire
- `P` : utiliser une pomme hors combat (`+3 vies`)
- `E` : commencer le niveau sur lequel Silvio se trouve
- `X` : retourner au menu principal

> Les niveaux doivent être réussis **dans l'ordre** (du niveau 1 au niveau 5). Avant le début de chaque niveau, le jeu annonce clairement son numéro et son nom.

---

## 4. Règles du jeu

### Silvio au départ (`donnees.py`)
- **Vies :** `5`
- **XP :** `3`
- **Inventaire de départ :** `Poing` (1), `Pied` (1), `Epee` (1), `Pomme` (0), `Feu divin` (0)
- **Mort :** si les vies de Silvio tombent à `0`, c'est Game Over (sauf contre Yann où il dispose de 3 tentatives).

### Attaques et objets
| Attaque / Objet | Effet | Consommable ? |
| :--- | :--- | :--- |
| **Poing** | Fait perdre **1 vie** à l'ennemi | Non (illimité) |
| **Pied** | Fait perdre **1 vie** à l'ennemi | Non (illimité) |
| **Epee** | Fait perdre **2 vies** à l'ennemi | Non (illimité) |
| **Pomme** | Redonne **+3 vies** à Silvio | Oui (`-1` du stock) |
| **Feu divin** | Fait perdre **6 vies** à l'ennemi | Oui (`-1` du stock) |
| **Ailes angéliques** | Permet de récupérer la clé de la prison (Niveau 5 uniquement) | Tirage final |

### Les 5 niveaux
| Niveau | Lieu | Défi / Ennemi | XP requis | Vies ennemi | Dégâts ennemi | Récompense de fin de niveau |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **1** | La Forêt | Serpents | 3 | 2 | 2 | `+5 XP`, `+5 vies`, 1 objet aléatoire |
| **2** | Le Cimetière | Zombies | 4 | 4 | 3 | `+5 XP`, `+5 vies`, 1 objet aléatoire |
| **3** | Entrée d'une grotte | Nains et Gobelins | 0 | 1 | 4 | `+5 XP`, `+5 vies`, 1 objet aléatoire |
| **4** | Le Lac de la devinette | 3 cours d'eau (`-2 vies` par chute) + devinette d'Audrey | — | — | — | `+5 XP`, `+5 vies`, 1 objet aléatoire |
| **5** | La Prison maudite | **Boss Final : Yann** + tirage des Ailes angéliques | 20 | 20 | 5 | Libération de Lawrence (**Victoire !**) |

### Détails des niveaux 4 et 5
- **Niveau 4 (Le Lac de la devinette)** :
  1. Silvio saute **3 cours d'eau** à la suite. Chaque chute coûte **2 vies**.
  2. Il rencontre **Audrey, la femme lucide**, qui lui pose la devinette : *« Qu'y a-t-il entre le ciel et la terre ? »* (bonne réponse : `et`). Après **3 mauvaises réponses**, il doit retraverser les 3 cours d'eau.
  3. En réussissant, Silvio gagne `+5 XP` (il atteint ainsi `23 XP`, suffisant pour affronter Yann qui demande `20 XP`), `+5 vies` et pioche un objet dans un coffre.
- **Niveau 5 (La Prison maudite)** :
  1. Combat sans fuite contre **Yann** (`20 vies`, `5 dégâts`).
  2. Si Silvio perd, il reprend des forces (`10 vies`) et peut retenter le combat (les vies déjà perdues par Yann restent enregistrées). Au bout de **3 défaites**, la partie recommence **depuis le tout début** (niveau 1).
  3. Une fois Yann vaincu, Silvio doit trouver les **Ailes angéliques** parmi **3 cartes** (`1` gagnante, `2` vides) en **2 essais**. S'il les trouve, il récupère la clé et libère Lawrence. Sinon, c'est Game Over.

---

## 5. Organisation simple des 7 fichiers du projet

Tous les modules reposent sur les **3 fichiers de base** : `donnees.py`, `inventaire.py` et `RPG.py`.

```text
                LANCER_LE_JEU.py  (lance le jeu et gère la carte)
               /       |        \
           RPG.py   niveaux_1_3.py   niveaux_4_5.py
                       \               /
                           combat.py
                          /         \
                  donnees.py     inventaire.py
```

### Rôle de chaque fichier

1. **`donnees.py`** — *La base de données du jeu*
   - Contient toutes les constantes : `VIES_DEPART`, `XP_DEPART`, `SOIN_POMME` (`3`), `DEGAT_FEU_DIVIN` (`6`), `GAIN_XP_VICTOIRE` (`5`), `GAIN_VIES_NIVEAU` (`5`).
   - Contient les dictionnaires `ENNEMIS`, `DEGATS_SILVIO`, `NIVEAUX`, `DESCRIPTION_CASE` et la carte `CARTE`.
   - Contient `initialiser_joueur()`, qui crée le dictionnaire de Silvio au début d'une partie (`VIES`, `XP`, `INVENTAIRE`, `POSITION`).

2. **`inventaire.py`** — *La gestion du sac de Silvio*
   - `ajouter_objet(inventaire, nom_objet)` : ajoute `+1` à la quantité d'un objet.
   - `piocher_objet()` : tire au hasard `"Pomme"` ou `"Feu divin"` avec `random.choice()`.
   - `afficher_inventaire(inventaire)` : affiche proprement tous les objets et leurs quantités.
   - `utiliser_pomme(joueur)` : consomme 1 pomme et ajoute `+3` vies (`SOIN_POMME`).
   - `utiliser_feu_divin(joueur, ennemi)` : consomme 1 feu divin et retire `6` vies à l'ennemi (`DEGAT_FEU_DIVIN`).

3. **`RPG.py`** — *Le menu principal*
   - Affiche le titre `SAVE LAWRENCE` et le menu (`1. New Game`, `2. Load Game`, `3. About`, `4. Exit`).
   - Gère les fonctions `main_menu()`, `new_game()`, `load_game()`, `about()` et `exit_game()`.

4. **`combat.py`** — *Le système de combat au tour par tour*
   - `creer_ennemi(nom_ennemi)` : crée une copie d'un ennemi de `donnees.ENNEMIS` (pour ne jamais modifier les données d'origine).
   - `xp_suffisant(joueur, ennemi)` : vérifie que Silvio a assez d'XP pour combattre.
   - `combat(joueur, nom_ennemi, ...)` : gère la boucle de combat avec 5 actions :
     1. Attaquer (`Poing`, `Pied`, `Epee`, ou `Feu divin`)
     2. Utiliser une pomme (`+3 vies`)
     3. Utiliser le Feu divin (`-6 vies` à l'ennemi)
     4. Voir l'inventaire
     5. Fuir (sauf contre le boss final Yann)
   - Applique la riposte de l'ennemi après chaque tour et donne `+5 XP` (`gagner_xp`) en cas de victoire.

5. **`niveaux_1_3.py`** — *Les 3 premiers niveaux*
   - Contient `niveau_1(joueur)` (*La Forêt* — Serpents), `niveau_2(joueur)` (*Le Cimetière* — Zombies) et `niveau_3(joueur)` (*Entrée d'une grotte* — Nains et Gobelins).
   - À la fin de chaque niveau réussi (`recompense_fin_niveau`), ajoute `+5 vies` et fait piocher un objet aléatoire ajouté à l'inventaire.

6. **`niveaux_4_5.py`** — *Les 2 derniers niveaux*
   - **Niveau 4** : `sauter_cours_eau(joueur)`, `devinette()`, `jouer_niveau_4(joueur)`.
   - **Niveau 5** : `piocher_carte_ailes()` (3 cartes mélangées avec `random.shuffle`, 2 essais sans remise) et `jouer_niveau_5(joueur)` (combat contre Yann avec 3 tentatives maximum).

7. **`LANCER_LE_JEU.py`** — *Le chef d'orchestre du jeu*
   - Lance le menu de `RPG.py`.
   - Affiche la carte graphique (`afficher_carte`) et gère les déplacements (`deplacer_joueur`) en bloquant les bords et les murs `#`.
   - Annonce clairement chaque niveau et son nom (`annoncer_et_lancer_niveau`) avant de le démarrer.
   - Enchaîne les 5 niveaux jusqu'à la victoire finale ou le retour au menu principal.

---

## 6. Notions Python utilisées dans le projet

- **Variables et constantes** : vies, XP, dégâts, bonus.
- **Dictionnaires** : joueur, ennemis, inventaire, niveaux, descriptions des cases.
- **Listes et listes bidirectionnelles** : la carte `CARTE` (4 lignes × 5 colonnes), les cartes du niveau 5, les options d'attaque.
- **Fonctions et découpage en modules (`import`)** : séparation claire par responsabilité entre les 7 fichiers.
- **Structures de contrôle (`if / elif / else`, `while`, `for`)** : menus, déplacements, tours de combat, essais limités.
- **Module standard `random`** : pioche aléatoire d'objets et mélange des 3 cartes du niveau 5.
