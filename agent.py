import random

def spawn_dynamic_obstacle(grid, probability=0.02, start=None, goal=None):
    if random.random() < probability:
        r = random.randint(0, grid.rows-1)
        c = random.randint(0, grid.cols-1)
        if (r,c) != start and (r,c) != goal:
            grid.walls.add((r,c))