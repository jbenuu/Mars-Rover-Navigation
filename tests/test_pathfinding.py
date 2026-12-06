import math
import unittest

from src.pathfinding import a_star_search, find_path, heuristic
from src.terrain_map import TerrainMap


class TestHeuristic(unittest.TestCase):
    def test_identical_points_return_zero(self):
        self.assertEqual(heuristic((2, 3), (2, 3)), 0)

    def test_straight_line_returns_distance(self):
        self.assertAlmostEqual(heuristic((0, 0), (5, 0)), 5)

    def test_pure_diagonal(self):
        self.assertAlmostEqual(heuristic((0, 0), (3, 3)), 3 * math.sqrt(2))

    def test_mixed_diagonal_and_straight(self):
        self.assertAlmostEqual(heuristic((0, 0), (2, 5)), 5.828, places=3)


class TestAStarSearch(unittest.TestCase):
    def setUp(self):
        self.terrain = TerrainMap(5, 5)

    def test_straight_cost(self):
        _, cost_so_far = a_star_search(self.terrain, (0, 0), (4, 0))
        self.assertAlmostEqual(cost_so_far[(4, 0)], 4)

    def test_diagonal_cost(self):
        _, cost_so_far = a_star_search(self.terrain, (0, 0), (3, 3))
        self.assertAlmostEqual(cost_so_far[(3, 3)], 3 * math.sqrt(2))

    def test_goal_outside_grid_returns_none(self):
        self.assertIsNone(a_star_search(self.terrain, (0, 0), (9, 9)))


class TestFindPath(unittest.TestCase):
    def setUp(self):
        self.terrain = TerrainMap(5, 5)

    def test_diagonal_path(self):
        self.assertEqual(
            find_path(self.terrain, (0, 0), (4, 4)),
            [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)],
        )

    def test_start_equals_goal_returns_start_only(self):
        self.assertEqual(find_path(self.terrain, (2, 2), (2, 2)), [(2, 2)])

    def test_path_starts_at_start_and_ends_at_goal(self):
        for start, goal in [((0, 0), (4, 4)), ((4, 0), (0, 3)), ((1, 2), (3, 0))]:
            with self.subTest(start=start, goal=goal):
                path = find_path(self.terrain, start, goal)
                self.assertEqual(path[0], start)
                self.assertEqual(path[-1], goal)

    def test_consecutive_cells_differ_by_at_most_one(self):
        for start, goal in [((0, 0), (4, 4)), ((4, 0), (0, 3)), ((1, 2), (3, 0))]:
            with self.subTest(start=start, goal=goal):
                path = find_path(self.terrain, start, goal)
                for (x1, y1), (x2, y2) in zip(path, path[1:]):
                    self.assertLessEqual(abs(x1 - x2), 1)
                    self.assertLessEqual(abs(y1 - y2), 1)

    def test_goal_outside_grid_returns_none(self):
        self.assertIsNone(find_path(self.terrain, (0, 0), (9, 9)))


if __name__ == "__main__":
    unittest.main()
