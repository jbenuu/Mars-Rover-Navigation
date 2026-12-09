"""Command-line tool: find a route across a demo Mars terrain map.

Run from the project root, for example:
    python -m src.cli --start 0,0 --goal 9,9
"""

import argparse
import sys

from .pathfinding import find_path
from .terrain_map import TerrainMap
from .terrain_types import (
    FLAT,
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


# One character per terrain type, used when drawing the grid.
SYMBOLS = {
    FLAT: ".",
    SAND: "s",
    GENTLE_SLOPE: "/",
    STEEP_SLOPE: "^",
    ROCK: "#",
    CLIFF: "X",
    PIT: "O",
}

# Characters used for the route, drawn on top of the terrain.
ROUTE_SYMBOL = "*"
START_SYMBOL = "S"
GOAL_SYMBOL = "G"

# Shown below the grid so every symbol is explained.
LEGEND = (
    ". flat   s sand   / gentle slope   ^ steep slope\n"
    "# rock   X cliff   O pit\n"
    "* route   S start   G goal"
)


def print_grid(terrain_map, route):
    """Print the terrain as text with the route drawn on top of it."""
    # Start from the terrain symbol for every cell, one list of characters per row.
    rows = [
        [SYMBOLS[int(terrain_map.get_cell(x, y))] for x in range(terrain_map.width)]
        for y in range(terrain_map.height)
    ]

    # Draw the route over the terrain, then mark the goal and start cells.
    # The start is drawn last, so it wins if start and goal are the same cell.
    for x, y in route:
        rows[y][x] = ROUTE_SYMBOL
    gx, gy = route[-1]
    rows[gy][gx] = GOAL_SYMBOL
    sx, sy = route[0]
    rows[sy][sx] = START_SYMBOL

    # y=0 is the top row; cells in a row are separated by a space.
    for row in rows:
        print(" ".join(row))

    print()
    print(LEGEND)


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
    parser.add_argument("--plot", action="store_true", help="show a picture of the route")
    return parser


def fail(message):
    """Print an error message and exit with a non-zero code."""
    print(f"Error: {message}", file=sys.stderr)
    sys.exit(1)


def plot_route(terrain_map, route):
    """Show the terrain as a coloured picture with the route on top."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch

    # 1. Turn the map into rows of terrain codes (0 to 6).
    grid = []
    for y in range(terrain_map.height):
        row = []
        for x in range(terrain_map.width):
            row.append(int(terrain_map.get_cell(x, y)))
        grid.append(row)

    # 2. One colour for each terrain code, in order 0 to 6.
    names = ["Flat", "Sand", "Gentle slope", "Steep slope", "Rock", "Cliff", "Pit"]
    colours = ["#e8e8e8", "#e6c27a", "#a8c686", "#6b8e4e", "#555555", "#222222", "#8b0000"]
    cmap = ListedColormap(colours)

    # 3. Draw the terrain as coloured squares.
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.imshow(grid, cmap=cmap, vmin=0, vmax=6)

    # 4. Draw the route as a blue line.
    xs = [x for x, y in route]
    ys = [y for x, y in route]
    ax.plot(xs, ys, color="blue", linewidth=2, marker="o", markersize=4)

    # 5. Mark the start (green) and the goal (gold).
    ax.scatter(xs[0], ys[0], color="lime", s=150, edgecolors="black", zorder=3)
    ax.scatter(xs[-1], ys[-1], color="gold", s=150, edgecolors="black", zorder=3)

    # 6. Legend, title and axis numbers.
    handles = [Patch(color=c, label=n) for c, n in zip(colours, names)]
    handles += [
        Patch(color="blue", label="Route"),
        Patch(color="lime", label="Start"),
        Patch(color="gold", label="Goal"),
    ]
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(1.02, 1))
    ax.set_title(f"Route: {len(route) - 1} steps")
    ax.set_xticks(range(terrain_map.width))
    ax.set_yticks(range(terrain_map.height))
    plt.tight_layout()
    plt.show()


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

    # Show the map with the route on it (only reached when a route was found).
    print()
    print_grid(terrain, path)
    if args.plot:
        plot_route(terrain, path)


if __name__ == "__main__":
    main()
