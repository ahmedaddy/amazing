from typing import List, Tuple, Optional, Dict
from .cell import Cell


class Maze:
    def __init__(
                    self, width: int, height: int,
                    entry: Tuple[int, int], exit: Tuple[int, int]):
        """
        Initialize maze.

        Args:
            width: Number of cells horizontally
            height: Number of cells vertically
            entry: Entry position (x, y)
            exit: Exit position (x, y)
        """
        self.width: int = width
        self.height: int = height
        self.entry: Tuple[int, int] = entry
        self.exit: Tuple[int, int] = exit
        self.cells: List[List[Cell]] = [
            [Cell(x, y) for x in range(width)]
            for y in range(height)
        ]
        self.solution: List[str] = []

    def get_cell(self, x: int, y: int) -> Optional[Cell]:
        """Get cell at position (x, y)."""
        if (0 <= x and x < self.width) and (0 <= y and y < self.height):
            return self.cells[y][x]
        return None

    def get_neighbors(self, x: int, y: int) -> List[Tuple[int, int, str]]:
        """Get neighbors of cell at (x, y)."""
        directions: Dict[str, Tuple[int, int]] = {
            'N': (0, -1),
            'E': (1, 0),
            'S': (0, 1),
            'W': (-1, 0)
        }
        neighbors: List[Tuple[int, int, str]] = []
        for dir_from, (dx, dy) in directions.items():
            nx, ny = x + dx, y + dy
            if ((0 <= nx and nx < self.width) and
                    (0 <= ny and ny < self.height)):
                neighbors.append((nx, ny, dir_from))
        return neighbors
