import unittest

from src.terrain_map import TerrainMap
from src.terrain_types import (
    FLAT,
    SAND,
    GENTLE_SLOPE,
    STEEP_SLOPE,
    ROCK,
    CLIFF,
    PIT,
)


class TestObstacles(unittest.TestCase):
    def setUp(self):
        self.terrain = TerrainMap(5, 4)

    def test_is_passable_false_for_obstacles(self):
        for name, obstacle in [("ROCK", ROCK), ("CLIFF", CLIFF), ("PIT", PIT)]:
            with self.subTest(obstacle=name):
                self.terrain.set_cell(2, 1, obstacle)
                self.assertFalse(self.terrain.is_passable(2, 1))

    def test_is_passable_true_for_non_obstacles(self):
        for name, terrain_type in [
            ("FLAT", FLAT),
            ("SAND", SAND),
            ("GENTLE_SLOPE", GENTLE_SLOPE),
            ("STEEP_SLOPE", STEEP_SLOPE),
        ]:
            with self.subTest(terrain=name):
                self.terrain.set_cell(2, 1, terrain_type)
                self.assertTrue(self.terrain.is_passable(2, 1))

    def test_is_passable_raises_value_error_out_of_bounds(self):
        for x, y in [(5, 0), (0, 4), (-1, 0), (0, -1)]:
            with self.subTest(x=x, y=y):
                with self.assertRaises(ValueError):
                    self.terrain.is_passable(x, y)

    def test_get_cost_raises_value_error_for_obstacles(self):
        for name, obstacle in [("ROCK", ROCK), ("CLIFF", CLIFF), ("PIT", PIT)]:
            with self.subTest(obstacle=name):
                self.terrain.set_cell(2, 1, obstacle)
                with self.assertRaises(ValueError):
                    self.terrain.get_cost(2, 1)

    def test_surrounded_cell_has_no_passable_neighbours(self):
        grid = TerrainMap(3, 3)
        for y in range(3):
            for x in range(3):
                if (x, y) != (1, 1):
                    grid.set_cell(x, y, ROCK)

        for y in range(3):
            for x in range(3):
                if (x, y) != (1, 1):
                    with self.subTest(x=x, y=y):
                        self.assertFalse(grid.is_passable(x, y))


if __name__ == "__main__":
    unittest.main()
