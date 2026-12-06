import numpy as np

from .terrain_types import COSTS, OBSTACLES


class TerrainMap:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def get_cell(self, x, y):
        if not self.in_bounds(x, y):
            raise ValueError(
                f"Coordinates ({x}, {y}) are outside the grid "
                f"(width={self.width}, height={self.height})"
            )
        return self.grid[y, x]

    def set_cell(self, x, y, terrain_type):
        if not self.in_bounds(x, y):
            raise ValueError(
                f"Coordinates ({x}, {y}) are outside the grid "
                f"(width={self.width}, height={self.height})"
            )
        self.grid[y, x] = terrain_type

    def is_passable(self, x, y):
        return int(self.get_cell(x, y)) not in OBSTACLES.values()

    def get_cost(self, x, y):
        if not self.is_passable(x, y):
            raise ValueError(f"Cell ({x}, {y}) is impassable (obstacle)")
        return COSTS[int(self.get_cell(x, y))]
