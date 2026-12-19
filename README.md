# Vinland

Jeu de stratégie historique au tour par tour : des Vikings en Amérique du Nord vers l'an 1000.
Écrit en Python avec [pygame-ce](https://pyga.me/), dans un but d'apprentissage : construire
un petit moteur de jeu, puis un jeu par-dessus.

## Lancer le jeu

Il faut Python 3.13 et pygame-ce :

```
py -3.13 -m pip install -r requirements.txt
py -3.13 main.py
```

## Organisation du code

- `engine/` : le moteur, générique (boucle de jeu, scènes...). Il ne connaît rien des Vikings.
- `vinland/` : le jeu lui-même.
- `lessons/` : les capsules d'apprentissage, une par étape.
