# Vinland

Jeu de stratégie au tour par tour inspiré de *Colonization* : des Vikings
débarquent en Amérique vers l'an 1000. Projet pédagogique pour apprendre à
construire un moteur de jeu et un jeu en Python.

## Prototype n°1 : la carte à tuiles

Ce premier prototype contient :

- une **carte à tuiles** générée au hasard (océan, plaine, forêt) ;
- deux **unités** : un drakkar (D) qui navigue et un jarl (J) qui marche ;
- un **système de tours** avec les saisons du design doc
  (printemps 3 tours, été 4, automne 3, hiver 4).

### Installer et lancer

Il faut Python 3.11 ou plus récent. Dans un terminal, depuis ce dossier :

```
pip install -r requirements.txt
python main.py
```

On utilise **pygame-ce**, la version de pygame maintenue par la communauté.
Elle s'utilise exactement comme pygame (`import pygame`). N'installe pas les
deux en même temps : ils se marchent dessus.

### Commandes

| Touche | Action |
|---|---|
| Flèches | Déplacer l'unité sélectionnée |
| Pavé numérique (1-9) | Déplacer, diagonales comprises |
| Tab | Passer à l'unité suivante |
| Entrée | Finir le tour |
| Échap | Quitter |

### Règles du prototype

- Chaque unité a des **points de mouvement** par tour : 4 pour le drakkar,
  2 pour le jarl.
- Entrer en plaine ou en mer coûte 1 point, entrer en forêt en coûte 2.
  S'il manque des points, l'unité peut quand même entrer mais finit son tour.
- Le drakkar reste sur l'eau, le jarl reste sur la terre.
- La touche Entrée passe au tour suivant : tout le monde récupère ses points.

## Comment le code est organisé

```
main.py              La boucle de jeu : entrées -> mise à jour -> rendu
vinland/
    config.py        Tous les réglages (taille de la carte, couleurs...)
    world.py         Terrains, carte, génération de l'île
    units.py         Les unités et leurs règles de déplacement
    turns.py         Le compteur de tours, les années et les saisons
    render.py        Le dessin à l'écran (le seul fichier, avec main.py, qui utilise pygame)
tests/
    test_logic.py    Tests automatiques des règles
```

## Les concepts à retenir

1. **La boucle de jeu** (`main.py`). Un jeu répète sans cesse trois étapes :
   lire les touches, appliquer les règles, redessiner l'écran.
2. **La carte à tuiles** (`world.py`). Le monde est une grille ; chaque case
   connaît seulement son type de terrain. Les règles deviennent des tests
   simples (« est-ce de l'eau ? »).
3. **Séparer la logique et l'affichage.** `world.py`, `units.py` et
   `turns.py` n'importent pas pygame. On peut donc les tester sans fenêtre,
   et changer l'affichage sans toucher aux règles.
4. **La génération procédurale** (`generate_map`). Des règles fabriquent la
   carte. La *graine* (`MAP_SEED` dans `config.py`) permet de retrouver
   la même carte ; mets `None` pour en avoir une nouvelle à chaque partie.
5. **Le tour par tour** (`turns.py`). Le temps n'avance que quand le joueur
   appuie sur Entrée.

## Lancer les tests

```
python -m unittest -v
```

## Idées d'exercices pour la suite

- Ajouter un terrain **Montagne** infranchissable dans `world.py`.
- Sélectionner une unité en **cliquant** dessus (événement
  `pygame.MOUSEBUTTONDOWN`).
- Faire **embarquer** le jarl sur le drakkar quand il marche sur sa case.
- Ajouter le **brouillard de guerre** : les cases jamais vues restent noires.
- Utiliser de vraies **images** de tuiles au lieu de rectangles de couleur.
