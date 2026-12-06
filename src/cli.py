"""Command-line tool: find a route across a demo Mars terrain map.

Run from the project root, for example:
    python -m src.cli --start 0,0 --goal 9,9
"""

import argparse
import sys

from .pathfinding import find_path
from .terrain_map import TerrainMap
from .terrain_types import (
    SAND,
    GENTLE_SLOPE,
    STEEP_SLOPE,
    ROCK,
    CLIFF,
    PIT,
)


def build_demo_map():
    """Return a 10x10 map with a mix of terrain and a few obstacles.

    Every cell starts as FLAT (0), so only the other terrain is set here.
    """
    terrain = TerrainMap(10, 10)

    # A patch of sand: passable but expensive.
    for x in (3, 4, 5):
        for y in (2, 3):
            terrain.set_cell(x, y, SAND)

    # Gentle slopes and steep slopes: passable, with higher movement costs.
    for x in (6, 7):
        terrain.set_cell(x, 5, GENTLE_SLOPE)
    for x in (2, 3):
        terrain.set_cell(x, 6, STEEP_SLOPE)

    # Obstacles: impassable. They leave plenty of room to go around.
    terrain.set_cell(4, 4, ROCK)
    terrain.set_cell(5, 4, ROCK)
    terrain.set_cell(7, 7, CLIFF)
    terrain.set_cell(7, 8, CLIFF)
    terrain.set_cell(1, 5, PIT)

    return terrain


def parse_point(text):
    """Turn a string like "3,4" into the tuple (3, 4).

    Raising ArgumentTypeError makes argparse print a clear message and exit
    with a non-zero code when the format is wrong.
    """
    parts = text.split(",")
    if len(parts) != 2:
        raise argparse.ArgumentTypeError(
            f"'{text}' is not in the form x,y (for example 3,4)"
        )
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"'{text}' is not in the form x,y with whole numbers (for example 3,4)"
        )


def build_parser():
    """Describe the command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Find a route across the demo Mars terrain map."
    )
    parser.add_argument(
        "--start", required=True, type=parse_point, help="start cell as x,y"
    )
    parser.add_argument(
        "--goal", required=True, type=parse_point, help="goal cell as x,y"
    )
    return parser


def fail(message):
    """Print an error message and exit with a non-zero code."""
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def main(argv=None):
    args = build_parser().parse_args(argv)
    terrain = build_demo_map()

    # Check both cells are on the map before searching.
    for name, cell in (("start", args.start), ("goal", args.goal)):
        if not terrain.in_bounds(*cell):
            fail(
                f"{name} {cell} is outside the map "
                f"(x 0-{terrain.width - 1}, y 0-{terrain.height - 1})"
            )

    # Find the route; find_path returns None when there is no way through.
    path = find_path(terrain, args.start, args.goal)
    if path is None:
        fail(f"no route found from {args.start} to {args.goal}")

    # A route of N cells takes N - 1 steps.
    print(f"Route: {path}")
    print(f"Steps: {len(path) - 1}")


if __name__ == "__main__":
    main()
