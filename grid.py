import random

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.walls = set()

    def generate_random(self, density=0.3):
        self.walls.clear()
        for r in range(self.rows):
            for c in range(self.cols):
                if random.random() < density:
                    self.walls.add((r, c))

    def toggle_wall(self, node):
        if node in self.walls:
            self.walls.remove(node)
        else:
            self.walls.add(node)

    def get_neighbors(self, node):
        r, c = node
        directions = [(1,0),(-1,0),(0,1),(0,-1)]

        neighbors = []
        for dr, dc in directions:
            nr, nc = r+dr, c+dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                if (nr, nc) not in self.walls:
                    neighbors.append((nr, nc))
        return neighbors