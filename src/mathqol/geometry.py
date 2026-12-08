"""Geometry

Distances, triangles (is it a triangle, area, right angle) and polygons
(perimeter and area from the corner points).
"""

import math


def distance(p, q) -> float:
    """Return the straight-line distance between two points (any dimension).

    >>> distance((0, 0), (3, 4))
    5.0
    >>> distance((1, 2, 3), (1, 2, 3))
    0.0
    """
    if len(p) != len(q):
        raise ValueError("distance() needs two points with the same number of coordinates")
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(p, q)))


def is_triangle(a, b, c) -> bool:
    """Return True if three lengths can be the sides of a triangle.

    Every side has to be shorter than the other two together.

    >>> is_triangle(3, 4, 5)
    True
    >>> is_triangle(1, 2, 3)
    False
    """
    return a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a


def triangle_area(a, b, c) -> float:
    """Return the area of a triangle from its three sides (Heron's formula).

    >>> triangle_area(3, 4, 5)
    6.0
    """
    if not is_triangle(a, b, c):
        raise ValueError(f"{a}, {b} and {c} cannot be the sides of a triangle")
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def is_right_triangle(a, b, c) -> bool:
    """Return True if three sides form a right triangle (in any order).

    Small floating point errors are tolerated.

    >>> is_right_triangle(5, 3, 4)
    True
    >>> is_right_triangle(2, 3, 4)
    False
    """
    x, y, z = sorted((a, b, c))
    return is_triangle(x, y, z) and math.isclose(x * x + y * y, z * z)


def polygon_perimeter(points) -> float:
    """Return the perimeter of a polygon given by its corners in order.

    >>> polygon_perimeter([(0, 0), (4, 0), (4, 3)])
    12.0
    """
    points = list(points)
    total = 0.0
    for i in range(len(points)):
        total += distance(points[i], points[(i + 1) % len(points)])
    return total


def polygon_area(points) -> float:
    """Return the area of a polygon given by its corners in order.

    Uses the shoelace formula; the corners may go clockwise or
    counter-clockwise.

    >>> polygon_area([(0, 0), (4, 0), (4, 3)])
    6.0
    """
    points = list(points)
    twice_area = 0
    for i in range(len(points)):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % len(points)]
        twice_area += x1 * y2 - x2 * y1
    return abs(twice_area) / 2
