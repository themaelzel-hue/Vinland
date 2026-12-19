"""Tests automatiques de la logique du jeu (sans ouvrir de fenêtre).

CONCEPT : un test est un petit programme qui vérifie qu'un autre programme
fait bien ce qu'on attend. Quand le jeu grossira, ces tests préviendront si
une modification casse une règle qui marchait avant.

Lancer les tests :   python -m unittest
"""

import unittest

from vinland.turns import TurnManager
from vinland.units import Unit, create_starting_units
from vinland.world import FORET, OCEAN, PLAINE, Map, find_landing_site, generate_map


def small_map():
    """Une mini-carte faite à la main :  O P F   (océan, plaine, forêt)."""
    world = Map(3, 1)
    world.set(1, 0, PLAINE)
    world.set(2, 0, FORET)
    return world


class TestMap(unittest.TestCase):
    def test_same_seed_gives_same_map(self):
        a = generate_map(20, 15, seed=42)
        b = generate_map(20, 15, seed=42)
        self.assertEqual(a.tiles, b.tiles)

    def test_map_has_all_terrains(self):
        world = generate_map(30, 20, seed=1000)
        found = {t for row in world.tiles for t in row}
        self.assertEqual(found, {OCEAN, PLAINE, FORET})

    def test_landing_site_is_coast(self):
        world = generate_map(30, 20, seed=1000)
        (lx, ly), (sx, sy) = find_landing_site(world)
        self.assertIs(world.get(lx, ly), PLAINE)
        self.assertTrue(world.get(sx, sy).is_water)


class TestUnits(unittest.TestCase):
    def test_ship_stays_on_water(self):
        ship = Unit("Drakkar", "D", 0, 0, max_moves=4, naval=True, color=(0, 0, 0))
        ship.try_move(small_map(), 1, 0)
        self.assertEqual((ship.x, ship.y), (0, 0))

    def test_forest_costs_two(self):
        jarl = Unit("Jarl", "J", 1, 0, max_moves=3, naval=False, color=(0, 0, 0))
        jarl.try_move(small_map(), 1, 0)
        self.assertEqual((jarl.x, jarl.moves_left), (2, 1))

    def test_no_move_without_points(self):
        jarl = Unit("Jarl", "J", 1, 0, max_moves=1, naval=False, color=(0, 0, 0))
        jarl.try_move(small_map(), 1, 0)  # Forêt : vide le dernier point.
        jarl.try_move(small_map(), -1, 0)
        self.assertEqual(jarl.x, 2)

    def test_cannot_leave_map(self):
        jarl = Unit("Jarl", "J", 1, 0, max_moves=2, naval=False, color=(0, 0, 0))
        jarl.try_move(small_map(), 0, -1)
        self.assertEqual((jarl.x, jarl.y, jarl.moves_left), (1, 0, 2))


class TestTurns(unittest.TestCase):
    def test_end_turn_restores_moves(self):
        units = create_starting_units((1, 1), (0, 0))
        for u in units:
            u.moves_left = 0
        turns = TurnManager(units)
        turns.end_turn()
        self.assertEqual(turns.turn, 2)
        self.assertTrue(all(u.moves_left == u.max_moves for u in units))

    def test_seasons_and_years(self):
        turns = TurnManager([])
        self.assertEqual((turns.season, turns.year), ("Printemps", 1000))
        for _ in range(3):
            turns.end_turn()
        self.assertEqual(turns.season, "Été")  # Tour 4.
        for _ in range(11):
            turns.end_turn()
        self.assertEqual((turns.turn, turns.season, turns.year), (15, "Printemps", 1001))


if __name__ == "__main__":
    unittest.main()
