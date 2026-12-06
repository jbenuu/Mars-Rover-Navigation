import math


def heuristic(a, b):
    # Octile distance: with 8-direction movement a diagonal step covers one
    # unit in both x and y at a cost of sqrt(2), so it is cheaper than two
    # straight steps. Manhattan distance would overestimate the true cost and
    # Euclidean distance would underestimate it; octile distance is exact on
    # an open grid, which keeps A* efficient and its paths optimal.
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    return (dx + dy) + (math.sqrt(2) - 2) * min(dx, dy)
