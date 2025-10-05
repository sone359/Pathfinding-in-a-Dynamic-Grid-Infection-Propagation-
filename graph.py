from typing import List
from collections import deque
import heapq

from node import Node


class Graph:
    """
    Class representing a graph.

    The graph represents a grid where each box is a node of the graph.

    Attributes
    ----------
    nodes : dict
        Dictionary where the keys are the coordinates of the boxes and the
        values are the nodes representing the boxes.
    character_case : Node
        Node representing the current box of the character.
    end_cases : dict
        Dictionary where the keys are the steps and the values are the list
        of target boxes at this step.
    _step : int
        Current step of the graph.
    _max_step : int
        Maximum step reached by the graph.
    _max_lat : int
        Maximum latitude of the grid.
    _max_long : int
        Maximum longitude of the grid.

    Methods
    -------
    __init__(grid: str) -> None
        Initialize a Graph object with a grid.
    _build_graph(grid: str) -> None
        Build the graph from the grid getted as argument.
    convert_to_grid(known: List[Node] = None, traveled: List[Node] = None) -> str
        Convert the graph to a printable grid.
    show(known: List[Node] = None, traveled: List[Node] = None, call: List[int] = [0]) -> None
        Show the grid in the console.
    propagate() -> None
        Propagates the infected state on the neighboring boxes.
    end_step() -> None
        End the current step and go to the next one.
    manhattan(node: Node) -> int
        Return the manhattan distance between a node and the target boxes.
    a_star(type_heuristic: str = "manhattan", debug: bool = False) -> bool
        Find a path from the initial box to an target box using the A* algorithm.
    """

    def __init__(self, grid: str) -> None:
        """
        Initialize a Graph object with a grid.

        Parameters
        ----------
        grid : str
            Grid representing the graph. It should be a string where each
            line represents a line of the grid and each character represents
            a box. The possible characters are '.' for an clean box, 'X' for
            a obstacle box, 'T' for an target box, 'I' for a infected box and 'C' for the
            initial box.

        Returns
        -------
        None

        """
        self.nodes = {}
        self.character_case = None
        self.end_cases = {0: []}

        self._step = 0
        self._max_step = 0
        self._max_lat = 0
        self._max_long = 0

        self._build_graph(grid)

    def _build_graph(self, grid: str) -> None:
        """
        Build the graph from the grid getted as argument.

        >>> graph = Graph("C.X.T")
        >>> print(graph.convert_to_grid())
        C.X.T

        Parameters
        ----------
        grid : str
            Grid representing the graph. It should be a string where each
            line represents a line of the grid and each character represents
            a box. The possible characters are '.' for an clean box, 'X' for
            a obstacle box, 'T' for an target box, 'I' for a infected box and 'C' for the
            initial box.

        Raises
        ------
        ValueError
            Raised if there is more than one character on the grid, if there
            is an unknown type of box on the grid or if the grid is clean.

        Returns
        -------
        None

        """
        # Construction of a list of lines of the grid based on each line of
        # the file except the empty lines, especially the last one
        grid_lines = [line for line in grid.split("\n") if line != ""]

        # Save the maximum latitude and longitude of the grid as attributes
        # to be able to access them easily if a rebuild of the graph is needed
        self._max_lat = len(grid_lines)
        self._max_long = len(grid_lines[0])

        for lat in range(self._max_lat):
            for long in range(self._max_long):
                if grid_lines[lat][long] == ".":
                    self.nodes[long, lat] = Node(lat, long, "clean")
                elif grid_lines[lat][long] == "X":
                    self.nodes[long, lat] = Node(lat, long, "obstacle")
                elif grid_lines[lat][long] == "T":
                    self.nodes[long, lat] = Node(lat, long, "target")
                    self.end_cases[0].append(self.nodes[long, lat])
                elif grid_lines[lat][long] == "I":
                    self.nodes[long, lat] = Node(lat, long, "infected")
                elif grid_lines[lat][long] == "C":
                    if self.character_case is not None:
                        raise ValueError(
                            "Invalid grid : There is more than "
                            "one character on the grid"
                        )
                    # The initial character box is considered as clean
                    self.nodes[long, lat] = Node(lat, long, "clean")
                    self.character_case = self.nodes[long, lat]
                else:
                    raise ValueError(
                        "Invalid grid : There is an unknown type" " of box on the grid"
                    )

                if long > 0:
                    self.nodes[long, lat].neighbors[self.nodes[long - 1, lat]] = "L"
                    self.nodes[long - 1, lat].neighbors[self.nodes[long, lat]] = "R"
                if lat > 0:
                    self.nodes[long, lat].neighbors[self.nodes[long, lat - 1]] = "U"
                    self.nodes[long, lat - 1].neighbors[self.nodes[long, lat]] = "D"

    def convert_to_grid(
        self, known: List[Node] = None, traveled: List[Node] = None
    ) -> str:
        """
        Convert the graph to a printable grid.

        This printable grid is a string where each line represents a line of
        the grid and each character represents a box. The possible characters
        are '.' for an clean box, 'X' for a obstacle box, 'T' for an target box, 'I'
        for a infected box and 'C' for the initial box.
        If a traveled list is getted, two characters represent each case. The
        first represents the box state, similarly, and the second represents
        treatement state. 'O' for the boxes which are in the current path, '°'
        for the boxes which have been traveled but which aren't in the current
        path, '.' for the boxes which are known but not yet traveled and '-'
        for the boxes which are unknown.

        >>> graph = Graph("C.X.T")
        >>> print(graph.convert_to_grid())
        C.X.T

        Parameters
        ----------
        known : List[Node], optional
            List of known but not traveled boxes.
            The default is None.
        traveled : List[Node], optional
            List of traveled boxes.
            The default is None and disabled the display of the treatement
            state.

        Returns
        -------
        str
            Printable grid.

        """
        if traveled is not None:
            chosen = []
            node = self.character_case
            while node.parent is not None:
                chosen.append(node)
                node = node.parent
            chosen.append(node)

        grid = []

        for lat in range(self._max_lat):
            grid.append([])
            for long in range(self._max_long):
                if self.nodes[long, lat] == self.character_case:
                    grid[-1].append("C")
                elif self.nodes[long, lat].state[self._step] == "clean":
                    grid[-1].append(".")
                elif self.nodes[long, lat].state[self._step] == "obstacle":
                    grid[-1].append("X")
                elif self.nodes[long, lat].state[self._step] == "target":
                    grid[-1].append("T")
                elif self.nodes[long, lat].state[self._step] == "infected":
                    grid[-1].append("I")

                if traveled is not None:
                    treatment_symbol(self.nodes[long, lat], grid, known, traveled, chosen)

        return "\n".join(["".join(line) for line in grid])

    def show(
        self,
        known: List[Node] = None,
        traveled: List[Node] = None,
        call: List[int] = [0],
    ) -> None:
        """
        Show the grid in the console.

        The grid showed is a string where each line represents a line of
        the grid and each character represents a box. The possible characters
        are '.' for an clean box, 'X' for a obstacle box, 'T' for an target box, 'I'
        for a infected box and 'C' for the initial box.
        If a traveled list is getted, two characters represent each case. The
        first represents the box state, similarly, and the second represents
        treatement state. 'O' for the boxes which are in the current path, '°'
        for the boxes which have been traveled but which aren't in the current
        path, '.' for the boxes which are known but not yet traveled and '-'
        for the boxes which are unknown.

        >>> graph = Graph("C.X.T")
        >>> graph.show()
        Iteration 0 | Step 0
         C.X.T

        Parameters
        ----------
        known : List[Node], optional
            List of known but not traveled boxes.
            The default is None.
        traveled : List[Node], optional
            List of traveled boxes.
            The default is None and disabled the display of the treatement
            state.
        call : List[int], optional
            Dynamic number of call of this method in this program.
            Based on mutable caracteristic of list in parameter, it enables to
            keep and display the number of call between each call of this
            method whithout cluttering the interface if the show method is
            unused.
            It shouldn't be modified by the user.
            The default is [0].

        Returns
        -------
        None

        """
        print(
            f"Iteration {call[-1]} | Step {self._step}\n",
            self.convert_to_grid(known=known, traveled=traveled),
        )
        call[-1] += 1

    def propagate(self) -> None:
        """
        Propagates the infected state on the neighboring boxes.

        >>> graph = Graph("C.X.T")
        >>> graph.propagate()
        >>> print(graph.convert_to_grid())
        C.X.T

        >>> graph = Graph("C.XFE")
        >>> graph.propagate()
        >>> graph._step = 1
        >>> print(graph.convert_to_grid())
        C.FFF

        Returns
        -------
        None

        """
        for node in self.nodes.values():
            node.propagate(self._step)

    def end_step(self) -> None:
        """
        End the current step and go to the next one.

        It propagates the infected state on the neighboring boxes and remove the
        target boxes which have a infected state.

        Returns
        -------
        None

        """
        self.propagate()
        # The complexity in time is prefered to the complexity in space to
        # remove target boxes which have a infected state
        self.end_cases[self._step + 1] = [
            node
            for node in self.end_cases[self._step]
            if node.state[self._step] != "infected"
        ]

        self._step += 1
        if self._step > self._max_step:
            self._max_step += 1

    def manhattan(self, node: Node) -> int:
        """
        Return the manhattan distance between a node and the target boxes.

        >>> graph = Graph("C.X.T")
        >>> print(graph.manhattan(graph.character_case))
        4

        Parameters
        ----------
        node : Node
            Node from which the distance will be calculated.

        Returns
        -------
        int
            Manhattan distance between the node in argument and the target boxes.

        """
        return min(
            [
                abs(node.lat - end_case.lat) + abs(node.long - end_case.long)
                for end_case in self.end_cases[self._step]
            ]
        )

    def a_star(self, type_heuristic: str = "manhattan",
               debug: bool = False) -> bool:
        """
        Find a path from the initial box to an target box using the A* algorithm.

        It's possible to choose the type of heuristic used to estimate the
        cost to reach the target box from a box, especially to get the shortest
        path whith a zero cost heuristic which transform the A* algorithm in
        the Dijkstra algorithm.

        >>> graph = Graph("C.X.T")
        >>> graph.a_star()
        False

        Parameters
        ----------
        type_heuristic : str, optional
            Type of heuristic used to estimate the cost to reach the target box
            from a box. Possible values are "manhattan" and "dijkstra" (zero
            cost heuristic).
            The default is "manhattan".
        debug : bool, optional
            Enable the debug mode, an interactive mode which shows step-by-step
            the grid at each iteration of the algorithm whith the states of
            the boxes, the treatement state and the path found currently.
            The default is False.

        Returns
        -------
        bool
            True if a path is found, else False.

        """
        if type_heuristic == "manhattan":
            heuristic = self.manhattan
        elif type_heuristic == "dijkstra":
            heuristic = lambda x: 0

        closed_list = deque()
        # Initialization of the open list as a binary heap to be able to get
        # the box with the lowest total cost in O(1) time complexity especially
        open_list = []
        heapq.heappush(open_list, self.character_case)

        while open_list:
            self.character_case = heapq.heappop(open_list)
            self._step = self.character_case.step

            if self.end_cases[self._step]:
                closed_list.append(self.character_case)

                if debug:
                    self.show(known=open_list, traveled=list(closed_list))
                    input("Press any key to continue...")

                # If the character box is an target box, the path is found
                if self.character_case in self.end_cases[self._step]:
                    print(itinary(self.character_case))
                    return True

                for neighbor in self.character_case.valid_successors(self._step):
                    if neighbor not in closed_list and (
                        neighbor not in open_list
                        or neighbor.cost < self.character_case.cost
                    ):
                        neighbor.cost = self.character_case.cost + 1
                        neighbor.total_cost = neighbor.cost + heuristic(neighbor)
                        neighbor.parent = self.character_case
                        neighbor.step = self._step + 1
                        heapq.heappush(open_list, neighbor)

                # End of the current step
                self.end_step()

        return False

def itinary(node: Node) -> str:
    """
    Return the path found from the initial box to a box getted as argument.

    The path is a string where each character represents a direction to
    follow to reach the box from the initial box. The possible characters
    are 'U', 'D', 'R' and 'L' for Up, Down, Right and Left.

    >>> graph = Graph("C...T")
    >>> graph.a_star()
    RRRR
    True
    >>> itinary(graph.character_case)
    'RRRR'

    Parameters
    ----------
    node : Node
        Box from which the path will be calculated.

    Returns
    -------
    str
        Path found from the initial box to the box getted as argument.

    """
    path = []
    while node.parent is not None:
        path.append(node.parent.neighbors[node])
        node = node.parent
    return "".join(path[::-1])

def treatment_symbol(node: Node, grid: List[List[str]], known: List[Node],
                     traveled: List[Node], chosen: List[Node]) -> None:
    """
    Add a symbol representing the treatement state of a box to the grid.

    Parameters
    ----------
    node : Node
        Box for which the symbol will be added to the grid.
    grid : List[List[str]]
        Grid where the symbol will be added.
    known : List[Node]
        List of known but not traveled boxes.
    traveled : List[Node]
        List of traveled boxes.
    chosen : List[Node]
        List of boxes which are in the current path.

    Returns
    -------
    None

    """
    if node in chosen:
        grid[-1].append("O")
    elif node in traveled:
        grid[-1].append("°")
    elif known is not None and node in known:
        grid[-1].append(".")
    else:
        grid[-1].append("-")
