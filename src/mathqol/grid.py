"""Grids

Neighboring cells, the fewest steps through a maze, connected regions
(islands) and walking along U/D/L/R moves, for minesweeper, the game of
life, mazes, robots and other board puzzles.
"""

import collections


def neighbors(row: int, col: int, height: int, width: int, diagonal: bool = True) -> list:
    """Return the neighboring cells of (row, col) inside a height x width grid.

    With diagonal=False only the 4 direct neighbors (up, left, right, down)
    count. For a list of lists called grid use
    neighbors(row, col, len(grid), len(grid[0])).

    >>> neighbors(0, 0, 3, 3)
    [(0, 1), (1, 0), (1, 1)]
    >>> neighbors(1, 1, 3, 3, diagonal=False)
    [(0, 1), (1, 0), (1, 2), (2, 1)]
    """
    result = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            if not diagonal and dr != 0 and dc != 0:
                continue
            r, c = row + dr, col + dc
            if 0 <= r < height and 0 <= c < width:
                result.append((r, c))
    return result


def _grid_rows(grid) -> list:
    """Return the rows of a grid; a multi-line string is cut into lines."""
    if isinstance(grid, str):
        grid = grid.strip("\r\n").splitlines()
    rows = list(grid)
    for number, row in enumerate(rows):
        if len(row) != len(rows[0]):
            raise ValueError(
                f"every row of the grid must be equally long, but row {number} has "
                f"{len(row)} cells and row 0 has {len(rows[0])}"
            )
    return rows


def grid_distances(grid, start, wall="#", diagonal: bool = False) -> list:
    """Return the fewest steps from start to each cell of a maze (None: unreachable).

    The grid is a list of strings, a list of lists or one multi-line string,
    and start is (row, col). Cells equal to wall cannot be entered. Steps go
    up, down, left and right, with diagonal=True also diagonally.

    >>> grid_distances([".#.", "..."], (0, 0))
    [[0, None, 4], [1, 2, 3]]
    >>> maze = ["..#",
    ...         "#..",
    ...         "..."]
    >>> steps = grid_distances(maze, (0, 0))
    >>> steps[2][0]
    4
    """
    rows = _grid_rows(grid)
    height = len(rows)
    width = len(rows[0]) if rows else 0
    row, col = start
    if not (0 <= row < height and 0 <= col < width):
        raise ValueError(f"the start {start!r} is outside the {height} x {width} grid")
    if rows[row][col] == wall:
        raise ValueError(f"the start {start!r} is a wall")
    steps = [[None] * width for _ in range(height)]
    steps[row][col] = 0
    queue = collections.deque([(row, col)])
    while queue:
        row, col = queue.popleft()
        for r, c in neighbors(row, col, height, width, diagonal):
            if steps[r][c] is None and rows[r][c] != wall:
                steps[r][c] = steps[row][col] + 1
                queue.append((r, c))
    return steps


def find_regions(grid, value=None, diagonal: bool = False) -> list:
    """Return the connected regions (islands) of a grid as lists of (row, col).

    With a value only the cells equal to it count, so find_regions(sea, "#")
    gives the islands made of "#". Without a value, touching cells that are
    equal form the regions and every cell belongs to one. Cells touch up,
    down, left and right, with diagonal=True also diagonally.

    >>> find_regions(["#.#", "#.."], "#")
    [[(0, 0), (1, 0)], [(0, 2)]]
    >>> sea = ["##..#",
    ...        "#...#",
    ...        "..#.."]
    >>> islands = find_regions(sea, "#")
    >>> len(islands), max(len(island) for island in islands)
    (3, 3)
    >>> find_regions(["aab", "abb"])
    [[(0, 0), (0, 1), (1, 0)], [(0, 2), (1, 1), (1, 2)]]
    """
    rows = _grid_rows(grid)
    height = len(rows)
    width = len(rows[0]) if rows else 0
    seen = [[False] * width for _ in range(height)]
    regions = []
    for row in range(height):
        for col in range(width):
            cell = rows[row][col]
            if seen[row][col] or (value is not None and cell != value):
                continue
            seen[row][col] = True
            region = [(row, col)]
            to_visit = [(row, col)]
            while to_visit:
                r, c = to_visit.pop()
                for nr, nc in neighbors(r, c, height, width, diagonal):
                    if not seen[nr][nc] and rows[nr][nc] == cell:
                        seen[nr][nc] = True
                        region.append((nr, nc))
                        to_visit.append((nr, nc))
            regions.append(sorted(region))
    return regions


def follow_path(moves, start=(0, 0), directions=None) -> list:
    """Walk along moves like "RRDL" and return every cell visited, start included.

    U, D, L and R (or N, S, W and E) step up, down, left and right. Cells are
    (row, col), so U means row - 1 and R means col + 1. Lowercase letters
    work too, spaces are skipped. For other letters give your own directions,
    a dict of (row step, col step) pairs.

    >>> follow_path("RRU")
    [(0, 0), (0, 1), (0, 2), (-1, 2)]
    >>> path = follow_path("RDLU")
    >>> path[-1], len(set(path))
    ((0, 0), 4)
    >>> arrows = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}
    >>> follow_path(">>^", start=(5, 5), directions=arrows)
    [(5, 5), (5, 6), (5, 7), (4, 7)]
    """
    if directions is None:
        directions = {
            "U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1),
            "N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1),
        }
    row, col = start
    path = [(row, col)]
    for move in moves:
        if move.isspace():
            continue
        step = directions.get(move) or directions.get(move.upper())
        if step is None:
            known = ", ".join(str(key) for key in directions)
            raise ValueError(f"unknown move {move!r}, the known moves are {known}")
        row, col = row + step[0], col + step[1]
        path.append((row, col))
    return path
