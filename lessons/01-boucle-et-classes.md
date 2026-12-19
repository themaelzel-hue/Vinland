# Capsule 1 — La boucle de jeu et les classes

⏱️ Lecture : 10 minutes. Exercices : 15 à 30 minutes.

## Lancer le jeu

1. Dans GitHub Desktop, clique sur **Repository → Open in Command Prompt**
   (ou ouvre une invite de commandes et tape `cd Documents\GitHub\Vinland`).
2. Tape : `py -3.13 main.py`

Une fenêtre bleue s'ouvre avec le titre **VINLAND**. Appuie sur Échap pour la fermer.

## 1. La boucle de jeu

Ouvre `engine/app.py` et regarde la méthode `run`. Tout jeu vidéo est une boucle
qui tourne environ 60 fois par seconde. Chaque passage s'appelle une **frame** :

```python
while self.running:
    dt = self.clock.tick(self.fps) / 1000   # attendre pour garder 60 frames/seconde
    # 1. LIRE LES ENTRÉES   (touches, souris, croix de la fenêtre)
    # 2. METTRE À JOUR      (ce qui bouge)
    # 3. DESSINER           (effacer, redessiner, afficher)
```

Même un jeu au tour par tour fonctionne comme ça : l'écran est redessiné 60 fois
par seconde, mais le **tour de jeu** ne change que quand le joueur clique sur
« Fin du tour ». Frame et tour sont deux choses différentes.

## 2. Qu'est-ce qu'une classe ?

Une **classe** est un plan de fabrication. Un **objet** est une chose fabriquée
avec ce plan.

Exemple hors du code : le plan d'un drakkar est la classe. Le *Björn's Pride* et le
*Loup des mers* sont deux objets fabriqués avec ce plan. Ils ont la même forme,
mais chacun a son propre nom, son propre cargo, sa propre position.

```python
class Drakkar:
    def __init__(self, name, cargo_max):
        self.name = name            # chaque drakkar retient SON nom
        self.cargo_max = cargo_max
        self.cargo = 0

    def load(self, amount):
        self.cargo = min(self.cargo + amount, self.cargo_max)

bjorn = Drakkar("Björn's Pride", 20)   # on fabrique un objet
loup = Drakkar("Loup des mers", 12)    # un deuxième objet, indépendant
bjorn.load(5)
print(bjorn.cargo, loup.cargo)          # affiche : 5 0
```

Trois mots à retenir :

- **`__init__`** : la méthode lancée automatiquement quand on fabrique l'objet.
  C'est là qu'on lui donne ses valeurs de départ.
- **`self`** : « moi-même », l'objet en train d'être utilisé. `self.cargo`, c'est
  le cargo de *ce* drakkar-là, pas celui d'un autre.
- **Méthode** : une fonction qui appartient à la classe (`load`, `draw`, `update`...).

## 3. L'héritage : une classe basée sur une autre

Ouvre `engine/scene.py` puis `vinland/scenes/title_scene.py`.

```python
class TitleScene(Scene):
```

Ça veut dire : « `TitleScene` est une sorte de `Scene` ». Elle **hérite** de tout ce
que `Scene` sait faire, et remplace les méthodes `handle_input`, `update` et `draw`
par les siennes. C'est grâce à ça que la boucle de jeu peut appeler
`scene.draw(screen)` sans savoir de quelle scène il s'agit : toutes les scènes
ont les mêmes méthodes.

`super().__init__()` veut dire : « lance d'abord le `__init__` de ma classe parente ».

C'est ici que tu vois la **séparation moteur / jeu** : `Scene` est dans `engine/`
(générique), `TitleScene` est dans `vinland/` (propre à notre jeu).

## 4. À toi de jouer ✍️

Modifie seulement `vinland/scenes/title_scene.py`. Après chaque changement,
relance `py -3.13 main.py` pour voir le résultat.

**Exercice 1 — Facile.** Change la couleur de fond. Essaie un vert forêt, par
exemple `(20, 60, 30)`. Indice : regarde `SEA_BLUE`.

**Exercice 2 — Moyen.** Ajoute une ligne de texte sous le titre :
« Vikings en Amérique, an 1000 ». Indice : inspire-toi de `hint` dans `draw`.

**Exercice 3 — Plus dur.** Quand on appuie sur la barre d'espace, la couleur de
fond change (par exemple, elle alterne entre bleu et vert).
Indices :
- La touche espace s'appelle `pygame.K_SPACE`.
- Il faut que la scène *retienne* sa couleur actuelle : crée un attribut
  `self.background` dans `__init__`, et utilise-le dans `draw`.
- `handle_input` change la valeur de `self.background`.

Quand tu as fini (ou si tu bloques), envoie-moi ton code ou une capture d'écran
de ta fenêtre. Je relis et je t'explique.
