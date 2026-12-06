import heapq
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


# (dx, dy, step cost): 4 straight moves, then 4 diagonal moves.
MOVES = [
    (1, 0, 1),
    (-1, 0, 1),
    (0, 1, 1),
    (0, -1, 1),
    (1, 1, math.sqrt(2)),
    (1, -1, math.sqrt(2)),
    (-1, 1, math.sqrt(2)),
    (-1, -1, math.sqrt(2)),
]


def a_star_search(terrain_map, start, goal):
    frontier = [(0, start)]
    came_from = {start: None}
    cost_so_far = {start: 0}

    while frontier:
        _, current = heapq.heappop(frontier)

        if current == goal:
            return came_from, cost_so_far

        for dx, dy, step_cost in MOVES:
            neighbour = (current[0] + dx, current[1] + dy)
            if not terrain_map.in_bounds(*neighbour):
                continue

            new_cost = cost_so_far[current] + step_cost
            if neighbour not in cost_so_far or new_cost < cost_so_far[neighbour]:
                cost_so_far[neighbour] = new_cost
                came_from[neighbour] = current
                priority = new_cost + heuristic(neighbour, goal)
                heapq.heappush(frontier, (priority, neighbour))

    return None
