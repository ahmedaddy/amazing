from typing import Optional, Tuple
from mazegen.maze import Maze
from mazegen.cell import Cell


def just_validate_walls(maze: Maze) -> bool:
    """Validates that all walls in the maze are consistent.
    Exits if any inconsistency is found.
    param maze: Maze object to be validated.
    return: True if all walls are consistent, False otherwise."""
    for y in range(maze.height):
        for x in range(maze.width):
            cell: Optional[Cell] = maze.get_cell(x, y)
            if not cell:
                continue
            if cell.has_wall('E'):
                if x + 1 < maze.width:
                    east_nb: Optional[Cell] = maze.get_cell(x + 1, y)
                    if east_nb and not east_nb.has_wall('W'):
                        return False
            else:
                if x + 1 < maze.width:
                    east_nb2: Optional[Cell] = maze.get_cell(x + 1, y)
                    if east_nb2 and east_nb2.has_wall('W'):
                        return False
            if cell.has_wall('S'):
                if y + 1 < maze.height:
                    south_nb: Optional[Cell] = maze.get_cell(x, y + 1)
                    if south_nb and not south_nb.has_wall('N'):
                        return False
            else:
                if y + 1 < maze.height:
                    south_nb2: Optional[Cell] = maze.get_cell(x, y + 1)
                    if south_nb2 and south_nb2.has_wall('N'):
                        return False
    return True


def just_validate_borders(maze: Maze) -> bool:
    """check that all border cells have walls on the outside.
    param maze: Maze object to be validated.
    return: True if all border cells have walls on the outside,
False otherwise."""
    for x in range(maze.width):
        top: Optional[Cell] = maze.get_cell(x, 0)
        bottom: Optional[Cell] = maze.get_cell(x, maze.height - 1)
        if not top or not top.has_wall('N'):
            return False
        if not bottom or not bottom.has_wall('S'):
            return False
    for y in range(maze.height):
        left: Optional[Cell] = maze.get_cell(0, y)
        right: Optional[Cell] = maze.get_cell(maze.width - 1, y)
        if not left or not left.has_wall('W'):
            return False
        if not right or not right.has_wall('E'):
            return False
    return True


def just_no_3x3_open(maze: Maze) -> bool:
    """Checks that there are no 3x3 open areas in the maze.
    param maze: Maze object to be validated.
    return: True if there are no 3x3 open areas, False otherwise."""
    for y in range(maze.height - 2):
        for x in range(maze.width - 2):
            is_open = True
            for cy in range(y, y + 3):
                for cx in range(x, x + 3):
                    check_cell: Optional[Cell] = maze.get_cell(cx, cy)
                    if not check_cell:
                        is_open = False
                        break
                    if cx < x + 2:
                        if check_cell.has_wall('E'):
                            is_open = False
                            break
                    if cy < y + 2:
                        if check_cell.has_wall('S'):
                            is_open = False
                            break
                if not is_open:
                    break
            if is_open:
                return False
    return True


def is_42_cell(cell: Cell) -> bool:
    """Checks if a cell is a 42-cell (all walls present).
    param cell: Cell object to be checked.
    return: True if the cell is a 42-cell, False otherwise."""
    return (
        cell.has_wall('N')
        and cell.has_wall('E')
        and cell.has_wall('S')
        and cell.has_wall('W')
    )


def validate_connectivity(maze: Maze) -> bool:
    """Checks that all non-42 cells are reachable from the entry cell.
    param maze: Maze object to be validated.
    return: True if all non-42 cells are reachable from the entry cell,
False otherwise."""
    from collections import deque
    from mazegen.solver import get_reachable_neighbors

    total_cells = 0
    for y in range(maze.height):
        for x in range(maze.width):
            cell = maze.get_cell(x, y)
            if cell and not is_42_cell(cell):
                total_cells += 1

    entry_x, entry_y = maze.entry
    visited: set[Tuple[int, int]] = set()
    visited.add((entry_x, entry_y))
    queue: deque[Tuple[int, int]] = deque()
    queue.append((entry_x, entry_y))
    while queue:
        x, y = queue.popleft()
        for nx, ny, direction in get_reachable_neighbors(maze, x, y):
            if (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append((nx, ny))

    if len(visited) != total_cells:
        print(f"Connectivity failed: {len(visited)} reachable"
              f" vs {total_cells} non-42 cells.")
        return False
    return True
