from src import config_parser
from mazegen import generator, solver
from src import visualizer
from src import validator
import sys


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            print("the program should be run with a single argument")
            sys.exit(1)
        config = config_parser.parse_config(sys.argv[1])
        maze_gen = generator.MazeGenerator(width=config['WIDTH'],
                                           height=config['HEIGHT'],
                                           perfect=config['PERFECT'])
        maze = maze_gen.generate(entry=config['ENTRY'], exit=config['EXIT'])
        maze.solution = solver.solve_this_maze(
            maze, config['ENTRY'], config['EXIT'])
        maze_gen.save_to_file(maze, config['OUTPUT_FILE'])
        if not validator.just_validate_walls(maze):
            print("Maze validation failed: wall consistency error.")
            exit(1)
        if not validator.just_validate_borders(maze):
            print("Maze validation failed: border walls missing.")
            exit(1)
        if not validator.just_no_3x3_open(maze):
            print("Maze validation failed: 3x3 open area detected.")
            exit(1)
        visualizer.start_visualizer(config)
    except FileNotFoundError:
        print("config file not found")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)
