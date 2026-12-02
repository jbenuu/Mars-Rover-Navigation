import numpy as np


class TerrainMap:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)

    def get_cell(self, x, y):
        return self.grid[y, x]

    def set_cell(self, x, y, terrain_type):
        self.grid[y, x] = terrain_type
