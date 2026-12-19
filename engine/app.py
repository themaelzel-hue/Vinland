"""L'application : elle ouvre la fenêtre et fait tourner la boucle de jeu."""

import pygame

from engine.scene import SceneManager


class App:
    """Le cœur du moteur.

    Exemple d'utilisation :
        app = App(1280, 720, "Mon jeu")
        app.scenes.push(MaPremiereScene())
        app.run()
    """

    def __init__(self, width, height, title, fps=60):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption(title)
        self.clock = pygame.time.Clock()   # sert à régler la vitesse de la boucle
        self.fps = fps                     # nombre d'images (frames) par seconde
        self.scenes = SceneManager()
        self.running = False

    def run(self):
        """La boucle de jeu : lire les entrées, mettre à jour, dessiner. Encore et encore."""
        self.running = True
        while self.running:
            # tick() attend juste ce qu'il faut pour ne pas dépasser self.fps,
            # et renvoie le temps écoulé en millisecondes. On le convertit en secondes.
            dt = self.clock.tick(self.fps) / 1000

            # 1. LIRE LES ENTRÉES
            for event in pygame.event.get():
                if event.type == pygame.QUIT:      # clic sur la croix de la fenêtre
                    self.running = False
                elif self.scenes.current is not None:
                    self.scenes.current.handle_input(event)

            # Plus aucune scène ouverte ? Alors le jeu est fini.
            if self.scenes.is_empty():
                self.running = False
                break

            # 2. METTRE À JOUR
            self.scenes.current.update(dt)

            # 3. DESSINER
            self.scenes.current.draw(self.screen)
            pygame.display.flip()   # montrer à l'écran l'image qu'on vient de dessiner

        pygame.quit()
