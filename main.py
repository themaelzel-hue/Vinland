"""Point d'entrée de Vinland. Lance le jeu avec :  py -3.13 main.py"""

from engine.app import App
from vinland.scenes.title_scene import TitleScene


def main():
    app = App(1280, 720, "Vinland")
    app.scenes.push(TitleScene())
    app.run()


# Cette ligne veut dire : « si on lance ce fichier directement, appelle main() ».
if __name__ == "__main__":
    main()
