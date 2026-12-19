"""Le monde : les types de terrain, la carte et sa génération.

CONCEPT CLÉ : une carte à tuiles (« tilemap »).
Au lieu de dessiner un grand paysage d'un seul bloc, on découpe le monde en
une grille de petites cases identiques : les *tuiles*. Chaque case retient
seulement *quel type de terrain* elle contient. C'est la technique de
Colonization, Civilization, Zelda, Pokémon...

Avantages :
  - la carte est juste un tableau en 2 dimensions, facile à parcourir ;
  - les règles du jeu (« un bateau ne va pas sur la forêt ») deviennent de
    simples tests sur le type de la tuile.

IMPORTANT : ce fichier n'utilise PAS pygame. La *logique* du jeu est séparée
de l'*affichage*. On peut donc tester la carte sans ouvrir de fenêtre
(voir le dossier tests/), et un jour changer de moteur graphique sans tout
réécrire.
"""

import random
from dataclasses import dataclass


@dataclass(frozen=True)
class Terrain:
    """Un type de terrain. `frozen=True` = on ne peut plus le modifier.

    Il n'existe qu'UN objet Terrain par type (une seule « Forêt »), partagé
    par toutes les tuiles de forêt. C'est économe : la carte ne stocke que
    des références vers ces quelques objets.
    """

    name: str  # Nom affiché au joueur.
    color: tuple  # Couleur de la tuile (en attendant de vraies images).
    is_water: bool  # True si c'est de l'eau (pour les bateaux).
    move_cost: int  # Points de mouvement pour ENTRER sur cette tuile.


# Les terrains du prototype. Le design doc (phase 1) prévoit aussi côte,
# montagne et rivières : on les ajoutera plus tard, sur le même modèle.
OCEAN = Terrain("Océan", (30, 70, 140), is_water=True, move_cost=1)
PLAINE = Terrain("Plaine", (120, 170, 80), is_water=False, move_cost=1)
FORET = Terrain("Forêt", (35, 100, 45), is_water=False, move_cost=2)


class Map:
    """La carte : une grille de `width` x `height` tuiles.

    Coordonnées : (x, y) avec x = colonne (vers la droite) et y = ligne
    (vers le bas). La case (0, 0) est en haut à gauche, comme à l'écran.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height
        # Une liste de lignes ; chaque ligne est une liste de Terrain.
        # On accède à une case avec self.tiles[y][x] (ligne d'abord !).
        self.tiles = [[OCEAN for _ in range(width)] for _ in range(height)]

    def in_bounds(self, x, y):
        """Vrai si (x, y) est bien à l'intérieur de la carte."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get(self, x, y):
        return self.tiles[y][x]

    def set(self, x, y, terrain):
        self.tiles[y][x] = terrain

    def neighbors(self, x, y):
        """Les 8 cases autour de (x, y) qui existent sur la carte."""
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if (dx, dy) != (0, 0) and self.in_bounds(x + dx, y + dy):
                    yield x + dx, y + dy


def generate_map(width, height, seed=None):
    """Génère une carte au hasard : une grande île boisée dans l'océan.

    CONCEPT : la génération procédurale. Plutôt que de dessiner la carte à la
    main, on écrit des *règles* qui la fabriquent. Ici, trois étapes :
      1. une île : plus on est près du centre, plus on a de chances d'être
         sur la terre ferme ;
      2. on « lisse » la côte pour éviter les cases isolées ;
      3. on sème des forêts, puis on les fait pousser en bosquets.

    HYPOTHÈSE : une seule île au centre suffit pour ce premier prototype.
    """
    # Un générateur de hasard à nous, initialisé avec la graine : la même
    # graine donne toujours la même suite de nombres, donc la même carte.
    rng = random.Random(seed)
    world = Map(width, height)

    # --- Étape 1 : la forme de l'île --------------------------------------
    cx, cy = width / 2, height / 2  # Le centre de la carte.
    for y in range(height):
        for x in range(width):
            # Distance au centre, ramenée entre 0 (centre) et ~1 (bord).
            dx = (x - cx) / (width / 2)
            dy = (y - cy) / (height / 2)
            distance = (dx * dx + dy * dy) ** 0.5
            # Un peu de hasard pour que la côte ne soit pas un cercle parfait.
            if distance + rng.uniform(-0.25, 0.25) < 0.7:
                world.set(x, y, PLAINE)

    # --- Étape 2 : lisser la côte (un « automate cellulaire ») ------------
    # Règle : une case devient terre si 5 voisins ou plus sont de la terre,
    # et océan si 3 ou moins. On applique la règle deux fois.
    for _ in range(2):
        new_tiles = [row[:] for row in world.tiles]  # Copie de la carte.
        for y in range(height):
            for x in range(width):
                land = sum(
                    1 for nx, ny in world.neighbors(x, y)
                    if not world.get(nx, ny).is_water
                )
                if land >= 5:
                    new_tiles[y][x] = PLAINE
                elif land <= 3:
                    new_tiles[y][x] = OCEAN
        # On travaille sur une copie pour que chaque case regarde l'ÉTAT
        # D'AVANT, et pas des voisins déjà modifiés pendant ce passage.
        world.tiles = new_tiles

    # --- Étape 3 : les forêts ---------------------------------------------
    # On sème quelques graines de forêt, puis chaque plaine voisine d'une
    # forêt a une chance de devenir forêt à son tour : ça forme des bosquets.
    for y in range(height):
        for x in range(width):
            if world.get(x, y) is PLAINE and rng.random() < 0.15:
                world.set(x, y, FORET)
    for _ in range(2):
        for y in range(height):
            for x in range(width):
                if world.get(x, y) is PLAINE:
                    near_forest = any(
                        world.get(nx, ny) is FORET
                        for nx, ny in world.neighbors(x, y)
                    )
                    if near_forest and rng.random() < 0.2:
                        world.set(x, y, FORET)

    return world


def find_landing_site(world):
    """Trouve où débarquent les Vikings : une plaine au bord de l'eau, et une
    case d'océan juste à côté pour le drakkar.

    Renvoie ((x_terre, y_terre), (x_mer, y_mer)).

    HYPOTHÈSE : le nord est en haut et l'est à droite. Les Vikings arrivent
    du Groenland, donc de l'est : on cherche en partant de la colonne la plus
    à droite.
    """
    for x in reversed(range(world.width)):
        for y in range(world.height):
            if world.get(x, y) is not PLAINE:
                continue
            for nx, ny in world.neighbors(x, y):
                if world.get(nx, ny).is_water:
                    return (x, y), (nx, ny)
    raise ValueError("Aucun lieu de débarquement sur cette carte.")
