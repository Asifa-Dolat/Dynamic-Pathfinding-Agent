Dynamic Pathfinding Agent
Overview

This project implements a Dynamic Pathfinding Agent that navigates a grid-based environment, avoiding obstacles while finding the shortest path.
The agent uses both Greedy Best-First Search (GBFS) and A* algorithms and supports dynamic obstacles with real-time re-planning if the path is blocked.

Features

Dynamic Grid Size: User-defined rows × columns

Fixed Start & Goal Nodes for each episode

Random Map Generation: User-defined obstacle density

Interactive Map Editor: Click to add or remove obstacles

Search Algorithms: GBFS and A*

Dynamic Obstacles: Automatically re-plans path if blocked

GUI Visualization: Using Pygame with real-time updates

Metrics Dashboard: Tracks nodes visited, path cost, and execution time

Installation & How to Run

Install Python 3.x

Install required dependencies:

pip install pygame

Run the program:

python main.py

Controls:

Press S → Click to set Start node

Press G → Click to set Goal node

Press O → Click to add/remove obstacles

Press SPACE → Run the selected search algorithm

Press C → Clear the grid

Future Enhancements

Randomly spawning obstacles while the agent moves

Adding more algorithms (e.g., Dijkstra) for comparison

Advanced metrics and performance visualization