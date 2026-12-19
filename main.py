"""Point d'entrée du jeu : lance la fenêtre et la *boucle de jeu*.

Pour jouer :   python main.py

CONCEPT CENTRAL D'UN MOTEUR DE JEU : la boucle de jeu (« game loop »).
Un jeu est un programme qui tourne en boucle, des dizaines de fois par
seconde, et qui répète toujours les trois mêmes étapes :

    tant que le jeu tourne :
        1. ENTRÉES   : lire ce que fait le joueur (clavier, souris...)
        2. MISE À JOUR : changer l'état du jeu selon les règles
        3. RENDU     : redessiner l'écran à partir de l'état du jeu

Tout le reste (cartes, unités, combats, colonies) vient se brancher sur
cette boucle.
"""

import sys

import pygame

from vinland import config
from vinland.render import draw_hud, draw_map, draw_units
from vinland.turns import TurnManager
from vinland.units import create_starting_units
from vinland.world import find_landing_site, generate_map

# Quelle touche déplace dans quelle direction : (dx, dy).
# Un dictionnaire évite une longue série de « if touche == ... ».
# Le pavé numérique permet les diagonales (7 = haut-gauche, 3 = bas-droite).
KEY_DIRECTIONS = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_KP8: (0, -1),
    pygame.K_KP2: (0, 1),
    pygame.K_KP4: (-1, 0),
    pygame.K_KP6: (1, 0),
    pygame.K_KP7: (-1, -1),
    pygame.K_KP9: (1, -1),
    pygame.K_KP1: (-1, 1),
    pygame.K_KP3: (1, 1),
}


def main():
    # --- Initialisation (une seule fois, avant la boucle) -----------------
    pygame.init()
    screen = pygame.display.set_mode(
        (config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
    pygame.display.set_caption(config.WINDOW_TITLE)
    # L'horloge sert à limiter la boucle à FPS tours par seconde, pour ne
    # pas faire chauffer le processeur pour rien.
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 22)  # None = police par défaut de pygame.

    # L'ÉTAT DU JEU : tout ce qui décrit la partie à un instant donné.
    world = generate_map(config.MAP_WIDTH, config.MAP_HEIGHT, config.MAP_SEED)
    land_pos, sea_pos = find_landing_site(world)
    units = create_starting_units(land_pos, sea_pos)
    turns = TurnManager(units)
    selected_index = 0  # Quelle unité le joueur contrôle (0 = la première).
    message = "Bienvenue au Vinland ! Ton drakkar vient d'atteindre la côte."

    # --- La boucle de jeu --------------------------------------------------
    running = True
    while running:
        selected = units[selected_index]

        # 1. ENTRÉES : pygame range tout ce qui s'est passé (touches, clics,
        #    fermeture de fenêtre...) dans une file d'« événements ».
        for event in pygame.event.get():
            if event.type == pygame.QUIT:  # Clic sur la croix de la fenêtre.
                running = False
            elif event.type == pygame.KEYDOWN:  # Une touche vient d'être enfoncée.
                # 2. MISE À JOUR : on applique les règles du jeu.
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in KEY_DIRECTIONS:
                    dx, dy = KEY_DIRECTIONS[event.key]
                    message = selected.try_move(world, dx, dy)
                elif event.key == pygame.K_TAB:
                    # Le % (modulo) fait « boucler » : après la dernière
                    # unité, on revient à la première.
                    selected_index = (selected_index + 1) % len(units)
                    selected = units[selected_index]
                    message = f"{selected.name} sélectionné."
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    turns.end_turn()
                    message = (f"Début du tour {turns.turn} : les unités "
                               "récupèrent leurs mouvements.")

        # 3. RENDU : on redessine tout, du fond vers l'avant.
        draw_map(screen, world)
        draw_units(screen, units, selected, font)
        draw_hud(screen, world, turns, selected, message, font)
        # On a dessiné sur une image « cachée » ; flip() l'affiche d'un coup.
        # Ça évite le scintillement (technique du « double buffering »).
        pygame.display.flip()

        clock.tick(config.FPS)  # Attend ce qu'il faut pour tenir 60 i/s.

    pygame.quit()
    sys.exit()


# Ce test vaut vrai seulement si on lance CE fichier directement
# (python main.py), et pas si un autre fichier l'importe.
if __name__ == "__main__":
    main()
