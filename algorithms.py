import heapq
import time

def reconstruct_path(came_from, current):
    path = []
    while current in came_from:
        path.append(current)
        current = came_from[current]
    path.reverse()
    return path

def a_star(grid, start, goal, heuristic):
    start_time = time.time()

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}
    visited = set()

    nodes_expanded = 0

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            exec_time = (time.time() - start_time) * 1000
            return reconstruct_path(came_from, current), nodes_expanded, exec_time

        visited.add(current)
        nodes_expanded += 1

        for neighbor in grid.get_neighbors(current):
            if neighbor in visited:
                continue

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f, neighbor))

    return None, nodes_expanded, 0


def greedy_bfs(grid, start, goal, heuristic):
    start_time = time.time()

    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    visited = set()
    nodes_expanded = 0

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            exec_time = (time.time() - start_time) * 1000
            return reconstruct_path(came_from, current), nodes_expanded, exec_time

        visited.add(current)
        nodes_expanded += 1

        for neighbor in grid.get_neighbors(current):
            if neighbor not in visited:
                came_from[neighbor] = current
                f = heuristic(neighbor, goal)
                heapq.heappush(open_set, (f, neighbor))

    return None, nodes_expanded, 0