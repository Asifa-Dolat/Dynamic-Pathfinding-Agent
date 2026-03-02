import pygame
import sys
import heapq

# Window Settings
WIDTH = 600
ROWS = 20
CELL_SIZE = WIDTH // ROWS

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREY = (200, 200, 200)

pygame.init()
win = pygame.display.set_mode((WIDTH, WIDTH))
pygame.display.set_caption("A* Pathfinding Visualizer")

grid = [[0 for _ in range(ROWS)] for _ in range(ROWS)]

start = None
goal = None
mode = "obstacle"  # Default mode

# Heuristic (Manhattan Distance)
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# Get neighbors
def get_neighbors(node):
    neighbors = []
    x, y = node
    directions = [(1,0), (-1,0), (0,1), (0,-1)]
    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < ROWS and 0 <= ny < ROWS:
            if grid[nx][ny] != 1:
                neighbors.append((nx, ny))
    return neighbors

# A* Algorithm
def a_star():
    global grid
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    visited = set()

    while open_set:
        current = heapq.heappop(open_set)[1]

        if current == goal:
            reconstruct_path(came_from, current)
            return

        visited.add(current)

        for neighbor in get_neighbors(current):
            temp_g = g_score[current] + 1

            if neighbor not in g_score or temp_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = temp_g
                f_score = temp_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score, neighbor))

        draw(visited)
    print("No Path Found")

# Reconstruct Path
def reconstruct_path(came_from, current):
    while current in came_from:
        current = came_from[current]
        if current != start:
            grid[current[0]][current[1]] = 2  # Path

# Draw Function
def draw(visited=set()):
    win.fill(WHITE)
    for i in range(ROWS):
        for j in range(ROWS):
            color = WHITE
            if (i, j) == start:
                color = GREEN
            elif (i, j) == goal:
                color = RED
            elif grid[i][j] == 1:
                color = BLACK
            elif grid[i][j] == 2:
                color = (0, 255, 0)
            elif (i, j) in visited:
                color = BLUE

            pygame.draw.rect(win, color,
                             (j*CELL_SIZE, i*CELL_SIZE, CELL_SIZE, CELL_SIZE))
            pygame.draw.rect(win, GREY,
                             (j*CELL_SIZE, i*CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)
    pygame.display.update()

# Main Loop
running = True
while running:
    draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                mode = "start"
            elif event.key == pygame.K_g:
                mode = "goal"
            elif event.key == pygame.K_o:
                mode = "obstacle"
            elif event.key == pygame.K_SPACE and start and goal:
                a_star()
            elif event.key == pygame.K_c:
                grid = [[0 for _ in range(ROWS)] for _ in range(ROWS)]
                start = None
                goal = None

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            row = y // CELL_SIZE
            col = x // CELL_SIZE

            if mode == "start":
                start = (row, col)
            elif mode == "goal":
                goal = (row, col)
            elif mode == "obstacle":
                if (row, col) != start and (row, col) != goal:
                    grid[row][col] = 1  # obstacle
pygame.quit()
sys.exit()