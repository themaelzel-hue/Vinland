"""Les scènes et la pile de scènes.

Une scène, c'est un écran du jeu : le menu, la carte, la vue ville, le combat...
Le moteur garde les scènes dans une pile : celle du dessus est celle qu'on voit.
"""


class Scene:
    """Modèle de base pour toutes les scènes.

    Chaque scène du jeu « hérite » de cette classe et remplace les trois
    méthodes ci-dessous par son propre comportement.
    """

    def __init__(self):
        # Le gestionnaire de scènes nous remplit cet attribut quand on est empilé.
        # Grâce à lui, une scène peut en ouvrir une autre ou se fermer elle-même.
        self.manager = None

    def handle_input(self, event):
        """Réagir à une entrée : touche, clic de souris..."""

    def update(self, dt):
        """Faire avancer ce qui bouge. dt = secondes écoulées depuis la dernière frame."""

    def draw(self, screen):
        """Dessiner la scène sur l'écran."""


class SceneManager:
    """Une pile de scènes : on empile (push) pour ouvrir, on dépile (pop) pour fermer."""

    def __init__(self):
        self.stack = []

    @property
    def current(self):
        """La scène du dessus de la pile, ou None si la pile est vide."""
        if self.stack:
            return self.stack[-1]
        return None

    def push(self, scene):
        """Ouvrir une nouvelle scène par-dessus les autres."""
        scene.manager = self
        self.stack.append(scene)

    def pop(self):
        """Fermer la scène du dessus et revenir à celle d'en dessous."""
        if self.stack:
            self.stack.pop()

    def is_empty(self):
        return len(self.stack) == 0
