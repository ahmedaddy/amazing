# A-Maze-ing

*This project has been created as part of the 42 curriculum by jgaadi and aaddy.*

## Description

A Python maze generator that reads a configuration file, builds a random maze using the Recursive Backtracker algorithm, solves it with BFS, and displays the result in the terminal using curses. The maze is saved in hexadecimal format and contains a visible "42" pattern made of fully closed cells. Supports perfect mazes (single unique path) and imperfect mazes (multiple routes via loop insertion).

## Instructions

### Requirements

- Python 3.10+
- `flake8` and `mypy` (for linting)
- `build` (for packaging)

### Installation

```bash
make install
```

### Run

```bash
make run
```

Or manually:

```bash
python3 a_maze_ing.py config.txt
```

### Configuration

Create a config file with these keys:

```
WIDTH=10
HEIGHT=10
ENTRY=0,0
EXIT=9,6
PERFECT=True
OUTPUT_FILE=maze.txt
```

### Other commands

```bash
make lint       # flake8 + mypy
make clean      # remove caches and build files
make build      # build the mazegen package (.whl)
make debug      # run with pdb
```

## Resources
- [Breadth-first search — Wikipedia](https://en.wikipedia.org/wiki/Breadth-first_search)
- [Python curses module — docs.python.org](https://docs.python.org/3/library/curses.html)
- [Python packaging — packaging.python.org](https://packaging.python.org/en/latest/tutorials/packaging-projects/)

### AI usage

AI (GitHub Copilot) was used for:

- Eplain the project structure and make it easier to understand (like rewriting subject)
- Fixing linting errors (flake8/mypy) and trailing whitespace
- Explaining code logic when asked
