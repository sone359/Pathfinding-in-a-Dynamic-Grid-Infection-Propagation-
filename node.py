from typing import List, Dict


class Node:
    """
    An object of Node class represents a box in a grid represented as a graph.

    Attributes
    ----------
    lat : int
        Latitude of the box associated
    long : int
        Longitude of the box associated
    state : List[str]
        List of the states associated with this box for each step
    neighbors : Dict['Node', str]
        Set of neighboring box as a dict {direction:node}
    cost : int
        Cost to reach this box from the initial box
    total_cost : int
        Total cost estimated to reach this box from the
        initial box and to reach the target box from this box
    step : int
        Step associated with the state of this box
    parent : 'Node'
        Box from which this box is reached in the path found

    Methods
    -------
    __init__(lat: int, long: int, initial_state: str) -> None
        Initialize a Node object with arguments getted.
    __lt__(other: 'Node') -> bool
        Verify if this node is less than another node getted in parameter.
    __gt__(other: 'Node') -> bool
        Verify if this node is greater than another node getted in parameter.
    __le__(other: 'Node') -> bool
        Verify if this node is less than another node getted or equal.
    __ge__(other: 'Node') -> bool
        Verify if this node is greater than another node getted or equal.
    append_state(state: str, step: int) -> None
        Modify a known state or add the next state.
    propagate(step: int) -> None
        Propagates the infected state on the neighboring boxes.
    valid_successors(step: int) -> List['Node']
        Return the list of valid successors of the current node.
    """
    def __init__(self, lat: int, long: int, initial_state: str) -> None:
        """
        Initialize a Node object with arguments getted.

        Parameters
        ----------
        lat : int
            Latitude of the node. It should be a positive integer because
            each node represents a box.
        long : int
            Longitude of the node. It should be a positive integer because
            each node represents a box.
        initial_state : str
            State of the node a the step 0. Possible values are 'clean',
            'obstacle', 'target' and 'infected'.

        Raises
        ------
        ValueError
            Raised if the lat or long arguments are not positive, if
            initial_state parameter is not among 'clean', 'obstacle', 'target'
            and 'infected' or if one of the neighbors parameter's keys is not
            among 'U', 'D', 'R' and 'L'.

        Returns
        -------
        None

        """
        # Verification of the consistency of the values getted as arguments
        if lat < 0:
            raise ValueError("The lat parameter should be a positive" " integer")
        if long < 0:
            raise ValueError("The long parameter should be a positive" " integer")
        if initial_state not in ("clean", "obstacle", "target", "infected"):
            raise ValueError(
                "The initial_state parameter should be a string"
                "among 'clean', 'obstacle', 'target' and 'infected'"
            )

        # General attributes which should be static after the initialization
        # moment
        self._lat = lat
        self._long = long
        self._state = [initial_state]
        self.neighbors = {}
        # Attributes which will be modified during the search of the path
        self.cost = 0
        self.total_cost = 0
        self.step = 0
        self.parent = None

    def __lt__(self, other: "Node") -> bool:
        """
        Verify if this node is less than another node getted in parameter.

        The comparison is based on the total cost of each node, so the cost to
        reach the boxes from the initial box and the estimated cost to reach
        the target box from the boxes.

        This method is redefined to do enable the comparison between two Node
        objects, especially by heapq.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1 < node2
        False

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1.total_cost = 0
        >>> node2.total_cost = 1
        >>> node1 < node2
        True

        Parameters
        ----------
        other : 'Node'
            Node to compare.

        Returns
        -------
        bool
            True if the total cost associated with this node is less,
            else False.

        """
        return self.total_cost < other.total_cost

    def __gt__(self, other: "Node") -> bool:
        """
        Verify if this node is greater than another node getted in parameter.

        The comparison is based on the total cost of each node, so the cost to
        reach the boxes from the initial box and the estimated cost to reach
        the target box from the boxes.

        This method is redefined to do enable the comparison between two Node
        objects, especially by heapq.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1 > node2
        False

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1.total_cost = 1
        >>> node2.total_cost = 0
        >>> node1 > node2
        True

        Parameters
        ----------
        other : 'Node'
            Node to compare.

        Returns
        -------
        bool
            True if the total cost associated with this node is greater,
            else False.

        """
        return self.total_cost > other.total_cost

    def __le__(self, other: "Node") -> bool:
        """
        Verify if this node is less than another node getted or equal.

        The comparison is based on the total cost of each node, so the cost to
        reach the boxes from the initial box and the estimated cost to reach
        the target box from the boxes.

        This method is redefined to do enable the comparison between two Node
        objects, especially by heapq.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1 <= node2
        True

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1.total_cost = 1
        >>> node2.total_cost = 0
        >>> node1 <= node2
        False

        Parameters
        ----------
        other : 'Node'
            Node to compare.

        Returns
        -------
        bool
            True if the total cost associated with this node is less or
            equal, else False.

        """
        return self.total_cost <= other.total_cost

    def __ge__(self, other: "Node") -> bool:
        """
        Verify if this node is greater than another node getted or equal.

        The comparison is based on the total cost of each node, so the cost to
        reach the boxes from the initial box and the estimated cost to reach
        the target box from the boxes.

        This method is redefined to do enable the comparison between two Node
        objects, especially by heapq.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1 >= node2
        True

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 0, 'clean')
        >>> node1.total_cost = 1
        >>> node2.total_cost = 0
        >>> node1 >= node2
        True

        Parameters
        ----------
        other : 'Node'
            Node to compare.

        Returns
        -------
        bool
            True if the total cost associated with this node is greater or
            equal, else False.

        """
        return self.total_cost >= other.total_cost

    def append_state(self, state: str, step: int) -> None:
        """
        Modify a known state or add the next state.

        >>> node = Node(0, 0, 'clean')
        >>> node.append_state('infected', 0)
        >>> node.state
        ['infected']

        >>> node = Node(0, 0, 'clean')
        >>> node.append_state('infected', 0)
        >>> node.append_state('infected', 1)
        >>> node.state
        ['infected', 'infected']

        >>> node = Node(0, 0, 'clean')
        >>> node.append_state('infected', 5)
        Traceback (most recent call last):
        ...
        ValueError: You are trying to append a state in a future step, here 5, when you should only modify an existing state or append the next state.

        Parameters
        ----------
        state : str
            State of the node a the step in argument. Possible values are
            'clean', 'obstacle', 'target' and 'infected'.
        step : int
            Positive integer representing the step whose the state will change.

        Raises
        ------
        ValueError
            Raised if the state argument is not among 'clean', 'obstacle', 'target'
            and 'infected' or if step isn't between 0 and the lenght of the state
            attribute of the current node, so the maximum step known + 1.

        Returns
        -------
        None

        """
        # Verification of the consistency of the values getted as arguments
        if step < 0:
            raise ValueError("The step parameter should be a positive" " integer")
        if len(self.state) < step:
            raise ValueError(
                "You are trying to append a state in a future "
                f"step, here {step}, when you should only modify"
                " an existing state or append the next state."
            )
        if state not in ("clean", "obstacle", "target", "infected"):
            raise ValueError(
                "The state parameter should be a string among"
                "'clean', 'obstacle', 'target' and 'infected'"
            )

        if len(self.state) == step:
            self.state.append(state)
        else:
            self.state[step] = state

    def propagate(self, step: int) -> None:
        """
        Propagates the infected state on the neighboring boxes.

        If the box's state associated with the step in argument, propagates
        the infected state for the next step on the neighboring boxes.

        >>> node1 = Node(0, 0, 'infected')
        >>> node2 = Node(0, 1, 'clean')
        >>> node1.neighbors = {node2: 'R'}
        >>> node1.propagate(0)
        >>> node2.state
        ['clean', 'infected']

        Parameters
        ----------
        step : int
            Step from which infected will be propagated.

        Raises
        ------
        ValueError
            Raised if step isn't between 0 and the lenght of the state
            attribute of the current node strictly, so the maximum step known.

        Returns
        -------
        None

        """
        # Verification of the consistency of the value getted as argument
        if step < 0:
            raise ValueError("The step parameter should be a positive" " integer")
        if len(self.state) <= step:
            raise ValueError(
                "You are trying to propagate a state from a non-"
                f"existing step, here {step}."
            )

        if self.state[step] == "infected":
            for neighbor in self.neighbors:
                # It's condidered that each type of box can be burn, even
                # target boxes
                neighbor.append_state("infected", step + 1)
        if len(self.state) <= step + 1:
            self.append_state(self.state[step], step + 1)

    def valid_successors(self, step: int) -> List["Node"]:
        """
        Return the list of valid successors of the current node.

        It returns the list of nodes which are connected to the current node
        and which are not boxes with a infected or a obstacle state.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 1, 'obstacle')
        >>> node3 = Node(1, 0, 'infected')
        >>> node4 = Node(1, 1, 'clean')
        >>> node1.neighbors = {node2: 'R', node3: 'D', node4: 'L'}
        >>> [(node.long, node.lat) for node in node1.valid_successors(0)]
        [(1, 1)]

        Returns
        -------
        List['Node']
            List of valid successors of the current node.

        """
        return [
            node
            for node in self.neighbors
            if node.state[step] != "obstacle" and node.state[step] != "infected"
        ]

    # Getters and setters of the attributes

    @property
    def lat(self) -> int:
        """
        Getter of lat attribute.

        It return the value associated with the lat attribute of this node.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node = Node(0, 0, 'clean')
        >>> node.lat
        0

        Returns
        -------
        int
            Latitude of the node.

        """
        return self._lat

    @property
    def long(self) -> int:
        """
        Getter of long attribute.

        It return the value associated with the long attribute of this node.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        Returns
        -------
        int
            Longitude of the node.

        """
        return self._long

    @property
    def state(self) -> List[str]:
        """
        Getter of state attribute.

        It return the value associated with the state attribute of this node
        as a list of strings which are associated with the box's state for
        each step already tested.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node = Node(0, 0, 'clean')
        >>> node.state
        ['clean']

        Returns
        -------
        List[str]
            List of state for each step already tested.

        """
        return self._state

    @property
    def neighbors(self) -> Dict["Node", str]:
        """
        Getter of neighbors attribute.

        It return the value associated with the neighbors attribute of this
        node as a dict where each neighbors is associated with its
        direction ('U', 'D', 'R' or 'L' for Up, Down, Right or Left).

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 1, 'clean')
        >>> node1.neighbors = {node2: 'R'}
        >>> {(node.long, node.lat):dir for node, dir in node1.neighbors.items()}
        {(1, 0): 'R'}

        Returns
        -------
        Dict['Node', str]
            Set of nodes which are connected to the current node.

        """
        return self._neighbors

    @neighbors.setter
    def neighbors(self, neighbors_dict: Dict["Node", str]) -> None:
        """
        Setter of neighbors attribute.

        It gets a dict with each neighbors of this node associated with their
        direction ('U', 'D', 'R' or 'L' for Up, Down, Right or Left) and
        replaces the current value.

        A setter is prefered compared to a direct attribution of value to
        can add verification or change the structure without any modification
        of interface in the future.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 1, 'clean')
        >>> node1.neighbors = {node2: 'R'}
        >>> node1.neighbors
        {node2: 'R'}

        Parameters
        ----------
        neighbors_dict : Dict['Node', str]
            Set of nodes which are connected to the current node.

        Raises
        ------
        ValueError
            Raised if one of the neighbors parameter's keys is not among 'U',
            'D', 'R' and 'L'.

        Returns
        -------
        None

        """
        # Verification of the consistency of the value getted as argument
        for value in neighbors_dict.values():
            if value not in ("U", "D", "R", "L"):
                raise ValueError(
                    "The neighbors_dict parameter's values should be "
                    "strings among 'U', 'D', 'R' and 'L'"
                )

        self._neighbors = neighbors_dict

    @property
    def cost(self) -> int:
        """
        Getter of cost attribute.

        It return the value associated with the cost attribute of this node,
        so the cost to reach this box from the initial box.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node = Node(0, 0, 'clean')
        >>> node.cost
        0

        Returns
        -------
        int
            Cost to reach this box from the initial box.

        """
        return self._cost

    @cost.setter
    def cost(self, cost: int) -> None:
        """
        Setter of cost attribute.

        It gets a positive integer and replaces the current value.

        A setter is prefered compared to a direct attribution of value to
        can add verification or change the structure without any modification
        of interface in the future.

        >>> node = Node(0, 0, 'clean')
        >>> node.cost = 1
        >>> node.cost
        1

        Parameters
        ----------
        cost : int
            Cost to reach this box from the initial box.

        Raises
        ------
        ValueError
            Raised if the cost parameter is not a positive integer.

        Returns
        -------
        None

        """
        # Verification of the consistency of the value getted as argument
        if cost < 0:
            raise ValueError("The cost parameter should be a positive" " integer")

        self._cost = cost

    @property
    def total_cost(self) -> int:
        """
        Getter of total_cost attribute.

        It return the value associated with the total_cost attribute of this
        node, so the total cost estimated to reach this box from the initial
        box and to reach the target box from this box.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node = Node(0, 0, 'clean')
        >>> node.total_cost
        0

        Returns
        -------
        int
            Total cost estimated to reach this box from the initial box and
            to reach the target box from this box.

        """
        return self._total_cost

    @total_cost.setter
    def total_cost(self, total_cost: int) -> None:
        """
        Setter of total_cost attribute.

        It gets a positive integer and replaces the current value.

        A setter is prefered compared to a direct attribution of value to
        can add verification or change the structure without any modification
        of interface in the future.

        >>> node = Node(0, 0, 'clean')
        >>> node.total_cost = 1
        >>> node.total_cost
        1

        Parameters
        ----------
        total_cost : int
            Total cost estimated to reach this box from the initial box and
            to reach the target box from this box.

        Raises
        ------
        ValueError
            Raised if the total_cost parameter is not a positive integer.

        Returns
        -------
        None

        """
        # Verification of the consistency of the value getted as argument
        if total_cost < 0:
            raise ValueError("The total_cost parameter should be a positive" " integer")

        self._total_cost = total_cost

    @property
    def step(self) -> int:
        """
        Getter of step attribute.

        It return the value associated with the step attribute of this node,
        so the step associated with the state of this box.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node = Node(0, 0, 'clean')
        >>> node.step
        0

        Returns
        -------
        int
            Step associated with the state of this box.

        """
        return self._step

    @step.setter
    def step(self, step: int) -> None:
        """
        Setter of step attribute.

        It gets a positive integer and replaces the current value.

        A setter is prefered compared to a direct attribution of value to
        can add verification or change the structure without any modification
        of interface in the future.

        >>> node = Node(0, 0, 'clean')
        >>> node.step = 1
        >>> node.step
        1

        Parameters
        ----------
        step : int
            Step associated with the state of this box.

        Raises
        ------
        ValueError
            Raised if the step parameter is not a positive integer.

        Returns
        -------
        None

        """
        # Verification of the consistency of the value getted as argument
        if step < 0:
            raise ValueError("The step parameter should be a positive" " integer")

        self._step = step

    @property
    def parent(self) -> "Node":
        """
        Getter of parent attribute.

        It return the value associated with the parent attribute of this node,
        so the node from which this node is reached in the path found.

        A getter is prefered compared to a direct access of the value to can
        change the structure without any modification of interface in the
        future.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 1, 'clean')
        >>> node1.parent = node2
        >>> (node1.parent.long, node1.parent.lat)
        (1, 0)

        Returns
        -------
        'Node'
            Parent of the current node.

        """
        return self._parent

    @parent.setter
    def parent(self, parent: "Node") -> None:
        """
        Setter of parent attribute.

        It gets a Node object and replaces the current value which represents
        the node from which this node is reached in the path found.

        A setter is prefered compared to a direct attribution of value to
        can add verification or change the structure without any modification
        of interface in the future.

        >>> node1 = Node(0, 0, 'clean')
        >>> node2 = Node(0, 1, 'clean')
        >>> node1.parent = node2
        >>> node1.parent
        node2

        Parameters
        ----------
        parent : 'Node'
            Parent of the current node.

        Returns
        -------
        None

        """
        self._parent = parent
