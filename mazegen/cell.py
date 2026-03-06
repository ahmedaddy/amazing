from typing import Dict


class Cell:
    """Represents a single cell in the maze."""

    def __init__(self, x: int, y: int) -> None:
        self.x: int = x
        self.y: int = y
        self.walls: Dict[str, bool] = {
            'N': True,
            'E': True,
            'S': True,
            'W': True
        }
        self.visited: bool = False

    def has_wall(self, direction: str) -> bool:
        """Check if there's a wall in the given direction.

        :param direction: Direction to check ('N', 'E', 'S', 'W')
        :return: True if wall exists, False otherwise
        """
        return bool(self.walls[direction])

    def remove_wall(self, direction: str) -> None:
        """Remove wall in the given direction.

        :param direction: Direction to remove wall ('N', 'E', 'S', 'W')
        """
        self.walls[direction] = False

    def add_wall(self, direction: str) -> None:
        """Add wall in the given direction.

        :param direction: Direction to add wall ('N', 'E', 'S', 'W')
        """
        self.walls[direction] = True
