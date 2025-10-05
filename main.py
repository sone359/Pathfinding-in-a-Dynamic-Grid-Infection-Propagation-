#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys

from graph import Graph

if __name__ == "__main__":

    if len(sys.argv) < 2:
        raise ValueError("You should provide the path of the file as argument.")
    if not sys.argv[1].endswith(".txt"):
        raise ValueError("The file should have a txt extension.")

    with open(sys.argv[1], "r") as file:
        grid = file.read()
    grid_graph = Graph(grid)

    debug = "debug" in sys.argv
    if len(sys.argv) > 2 and "dijkstra" in sys.argv:
        PATH = grid_graph.a_star(type_heuristic="dijkstra", debug=debug)
    else:
        PATH = grid_graph.a_star(debug=debug)

    if not PATH:
        sys.exit(1)
    sys.exit(0)
