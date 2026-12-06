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
    # No route is possible if the start or goal is off the grid or blocked.
    for cell in (start, goal):
        if not terrain_map.in_bounds(*cell) or not terrain_map.is_passable(*cell):
            return None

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

            # Obstacles are impassable, so never move into one.
            if not terrain_map.is_passable(*neighbour):
                continue

            # No corner cutting: a diagonal move squeezes between two straight
            # neighbours, and is not allowed if either of them is an obstacle.
            if dx != 0 and dy != 0:
                if not terrain_map.is_passable(current[0] + dx, current[1]):
                    continue
                if not terrain_map.is_passable(current[0], current[1] + dy):
                    continue

            # step_cost is the move multiplier (1 straight, sqrt(2) diagonal);
            # scale it by the terrain cost of the cell being moved into.
            new_cost = cost_so_far[current] + step_cost * terrain_map.get_cost(*neighbour)
            if neighbour not in cost_so_far or new_cost < cost_so_far[neighbour]:
                cost_so_far[neighbour] = new_cost
                came_from[neighbour] = current
                # The heuristic is still valid: the cheapest terrain costs 1,
                # so it never overestimates the remaining cost.
                priority = new_cost + heuristic(neighbour, goal)
                heapq.heappush(frontier, (priority, neighbour))

    return None


def reconstruct_path(came_from, start, goal):
    if start == goal:
        return [start]

    # a_star_search stores the start cell as came_from[start] = None,
    # so walk back from the goal until we reach that None.
    path = []
    current = goal
    while current is not None:
        path.append(current)
        current = came_from[current]

    path.reverse()
    return path


def find_path(terrain_map, start, goal):
    result = a_star_search(terrain_map, start, goal)
    if result is None:
        return None

    came_from, _ = result
    return reconstruct_path(came_from, start, goal)
