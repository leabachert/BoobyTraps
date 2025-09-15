"""
Implements a modified BFS algorithm to find the shortest path out of a labyrinth containing
empty cells, solid walls and traps. The impact that a trap has on the labyrinth is defined by the 
traps domination order.
"""
from collections import deque
import sys
import argparse

RED = "\033[91m"
GREEN = "\033[32m"
YELLOW = "\033[38;5;208m"
BOLD = "\033[1m"
RESET = "\033[0m"

def modified_bfs(trap_order, width, height, grid, start, end, demo_visited=False, demo_steps=False, demo_wait=False):
    """
    Solves the shortest path problem of the labyrinth using a modified BFS algorithm
    """
    trap_order = {trap: i for i, trap in enumerate(trap_order) if trap.isalpha() and trap.isupper()}
    # Save domination order of traps as dict[str, int]

    visited = [[set() for _ in range(width)] for _ in range(height)]
    # Save all visited combinations of positions and active traps
    # as list[list[set[frozenset[str]]]]
    # A width x height matrix containing all possible combinations
    # of active traps for each position

    queue = deque()
    queue.append((start[0], start[1], 0, frozenset(), [(start[0], start[1])]))
    # BFS Queue (x-position, y-position, steps, active traps, path)
    # Initialized with the starting position
    # deque[tuple[int, int, int, frozenset[str], list[tuple[int,int]]]]
    visited[start[1]][start[0]].add(frozenset())

    print_initial_grid(grid, start, end) # ADDITIONAL OUTPUT

    counter = 0

    while queue:
        x, y, steps, active_traps, path = queue.popleft()
        # print(f"NEXT: Visiting ({x},{y}) with active traps: {active_traps}") #DEBUG
        # Get next position and active traps combination from queue
        if demo_steps:
            print_step(x, y, steps, active_traps, path, grid, counter) # ADDITIONAL OUTPUT
            if demo_wait:
                input("")
        counter += 1

        if is_goal(x, y, end):
            if demo_visited:
                print_visited(visited) # ADDITIONAL OUTPUT
            return steps, path

        for new_x, new_y in valid_neighbors(x, y, width, height, grid):
            # Only consider valid neighboring positions
            position = grid[new_y][new_x]

            state = set(active_traps) # Copy active traps as set for mutability

            if position in trap_order:
                # Check if current position is a trap
                domination = trap_order[position]
                if position in active_traps:
                    # Check if trap has already been activated
                    continue
                state.update(traps for traps in trap_order if trap_order[traps] <= domination)
                # Update active traps if new trap(s) gets activated

            new_state = frozenset(state) # Save new state as frozenset for immuatbility

            if new_state not in visited[new_y][new_x]:
                # Check if combination of postion and active traps has already been visited
                # print(f"VISITED ({new_x},{new_y}), traps: {new_state}") #DEBUG
                visited[new_y][new_x].add(new_state)
                # print(f"QUEUE ({new_x},{new_y}), traps: {sorted(new_state)} from ({x},{y})") #DEBUG
                queue.append((new_x, new_y, steps + 1, new_state, path + [(new_x, new_y)]))
                # Save to visited and BFS queue

    return "IMPOSSIBLE" # Output if no path is found

def is_goal(x, y, end):
    """
    Checks if a position is the goal position.
    If the goal position is reached, mark the shortest path with '*'
    """
    if (x, y) == end:
        return True
    return False

def valid_neighbors(x, y, width, heigth, grid):
    """
    Checks all neighboring cells for validity (map limit, wall) and saves them in a list
    """
    neighbors = [(-1,0), (1,0), (0,-1), (0,1)]
    result = []
    for dx, dy in neighbors:
        new_x, new_y = x + dx, y + dy
        if 0 <= new_x < width and 0 <= new_y < heigth and grid[new_y][new_x] != '#':
            # Check if position is wall or out of grid limits
            result.append((new_x, new_y))
    return result

### FUNCTION FOR ADDITIONAL OUTPUT ###
def print_initial_grid(grid, start, end):
    print("\n--- Initial Grid ---")
    for row in grid:
        print(' '.join(row))
    print(f"Start: {start}")
    print(f"Goal: {end}")

### FUNCTION FOR ADDITIONAL OUTPUT ###
def print_step(x, y, steps, active_traps, path, grid, counter):
    """
    Prints the current step for visualization
    """
    print(f"\n--- Schritt {counter} ---")
    print(f"Position: ({x}, {y})")
    print(f"Steps: {steps}")
    print(f"Active Traps: {sorted(active_traps)}")

    tmp_grid = [row[:] for row in grid]
    for px, py in path:
        if tmp_grid[py][px] not in ('S', 'G'):
            tmp_grid[py][px] = '*'

    print("Current Path:")
    for py in range(len(tmp_grid)):
        row_output = []
        for px in range(len(tmp_grid[0])):
            symbol = tmp_grid[py][px]

            if (px, py) == (x, y):
                symbol = BOLD + GREEN + symbol + RESET # current position
            elif len(path) > 1 and (px, py) == path[-2]:
                symbol = BOLD + YELLOW + symbol + RESET # previous position
            elif symbol == '*':
                symbol = BOLD + RED + symbol + RESET # path taken

            row_output.append(symbol)
        print(' '.join(row_output))

### FUNCTION FOR ADDITIONAL OUTPUT ###
def print_visited(visited):
    """
    Prints the visited matrix
    """
    print("\n--- Visited matrix with active trap sets per cell ---")
    for y, row in enumerate(visited):
        for x, states in enumerate(row):
            if states:
                sorted_states = sorted(states, key=lambda s: ''.join(sorted(s)))
                states_str = ', '.join(
                    '{' + ''.join(sorted(state)) + '}' for state in sorted_states
                    )
                print(f"Cell ({x},{y}): {states_str}")
    print()

def parse(input_data):
    """
    Parses the input by splitting it into lines and saving the content accordingly
    """
    lines = input_data.strip().split('\n')
    trap_order = lines[0]
    # First line: domination order of traps
    width, height = map(int, lines[1].split())
    # Second line: width and height of grid
    grid = [line.split() for line in lines[2:2+height]]
    # Lines 2 to (1 + height): grid
    start = tuple(map(int, lines[2+height].split()))
    # Line (2 + height): starting position
    end = tuple(map(int, lines[3+height].split()))
    # Line (3 + height): goal position
    return trap_order, width, height, grid, start, end

def solver(input_file, demo_steps=False, demo_visited=False, demo_wait = False):
    """
    Load input from file and run BFS.
    """
    try:
        with open(input_file, encoding='utf-8') as file:
            input_data = file.read()
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found, please provide a valid input file!")
        sys.exit(1)

    trap_order, width, height, grid, start, end = parse(input_data)
    result = modified_bfs(trap_order, width, height, grid, start, end, demo_steps=demo_steps, demo_visited=demo_visited, demo_wait = demo_wait)

    if result == "IMPOSSIBLE":
        print("\n--- No Path found ---")
        print("IMPOSSIBLE")
    else:
        steps, path = result
        marked_grid = [row[:] for row in grid]

        for x, y in path:
            marked_grid[y][x] = '*'

        print("\n--- Shortest Path found ---")
        print(f"Minimum Steps: {steps}")
        print("Shortest Path:")
        for py, row in enumerate(marked_grid):
            row_output = []
            for px, cell in enumerate(row):
                if cell == '*':
                    row_output.append(BOLD + RED + cell + RESET)
                else:
                    row_output.append(cell)
            print(' '.join(row_output))


def main():
    """
    Parses command-line arguments and runs solver.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")
    parser.add_argument("--steps", action="store_true")
    parser.add_argument("--visited", action="store_true")
    parser.add_argument("--wait", action="store_true")
    args = parser.parse_args()
    solver(args.input_file, demo_steps=args.steps, demo_visited=args.visited, demo_wait = args.wait)


if __name__ == "__main__":
    main()
