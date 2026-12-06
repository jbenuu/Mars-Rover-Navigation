"""Terrain types and their movement costs."""

# name: (integer value, movement cost)
TERRAIN = {
    "FLAT": (0, 1),
    "SAND": (1, 3),
    "GENTLE_SLOPE": (2, 2),
    "STEEP_SLOPE": (3, 4),
}

FLAT, SAND, GENTLE_SLOPE, STEEP_SLOPE = (v for v, _ in TERRAIN.values())

# Obstacles are impassable, so they have an integer value but no movement cost.
# name: integer value
OBSTACLES = {
    "ROCK": 4,
    "CLIFF": 5,
    "PIT": 6,
}

ROCK, CLIFF, PIT = OBSTACLES.values()

# integer terrain value -> movement cost (passable terrain only)
COSTS = {value: cost for value, cost in TERRAIN.values()}
