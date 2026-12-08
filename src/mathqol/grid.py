"""Grids

Neighboring cells in a grid, for minesweeper, the game of life, mazes and
other board puzzles.
"""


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
