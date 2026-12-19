"""L'écran titre de Vinland : notre toute première scène."""

import pygame

from engine.scene import Scene

# Les couleurs s'écrivent (rouge, vert, bleu), chaque valeur de 0 à 255.
SEA_BLUE = (18, 52, 86)
GOLD = (222, 184, 92)
LIGHT_GREY = (200, 200, 200)


class TitleScene(Scene):
    """Affiche le titre du jeu. Échap pour quitter."""

    def __init__(self):
        super().__init__()   # on lance d'abord le __init__ de la classe parente, Scene
        self.title_font = pygame.font.Font(None, 120)   # None = police par défaut
        self.small_font = pygame.font.Font(None, 32)
        self.time_passed = 0.0

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.manager.pop()   # on ferme cette scène ; la pile est vide, donc le jeu s'arrête

    def update(self, dt):
        self.time_passed += dt

    def draw(self, screen):
        screen.fill(SEA_BLUE)   # effacer l'écran en le remplissant de bleu

        # render() fabrique une image du texte ; get_rect(center=...) la centre.
        title = self.title_font.render("VINLAND", True, GOLD)
        title_rect = title.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 - 40))
        screen.blit(title, title_rect)   # blit = coller une image sur l'écran

        hint = self.small_font.render("Appuie sur Échap pour quitter", True, LIGHT_GREY)
        hint_rect = hint.get_rect(center=(screen.get_width() // 2, screen.get_height() // 2 + 50))
        screen.blit(hint, hint_rect)
