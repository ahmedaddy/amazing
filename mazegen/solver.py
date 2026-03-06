from typing import List, Tuple
from collections import deque
from .maze import Maze


def get_reachable_neighbors(maze: Maze, x: int, y: int) \
        -> List[Tuple[int, int, str]]:
    """Get the reachable neighbors of a cell in the maze.
    param maze: Maze object.
    param x: X-coordinate of the cell.
    param y: Y-coordinate of the cell.
    return: List of tuples containing the coordinates and direction
of reachable neighbors."""
    neighbors: List[Tuple[int, int, str]] = []
    cell = maze.get_cell(x, y)
    if not cell:
        return neighbors
    if not cell.has_wall('N'):
        neighbors.append((x, y - 1, 'N'))
    if not cell.has_wall('S'):
        neighbors.append((x, y + 1, 'S'))
    if not cell.has_wall('E'):
        neighbors.append((x + 1, y, 'E'))
    if not cell.has_wall('W'):
        neighbors.append((x - 1, y, 'W'))
    return neighbors


def solve_this_maze(maze: Maze, entry: Tuple[int, int],
                    exit_pos: Tuple[int, int]) -> List[str]:
    """Solve the maze using BFS and return the path from entry to exit.
    param maze: Maze object to be solved.
    param entry: Tuple of (x, y) coordinates for the entry point.
    param exit_pos: Tuple of (x, y) coordinates for the exit point.
    return: List of directions (N, S, E, W) representing the path
from entry to exit. Empty list if no path exists."""
    queue: deque[Tuple[int, int, List[str]]] = deque()
    queue.append((entry[0], entry[1], []))
    visited: dict[Tuple[int, int], bool] = {}
    visited[(entry[0], entry[1])] = True
    while queue:
        x, y, path = queue.popleft()
        if (x, y) == exit_pos:
            return list(path)
        for next_x, next_y, direction in get_reachable_neighbors(maze, x, y):
            if (next_x, next_y) not in visited:
                visited[(next_x, next_y)] = True
                queue.append((next_x, next_y, path + [direction]))
    return []
