# https://adventofcode.com/2026/day/6

from collections import abc
from dataclasses import dataclass
from functools import cached_property
from typing import Self

sample = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


def solve1(input):
    """
    >>> solve1(sample)
    6
    """
    return Graph.parse(input).center


type Point = tuple[int, int]


@dataclass(kw_only=True)
class Graph:

    # Adjacency list representation of the graph
    adj: dict[int, set[int]]

    @classmethod
    def parse(cls, input: str) -> Self:
        from parse import parse

        edges = [
            (p.fixed[0], int(c))
            for s in input.splitlines()
            if (p := parse("{:d}-{:S}", s))
            for c in p.fixed[1].split(",")
        ]

        adj = {}
        for u, v in edges:
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)

        return cls(adj=adj)

    @cached_property
    def frames(self) -> list[set[int]]:
        """Partition the nodes into concentric frames from the boundary inward.

        The outermost frame contains all boundary nodes (degree < 4), and each
        subsequent frame contains the unvisited neighbors of the previous one.

        >>> Graph.parse(sample).frames
        [{1, 2, 3, 4, 5, 7, 8, 9}, {6}]
        """
        frame = {k for k, nodes in self.adj.items() if len(nodes) < 4}
        visited = set(frame)
        frames = []

        while frame:
            frames.append(frame)
            frame = {h for k in frame for h in self.adj[k] if h not in visited}
            visited.update(frame)
        return frames

    @cached_property
    def center(self) -> int:
        from more_itertools import one

        return one(self.frames[-1])

    def distance(self, p: int, q: int) -> int | None:
        """Return the shortest-path distance between p and q, or None if unreachable.

        >>> g = Graph.parse(sample)
        >>> g.distance(7, 4)
        4
        >>> g.distance(7, 7)
        0
        >>> g.distance(7, 0) is None
        True
        """
        frontier = {p}
        visited = {p}
        n = 0
        while q not in frontier and frontier:
            n += 1
            frontier = {k for f in frontier for k in self.adj[f]} - visited
            visited |= frontier
        if frontier:
            return n
        return None


def diamond(p: Point, k: int) -> set[Point]:
    """Return all grid points at Manhattan distance k from p.

    >>> sorted(diamond((0, 0), 1))
    [(-1, 0), (0, -1), (0, 1), (1, 0)]
    >>> print(render(_))
    .*.
    *O*
    .*.

    >>> sorted(diamond((1, 2), 2))
    [(-1, 2), (0, 1), (0, 3), (1, 0), (1, 4), (2, 1), (2, 3), (3, 2)]
    >>> print(render(_))
    ..*..
    .*.*.
    *...*
    .*.*.
    .O*..

    >>> diamond((1, 2), 0)
    {(1, 2)}
    >>> diamond((1, 2), -1)
    set()
    """
    if k < 0:
        return set()
    if k == 0:
        return {p}
    x, y = p
    return {
        pt
        for i in range(k)
        for pt in (
            (x + i, y + k - i),
            (x + k - i, y - i),
            (x - i, y - k + i),
            (x - k + i, y + i),
        )
    }


def square(p: Point, k: int) -> set[Point]:
    """Return all grid points at Chebyshev distance k from p.

    >>> sorted(square((0, 0), 1))
    [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    >>> print(render(_))
    ***
    *O*
    ***

    >>> sorted(square((1, 2), 2))
    [(-1, 0), (-1, 1), (-1, 2), (-1, 3), (-1, 4), (0, 0), (0, 4), (1, 0), (1, 4), (2, 0), (2, 4), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4)]
    >>> print(render(_))
    *****
    *...*
    *...*
    *...*
    *0***

    >>> square((1, 2), 0)
    {(1, 2)}
    >>> square((1, 2), -1)
    set()
    """
    if k < 0:
        return set()
    if k == 0:
        return {p}
    x, y = p
    return {
        (i, j)
        for i in range(x - k, x + k + 1)
        for j in range(y - k, y + k + 1)
        if max(abs(i - x), abs(j - y)) == k
    }


def render(points: abc.Iterable[Point]) -> str:
    """Render the given points as a grid.

    >>> print(render({(0, 0), (1, 0), (0, 1)}))
    *.
    0*

    """
    points = set(points)
    if not points:
        return ""
    min_x = min(min(x for x, y in points), 0)
    max_x = max(max(x for x, y in points), 0)
    min_y = min(min(y for x, y in points), 0)
    max_y = max(max(y for x, y in points), 0)
    lines = [
        "".join(
            (
                ("0" if (x, y) == (0, 0) else "*")
                if (x, y) in points
                else ("O" if (x, y) == (0, 0) else ".")
            )
            for x in range(min_x, max_x + 1)
        )
        for y in range(min_y, max_y + 1)
    ]
    return "\n".join(reversed(lines))


def solve2(
    input,
    coords=frozendict(
        {
            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
        }
    ),
    target=2026,
):
    """
    >>> solve2(sample, coords={1: (11, 20), 2: (10, 22), 3: (12, 20)}, target=7)
    '12,22'
    """
    from more_itertools import one

    graph = Graph.parse(input)

    # Frames give you the Chebyshev distance from the center:
    frame = {k: i for i, f in enumerate(reversed(graph.frames)) for k in f}

    # Triangulate the center using the Chebyshev distance from the given coordinates:
    center = one(set.intersection(*[square(x, frame[k]) for k, x in coords.items()]))

    # Triangulate the corners using the Manhattan distance from the given coordinates and the Chebyshev distance from the center:
    corners = {
        c: one(
            set.intersection(
                *[diamond(x, graph.distance(k, c)) for k, x in coords.items()]
            )
            & square(center, len(graph.frames) - 1)
        )
        for c, v in graph.adj.items()
        if len(v) == 2
    }

    # Triangulate the target using the Manhattan distance from the corners:
    result = one(
        set.intersection(
            *[diamond(x, graph.distance(k, target)) for k, x in corners.items()]
        )
    )
    return ",".join(map(str, result))
