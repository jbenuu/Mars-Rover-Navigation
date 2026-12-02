import unittest

from src.terrain_map import TerrainMap
from src.terrain_types import FLAT, SAND, GENTLE_SLOPE, STEEP_SLOPE


class TestGetCost(unittest.TestCase):
    def setUp(self):
        self.terrain = TerrainMap(5, 4)

    def test_flat_returns_1(self):
        self.terrain.set_cell(1, 1, FLAT)
        self.assertEqual(self.terrain.get_cost(1, 1), 1)

    def test_sand_returns_3(self):
        self.terrain.set_cell(2, 1, SAND)
        self.assertEqual(self.terrain.get_cost(2, 1), 3)

    def test_gentle_slope_returns_2(self):
        self.terrain.set_cell(3, 2, GENTLE_SLOPE)
        self.assertEqual(self.terrain.get_cost(3, 2), 2)

    def test_steep_slope_returns_4(self):
        self.terrain.set_cell(4, 3, STEEP_SLOPE)
        self.assertEqual(self.terrain.get_cost(4, 3), 4)

    def test_out_of_bounds_raises_value_error(self):
        for x, y in [(5, 0), (0, 4), (-1, 0), (0, -1)]:
            with self.subTest(x=x, y=y):
                with self.assertRaises(ValueError):
                    self.terrain.get_cost(x, y)


if __name__ == "__main__":
    unittest.main()
