import unittest

from src.terrain_map import TerrainMap


class TestTerrainMap(unittest.TestCase):
    def setUp(self):
        self.terrain = TerrainMap(5, 4)

    def test_grid_created_with_right_width_and_height(self):
        self.assertEqual(self.terrain.width, 5)
        self.assertEqual(self.terrain.height, 4)
        self.assertEqual(self.terrain.grid.shape, (4, 5))

    def test_new_cells_default_to_zero(self):
        for y in range(4):
            for x in range(5):
                self.assertEqual(self.terrain.get_cell(x, y), 0)

    def test_set_cell_then_get_cell_returns_value(self):
        self.terrain.set_cell(2, 1, 7)
        self.assertEqual(self.terrain.get_cell(2, 1), 7)
        self.assertEqual(self.terrain.get_cell(1, 2), 0)

    def test_in_bounds_true_for_valid_coordinates(self):
        self.assertTrue(self.terrain.in_bounds(0, 0))
        self.assertTrue(self.terrain.in_bounds(2, 3))
        self.assertTrue(self.terrain.in_bounds(4, 3))

    def test_in_bounds_false_for_too_large_coordinates(self):
        self.assertFalse(self.terrain.in_bounds(5, 0))
        self.assertFalse(self.terrain.in_bounds(0, 4))
        self.assertFalse(self.terrain.in_bounds(5, 4))

    def test_in_bounds_false_for_negative_coordinates(self):
        self.assertFalse(self.terrain.in_bounds(-1, 0))
        self.assertFalse(self.terrain.in_bounds(0, -1))
        self.assertFalse(self.terrain.in_bounds(-1, -1))

    def test_get_cell_raises_value_error_out_of_bounds(self):
        for x, y in [(5, 0), (0, 4), (-1, 0), (0, -1)]:
            with self.subTest(x=x, y=y):
                with self.assertRaises(ValueError):
                    self.terrain.get_cell(x, y)

    def test_set_cell_raises_value_error_out_of_bounds(self):
        for x, y in [(5, 0), (0, 4), (-1, 0), (0, -1)]:
            with self.subTest(x=x, y=y):
                with self.assertRaises(ValueError):
                    self.terrain.set_cell(x, y, 1)


if __name__ == "__main__":
    unittest.main()
