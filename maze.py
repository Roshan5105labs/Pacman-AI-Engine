def load_maze(maze):
    maze_map = []
    with open(maze, 'r') as m:
        for characters in m:
            input_grid = characters.strip('\n')
            maze_map.append(list(input_grid))
    return maze_map

grid = load_maze('maze.txt')
height = len(grid)
width = len(grid[0])
