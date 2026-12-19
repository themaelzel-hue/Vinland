"""Réglages globaux du jeu.

CONCEPT : on regroupe tous les « nombres magiques » (tailles, couleurs,
vitesse...) dans un seul fichier. Si tu veux une carte plus grande ou des
tuiles plus petites, tu changes une valeur ici, et tout le reste suit.
"""

# --- La carte ---------------------------------------------------------------
TILE_SIZE = 32  # Taille d'une tuile à l'écran, en pixels (32 x 32).
MAP_WIDTH = 30  # Nombre de tuiles en largeur.
MAP_HEIGHT = 20  # Nombre de tuiles en hauteur.

# Graine du hasard. Avec la même graine, on obtient toujours la même carte :
# très pratique pour déboguer. Mets None pour une carte différente à chaque
# partie (comme le prévoit le design doc).
MAP_SEED = 1000  # Clin d'œil à l'an 1000 !

# --- La fenêtre -------------------------------------------------------------
HUD_HEIGHT = 64  # Hauteur du bandeau d'informations en bas de l'écran.
WINDOW_WIDTH = MAP_WIDTH * TILE_SIZE
WINDOW_HEIGHT = MAP_HEIGHT * TILE_SIZE + HUD_HEIGHT
WINDOW_TITLE = "Vinland — prototype"
FPS = 60  # Images par seconde : combien de fois par seconde on redessine.

# --- Les couleurs (Rouge, Vert, Bleu), de 0 à 255 ---------------------------
COLOR_HUD_BG = (30, 30, 40)
COLOR_TEXT = (235, 235, 220)
COLOR_TEXT_DIM = (150, 150, 140)
COLOR_GRID = (0, 0, 0)
COLOR_SELECTION = (255, 215, 0)  # Or : le contour de l'unité sélectionnée.
