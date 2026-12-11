
from collections import deque
import os
import time

MAZE = [
    "S...#.....",
    ".##.#.##..",
    "...#....#.",
    ".####.#...",
    "......#.#.",
    "##.##...#.",
    "...#....#.",
    ".#...##...",
    "...#.....E"
]

ROWS = len(MAZE)
COLS = len(MAZE[0])

def find_position(symbol):
    for r in range(ROWS):
        for c in range(COLS):
            if MAZE[r][c] == symbol:
                return (r, c)

def get_neighbors(position):
    r, c = position
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        nr, nc = r + dr, c + dc

        if (0 <= nr < ROWS and
            0 <= nc < COLS and
            MAZE[nr][nc] != '#'):
            neighbors.append((nr, nc))

    return neighbors

def display_maze(visited=None, path=None):
    visited = visited or set()
    path = path or set()

    os.system("cls" if os.name == "nt" else "clear")

    for r in range(ROWS):
        line = ""

        for c in range(COLS):
            pos = (r, c)
            cell = MAZE[r][c]

            if cell in ("S", "E", "#"):
                line += cell + " "
            elif pos in path:
                line += "* "
            elif pos in visited:
                line += "o "
            else:
                line += ". "

        print(line)

    print("\nS = Start | E = End | # = Wall")
    print("* = Final Path | o = Visited")

def reconstruct_path(parent, start, end):
    if end not in parent:
        return None

    path = []
    current = end

    while current != start:
        path.append(current)
        current = parent[current]

    path.append(start)
    path.reverse()

    return path

def bfs():
    start = find_position("S")
    end = find_position("E")

    queue = deque([start])
    visited = {start}
    parent = {}

    print("\nRunning BFS...")

    while queue:
        current = queue.popleft()

        display_maze(visited)
        time.sleep(0.15)

        if current == end:
            path = reconstruct_path(parent, start, end)
            display_maze(visited, set(path))
            print("\nBFS: Shortest path found!")
            print("Path length:", len(path) - 1)
            print("Visited nodes:", len(visited))
            return path

        for neighbor in get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    print("BFS: No path found!")
    return None

def dfs():
    start = find_position("S")
    end = find_position("E")

    stack = [start]
    visited = {start}
    parent = {}

    print("\nRunning DFS...")

    while stack:
        current = stack.pop()

        display_maze(visited)
        time.sleep(0.15)

        if current == end:
            path = reconstruct_path(parent, start, end)
            display_maze(visited, set(path))
            print("\nDFS: Path found!")
            print("Path length:", len(path) - 1)
            print("Visited nodes:", len(visited))
            return path

        for neighbor in reversed(get_neighbors(current)):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                stack.append(neighbor)

    print("DFS: No path found!")
    return None

def main():
    while True:
        print("\n========== MAZE SOLVER ==========")
        print("1. Solve using BFS")
        print("2. Solve using DFS")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            bfs()
        elif choice == "2":
            dfs()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
