"""
Heuristic functions for pathfinding algorithms.

This module intentionally exposes:
- manhattan_distance
- euclidean_distance
- get_heuristic_function (factory)
"""

import math


def manhattan_distance(node1, node2):
    """
    Manhattan distance heuristic:
    |x1 − x2| + |y1 − y2|
    """
    return abs(node1.row - node2.row) + abs(node1.col - node2.col)


def euclidean_distance(node1, node2):
    """
    Euclidean distance heuristic:
    sqrt((x1 − x2)^2 + (y1 − y2)^2)
    """
    dx = node1.row - node2.row
    dy = node1.col - node2.col
    return math.sqrt(dx * dx + dy * dy)


def get_heuristic_function(heuristic_name):
    """
    Factory function to retrieve the heuristic function by name.

    Accepts: "Manhattan", "Euclidean"
    Defaults to Manhattan if unknown.
    """
    if heuristic_name == "Euclidean":
        return euclidean_distance
    return manhattan_distance