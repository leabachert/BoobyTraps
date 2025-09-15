# Booby Traps

This Repository holds a solution approach to the ACM programming contest Problem *Booby Traps*.

**Booby Traps** solves the shortest path problem inside a labyrinth containing empty cells, solid walls and traps.
Different kinds of traps have a different impact on the state of the labyrinth, which is defined by a domination order. When a trap gets activated, it activates all traps of the same kind and all traps that are weaker according to the domination order. Activated traps block a cell. 

The approach utilizes BFS layer-by-layer traversal and modifies the core logic to handle these dynamically changing environments.

## Requirements

You need to have Python installed on your machine. To check if python is installed you can use the command

```bash
python --version
```

If Python is not installed, you can download it from here: [https://www.python.org/downloads/](https://www.python.org/downloads/)

## Running the file

To run the script navigate to the directory where the file is saved.

There are three **predefined examples**:
- Example 1: Can be solved with 15 steps
```bash
ZYXWVUTSRQPONMLKJIHGFEDCBA
10 8
# # # # . . . . # #
. . . . D # # . . #
. # # # . # # C # #
. B . . . . . . . .
# # # # A # . # # .
# . . . . . . # B .
. . # # C # D . . #
# . . E . . . . # #
1 1
6 7
```

- Example 2: Can not be solved
```bash
ABCDEFGHIJKLMNOPQRSTUVWXYZ
5 4
. A . . . 
# . . C #
# . # E B
# E C D #
0 0
3 3
```

- Example 3: Can be solved with 17 steps
```bash
ZYXWVUTSRQPONMLKJIHGFEDCBA
8 8
# # # # . # # #
# . . C . . . #
# A # # # # D #
# . . . . . . #
# # # . # # # #
# . . B . . . #
# A # # # B # #
. . . . . . . .
4 0
4 7
```

To **run the script** with one of the predefined examples, simply use the following commands:
```bash
python booby_traps.py filename
```

or on macOS:

```bash
python3 booby_traps.py filename
```

Running the script will return the number of minimum steps needed to reach the goal position if there is a path to the goal position. In addition the labyrinth is returned where the shortest path is marked in red as '*'.
If there is no possible path to reach the goal position, the script will return IMPOSSIBLE.

Additionally, there are the following options to use:

```bash
--visited
--steps
--steps --wait
```

to print the visited matrix, to print each step at once or to print each step after another.