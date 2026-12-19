"""L'affichage : tout ce qui dessine à l'écran, et seulement ça.

CONCEPT : le *rendu*. À chaque image (60 fois par seconde), on efface
l'écran et on redessine TOUT, du fond vers le premier plan :
  1. les tuiles de la carte,
  2. les unités par-dessus,
  3. le bandeau d'informations (HUD) en bas.
C'est la méthode du « peintre » : ce qu'on peint en dernier est devant.

Ces fonctions *lisent* l'état du jeu mais ne le modifient jamais.
"""

import pygame

from vinland import config


def draw_map(screen, world):
    ts = config.TILE_SIZE
    for y in range(world.height):
        for x in range(world.width):
            terrain = world.get(x, y)
            # Conversion coordonnées de la grille -> pixels à l'écran :
            # la tuile (x, y) commence au pixel (x * 32, y * 32).
            rect = pygame.Rect(x * ts, y * ts, ts, ts)
            pygame.draw.rect(screen, terrain.color, rect)
            # Un fin quadrillage pour bien voir les cases (épaisseur 1).
            pygame.draw.rect(screen, config.COLOR_GRID, rect, 1)


def draw_units(screen, units, selected, font):
    ts = config.TILE_SIZE
    for unit in units:
        center = (unit.x * ts + ts // 2, unit.y * ts + ts // 2)
        pygame.draw.circle(screen, unit.color, center, ts // 2 - 4)
        # La lettre de l'unité, centrée dans le cercle.
        label = font.render(unit.symbol, True, config.COLOR_TEXT)
        screen.blit(label, label.get_rect(center=center))
        if unit is selected:
            rect = pygame.Rect(unit.x * ts, unit.y * ts, ts, ts)
            pygame.draw.rect(screen, config.COLOR_SELECTION, rect, 3)


def draw_hud(screen, world, turns, selected, message, font):
    """Le HUD (« Head-Up Display ») : le bandeau d'informations."""
    top = world.height * config.TILE_SIZE
    pygame.draw.rect(screen, config.COLOR_HUD_BG,
                     (0, top, config.WINDOW_WIDTH, config.HUD_HEIGHT))

    terrain = world.get(selected.x, selected.y)
    line1 = (f"An {turns.year} — {turns.season} — Tour {turns.turn}    |    "
             f"{selected.name} ({selected.x}, {selected.y}) sur "
             f"{terrain.name.lower()} — mouvements : "
             f"{selected.moves_left}/{selected.max_moves}")
    line2 = message
    line3 = ("Flèches / pavé numérique : déplacer   Tab : changer d'unité   "
             "Entrée : fin du tour   Échap : quitter")

    screen.blit(font.render(line1, True, config.COLOR_TEXT), (8, top + 4))
    screen.blit(font.render(line2, True, config.COLOR_TEXT), (8, top + 23))
    screen.blit(font.render(line3, True, config.COLOR_TEXT_DIM),
                (8, top + 42))
