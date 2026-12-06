import unittest

from src.pathfinding import a_star_search, find_path
from src.terrain_map import TerrainMap
from src.terrain_types import ROCK, CLIFF, PIT, SAND, STEEP_SLOPE


def wall_with_gap(gap_y=None):
    """5x5 grid with a ROCK wall in column x=2, optionally leaving a gap."""
    terrain = TerrainMap(5, 5)
    for y in range(5):
        if y != gap_y:
            terrain.set_cell(2, y, ROCK)
    return terrain


class TestTerrainCosts(unittest.TestCase):
    def test_path_avoids_sand_row(self):
        terrain = TerrainMap(5, 5)
        for x in (1, 2, 3):
            terrain.set_cell(x, 0, SAND)

        path = find_path(terrain, (0, 0), (4, 0))
        _, cost_so_far = a_star_search(terrain, (0, 0), (4, 0))

        for cell in [(1, 0), (2, 0), (3, 0)]:
            self.assertNotIn(cell, path)
        self.assertAlmostEqual(cost_so_far[(4, 0)], 4.83, places=2)

    def test_forced_sand_crossing_costs_six(self):
        terrain = TerrainMap(5, 1)
        terrain.set_cell(2, 0, SAND)

        _, cost_so_far = a_star_search(terrain, (0, 0), (4, 0))
        self.assertAlmostEqual(cost_so_far[(4, 0)], 6)

    def test_steep_slope_cost(self):
        terrain = TerrainMap(3, 1)
        terrain.set_cell(1, 0, STEEP_SLOPE)

        _, cost_so_far = a_star_search(terrain, (0, 0), (2, 0))
        self.assertAlmostEqual(cost_so_far[(2, 0)], 5)


class TestObstacleAvoidance(unittest.TestCase):
    def test_path_goes_through_gap_and_avoids_obstacles(self):
        terrain = wall_with_gap(gap_y=4)

        path = find_path(terrain, (0, 0), (4, 0))

        self.assertIsNotNone(path)
        self.assertIn((2, 4), path)
        for y in range(4):
            self.assertNotIn((2, y), path)

    def test_every_cell_on_path_is_passable(self):
        terrain = wall_with_gap(gap_y=4)

        path = find_path(terrain, (0, 0), (4, 0))

        for x, y in path:
            with self.subTest(cell=(x, y)):
                self.assertTrue(terrain.is_passable(x, y))

    def test_full_wall_returns_none(self):
        terrain = wall_with_gap(gap_y=None)
        self.assertIsNone(find_path(terrain, (0, 0), (4, 0)))

    def test_obstacle_goal_returns_none(self):
        for name, obstacle in [("ROCK", ROCK), ("CLIFF", CLIFF), ("PIT", PIT)]:
            with self.subTest(obstacle=name):
                terrain = TerrainMap(5, 5)
                terrain.set_cell(3, 3, obstacle)
                self.assertIsNone(find_path(terrain, (0, 0), (3, 3)))

    def test_obstacle_start_returns_none(self):
        terrain = TerrainMap(5, 5)
        terrain.set_cell(0, 0, ROCK)
        self.assertIsNone(find_path(terrain, (0, 0), (4, 4)))

    def test_start_outside_grid_returns_none(self):
        terrain = TerrainMap(5, 5)
        self.assertIsNone(find_path(terrain, (9, 9), (0, 0)))

    def test_corner_rule_blocks_diagonal_between_two_rocks(self):
        terrain = TerrainMap(5, 5)
        terrain.set_cell(1, 0, ROCK)
        terrain.set_cell(0, 1, ROCK)
        self.assertIsNone(find_path(terrain, (0, 0), (1, 1)))

    def test_goal_surrounded_by_rock_returns_none(self):
        terrain = TerrainMap(5, 5)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                if (dx, dy) != (0, 0):
                    terrain.set_cell(2 + dx, 2 + dy, ROCK)
        self.assertIsNone(find_path(terrain, (0, 0), (2, 2)))


if __name__ == "__main__":
    unittest.main()
