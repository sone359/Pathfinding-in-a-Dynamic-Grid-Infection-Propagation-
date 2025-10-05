# Pathfinding in a Dynamic Grid (Infection Propagation)

## Description

This personal Python 3 project is set in an imaginary context of a bacteriological war zone or rescue mission in a contaminated or radioactive area.
The goal is to determine whether there exists a **safe path** from a starting point to an exit within a **dynamic grid** representing a zone, avoiding contaminated areas that spread over time.
If such a path exists, the program must find and display it.

The project is based on pathfinding in a **dynamic state space**, using **A*** and **Dijkstra’s** algorithms — adapted here to an environment that evolves over time.

The program is designed to be run from the command line, taking a text file as input and displaying the result directly in the console.
It returns exit code **0** if a path is found and **1** otherwise.

The program reads a grid from a text file where each line has the same length. There must be exactly one character `C` (the player), and each character in the grid represents a specific type of cell:

| Character | Meaning                                     |
| --------- | ------------------------------------------- |
| `C`       | Player position (start) – only one expected |
| `T`       | Exit cell – one or more possible            |
| `I`       | Infected cell at step 0                     |
| `X`       | Impassable obstacle                         |
| `.`       | Empty, traversable cell                     |

*Valid example grids can be found in the `grids/` folder.*

---

## Usage

Open a console and run:

```bash
python main.py grids/grid1.txt
```

Replace `main.py` with the correct path to the script if necessary, and `grids/grid1.txt` with the path to the grid file you wish to process.

If you run the program **without any argument**, it will raise an error.

If you provide **more than one argument**, it will check whether the terms `"debug"` and/or `"dijkstra"` are among them.
All other arguments will be ignored.

If `"dijkstra"` is among the arguments, the program will use **Dijkstra’s algorithm** for pathfinding.
This guarantees finding one of the shortest possible paths but usually increases the number of iterations before a path is discovered.

Example comparison:

```bash
python test5.py grids/grid1.txt
RDDDDRRRRRRRRRRRDDDRRDL
python test5.py grids/grid1.txt dijkstra
RRRRDRDDDRDDRRDRRRDRR
```

If `"debug"` is among the arguments, an **interactive debug mode** is activated.
This allows step-by-step visualization of the algorithm’s progress on the grid to check correctness.

At each iteration, it displays:

* The iteration number
* The grid step (showing the infection’s progression)
* The current state of the grid with the player’s position

Each cell is represented by a symbol describing its content (`I`, `T`, `C`, `X`, `.`) and a symbol describing its traversal state (`O` for current path, `°` for visited but not current, `.` for known but not traversed, and `-` for unknown).

This mode works for both A* and Dijkstra and makes it easy to compare their iteration counts.

---

## Development Context

The project was designed as a **technical demonstration** for a fictional client, with specific performance and delivery requirements.
Its purpose was to practice developing an efficient algorithmic solution in Python after a long period of programming in other languages.

The project runs as an **automated process** on multiple text files representing grids, aiming to determine whether a path exists for the player to reach an exit without becoming infected.
The player is represented by `C`, exits by `T`, infected cells by `I`, obstacles by `X`, and traversable cells by `.`.

The program is meant to be executed automatically on a **Linux server**, taking a text file as input, displaying a path if found, and returning **exit code 0** when successful or **1** otherwise.

Performance in both **time** and **memory** was a goal.

---

## Architecture

### Development Strategy

In a pathfinding project like this, three main factors are in tension:

* Time efficiency
* Memory efficiency
* Algorithm admissibility (guarantee of finding an optimal path)

Since neither time nor memory is an absolute constraint here, **time performance** was prioritized, as the program is intended to run on a Linux server with sufficient memory.

Thus, the following strategy was chosen:

1. Read and convert the grid into a graph representation.
2. Apply the **A*** algorithm to find a path if one exists.
3. Display the resulting path if successful.

Given the priority on speed rather than optimality, **A*** was chosen.
However, if finding the shortest path is required, an optional command-line argument enables **Dijkstra’s algorithm**, which is a special case of A* where the heuristic equals zero.
Note that this implementation is not the most optimized version of Dijkstra, as some computations needed for A* are still performed.

Since the grid evolves dynamically over time (infection spreads at each step), it was necessary to **cache** the state of each cell and exits for every time step already encountered.
This approach favors speed at the cost of additional memory usage.

---

### Technical Architecture

![Logical View](public/diagramme_organisation_fonctionnelle.png "Logical View")

To reduce unnecessary complexity, no external graph library was used.
Instead, two custom classes were implemented:

* `Node`: representing a single grid cell
* `Graph`: managing the overall grid and the search process

Each resides in its own module.
This design allows specialization for the problem context without resorting to inheritance, making the code less generic but more efficient.

The program also uses:

* `typing` → for static type checking and code clarity
* `collections.deque` → as a queue
* `heapq` → as a binary heap priority queue (for efficient retrieval of the node with the lowest estimated cost in O(1))
* `sys` → for reading command-line arguments

All are **standard Python libraries**, ensuring portability without external dependencies.

Thus, the program works on any system with a standard Python 3 installation, regardless of the OS.

---

### Program Flow

The program runs on a **single thread and process**, executing all tasks sequentially.

Its process view is therefore linear:

![Process View](public/diagramme_vue_processus.png "Process View")

The main steps are as follows:

1. The program checks that a valid text file path is provided as the first argument. Otherwise, it raises an error.

2. The file is read and parsed into a `Graph` object.

   * It validates the grid format.
   * It creates a `Node` object for each cell, assigning coordinates and neighbors.
   * It identifies the player’s start cell and the exits for the current step.

3. It parses additional arguments (`dijkstra`, `debug`) and calls `Graph.a_star()` with the appropriate parameters.

4. Inside `a_star`:

   * The **closed list** (visited nodes) is initialized as a `deque`.
   * The **open list** (known nodes) is a **binary heap**, starting with the player’s node.

5. While the open list is not empty:

   * Set the grid to the current node’s time step.
   * Check whether non-infected exits remain; if not, terminate.
   * If in debug mode, display the grid and wait for user input.
   * If an exit is reached, reconstruct the path by backtracking through node parents, display it, and exit with code 0.
   * Otherwise, for each neighbor:

     1. Set its cost as the current node’s cost + 1.
     2. Set its total cost as its cost + heuristic (Manhattan distance by default, 0 in Dijkstra mode).
     3. Set its parent to the current node.
     4. Set its time step to current step + 1.
     5. Add it to the open list.
   * After each step, call `end_step()` to propagate infection and cache the new grid state.

6. If no path is found, the program terminates with exit code **1**.

---

## Validation Plan

Three main aspects must be validated:

* **Internal correctness** of functions and methods
* **Pathfinding validity** (exit code 0 when a path exists, 1 otherwise)
* **Path accuracy** (the displayed sequence of moves corresponds to a valid safe route)

Most methods include **doctests** for unit testing.
They can be run using:

```bash
python -m doctest -v node.py
python -m doctest -v graph.py
```

These tests confirm whether a path is found when it should be and not found otherwise.

However, they do **not** verify that the displayed sequence of moves is correct.
That must be checked manually by following the moves step-by-step on the grid while simulating infection spread.

---

## Author

**Simon Biffe**

## Last Update

**April 26, 2024**
