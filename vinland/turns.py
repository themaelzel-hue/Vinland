"""Le système de tours et les saisons.

CONCEPT : le tour par tour. Le jeu n'avance pas avec le temps réel mais
quand le joueur le décide (touche Entrée). À chaque nouveau tour :
  - le compteur de tours augmente ;
  - toutes les unités récupèrent leurs points de mouvement ;
  - la saison avance (d'après le design doc : printemps 3 tours, été 4,
    automne 3, hiver 4, soit une année de 14 tours).

Pour l'instant les saisons ne changent rien aux règles : elles sont juste
affichées. C'est une base pour la phase 3 du design doc.
"""

# (nom de la saison, nombre de tours qu'elle dure)
SEASONS = [("Printemps", 3), ("Été", 4), ("Automne", 3), ("Hiver", 4)]
TURNS_PER_YEAR = sum(length for _, length in SEASONS)  # = 14
START_YEAR = 1000


class TurnManager:
    def __init__(self, units):
        self.turn = 1  # On commence au tour 1.
        self.units = units

    def end_turn(self):
        """Termine le tour en cours et prépare le suivant."""
        self.turn += 1
        for unit in self.units:
            unit.start_turn()

    @property
    def year(self):
        """L'année en cours. `@property` permet d'écrire `tm.year` sans
        parenthèses, comme si c'était une simple variable."""
        return START_YEAR + (self.turn - 1) // TURNS_PER_YEAR

    @property
    def season(self):
        """Le nom de la saison du tour en cours."""
        turn_in_year = (self.turn - 1) % TURNS_PER_YEAR  # De 0 à 13.
        for name, length in SEASONS:
            if turn_in_year < length:
                return name
            turn_in_year -= length
        raise AssertionError("inatteignable")
