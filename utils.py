
> ✅ README.md me **bas instructions aur description** likhte hain. Yahan code mat likho, sirf instructions aur structure.  

---

## **2️⃣ utils.py**

**Purpose:**  
- utils.py me **helper functions** rakhe jaate hain, jise aap `main.py` me import karke use kar sakte hain.  
- Example: **heuristics, grid generation, random obstacles, neighbor finding**.  

**Example utils.py:**

```python
import random

def manhattan_distance(a, b):
    """Calculate Manhattan distance between two points a and b"""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def generate_grid(rows, cols, obstacle_prob=0.3):
    """Generate a random grid with obstacles"""
    grid = []
    for i in range(rows):
        row = []
        for j in range(cols):
            if random.random() < obstacle_prob:
                row.append(1)  # obstacle
            else:
                row.append(0)  # free space
        grid.append(row)
    return grid

def get_neighbors(node, grid):
    """Return valid neighbors of a node"""
    rows = len(grid)
    cols = len(grid[0])
    x, y = node
    neighbors = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
            neighbors.append((nx, ny))
    return neighbors