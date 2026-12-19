"""Les unités : ce qui se déplace sur la carte.

CONCEPT : une *classe* décrit un modèle (« une unité a un nom, une position,
des points de mouvement... »), et chaque unité du jeu est un *objet* créé à
partir de ce modèle. Le drakkar et le jarl sont deux objets de la même classe
Unit, avec des valeurs différentes.

Comme world.py, ce fichier n'utilise pas pygame : c'est de la pure logique.
"""


class Unit:
    def __init__(self, name, symbol, x, y, max_moves, naval, color):
        self.name = name  # Nom affiché, ex. « Drakkar ».
        self.symbol = symbol  # Lettre dessinée sur la tuile, ex. « D ».
        self.x = x
        self.y = y
        # Points de mouvement : le « budget » de déplacement pour UN tour.
        # Chaque case coûte des points (1 en plaine, 2 en forêt...).
        self.max_moves = max_moves
        self.moves_left = max_moves
        self.naval = naval  # True = navire : ne va que sur l'eau.
        self.color = color

    def can_enter(self, terrain):
        """Règle de terrain : un navire sur l'eau, un piéton sur la terre."""
        return terrain.is_water == self.naval

    def try_move(self, world, dx, dy):
        """Essaie de déplacer l'unité de (dx, dy). Renvoie un message texte.

        On vérifie les règles dans l'ordre, et on s'arrête à la première qui
        bloque. C'est un schéma très courant : « valider, puis agir ».
        """
        nx, ny = self.x + dx, self.y + dy

        if not world.in_bounds(nx, ny):
            return "Impossible : c'est le bord du monde connu."
        if self.moves_left <= 0:
            return f"{self.name} n'a plus de mouvement. Entrée = fin du tour."

        terrain = world.get(nx, ny)
        if not self.can_enter(terrain):
            if self.naval:
                return "Un drakkar ne navigue pas sur la terre ferme !"
            return f"{self.name} ne sait pas nager."

        # HYPOTHÈSE (règle de Colonization) : si le terrain coûte plus que
        # les points restants, on peut quand même y aller, mais ça vide tous
        # les points. Sinon une unité à 1 point ne pourrait jamais entrer
        # en forêt.
        self.moves_left = max(0, self.moves_left - terrain.move_cost)
        self.x, self.y = nx, ny
        return f"{self.name} entre en {terrain.name.lower()}."

    def start_turn(self):
        """Au début de chaque tour, l'unité récupère tous ses points."""
        self.moves_left = self.max_moves


def create_starting_units(land_pos, sea_pos):
    """Les unités du début de partie, inspirées du design doc :
    « Tu débarques avec un drakkar et quelques guerriers. »
    """
    drakkar = Unit("Drakkar", "D", *sea_pos, max_moves=4, naval=True,
                   color=(150, 90, 40))
    jarl = Unit("Jarl", "J", *land_pos, max_moves=2, naval=False,
                color=(200, 40, 40))
    return [drakkar, jarl]
