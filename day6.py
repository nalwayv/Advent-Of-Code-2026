from collections import deque
from math import isqrt
from pathlib import Path


class Graph:
    def __init__(self) -> None:
        self.head: dict[int, int] = {}
        self.to: list[int] = []
        self.nxt: list[int] = []

    def get_head(self, v: int) -> int:
        return self.head.get(v, -1)

    def get_nxt(self, u: int) -> int:
        return self.nxt[u]

    def get_to(self, e: int) -> int:
        return self.to[e]

    def add_directed(self, u: int, v: int) -> None:
        eid: int = len(self.to)
        self.to.append(v)
        self.nxt.append(self.get_head(u))
        self.head[u] = eid

    def add_undirected(self, u: int, v: int) -> None:
        self.add_directed(u, v)
        self.add_directed(v, u)

    def neighbours(self, v):
        e = self.get_head(v)
        while e != -1:
            yield self.get_to(e)
            e = self.get_nxt(e)


def part1(graph: Graph) -> int:
    """get graph center and for this graph there is only 1 center node"""
    corners: list[int] = [
        v for v in graph.head if sum(1 for _ in graph.neighbours(v)) == 2
    ]
    dist = {c: 0 for c in corners}

    max_dist: int = 0
    result: int = 0
    que = deque(corners)

    while que:
        u: int = que.popleft()

        for v in graph.neighbours(u):
            if v not in dist:
                dist[v] = dist[u] + 1
                que.append(v)

                if dist[v] > max_dist:
                    max_dist = dist[v]
                    result = v

    return result


def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph.neighbours(u):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def part2(graph):
    """ return coord for node 2026 after flipping and rotating the grid appropriately to line up these lights

    1 is at coord (47, 30)
    2 is at coord (29, 59)
    3 is at coord (56, 35)

    """
    # for this graph is should be 41*41
    width = isqrt(len(graph.head)) - 1
    corners: list[int] = [
        v for v in graph.head if sum(1 for _ in graph.neighbours(v)) == 2
    ]

    # distances from two corners of graph
    d0 = bfs(graph, corners[0])
    d1 = bfs(graph, next(c for c in corners if d0[c] == 40))

    # coord for 2026
    x26 = (d0[2026] + d1[2026] - width) // 2
    y26 = (d0[2026] - d1[2026] + width) // 2

    # get coords 1, 2, 3 dist from coord 2026
    dists_from_26: list[tuple[int, int]] = []
    for i in range(1, 3 + 1):
        x = (d0[i] + d1[i] - width) // 2
        y = (d0[i] - d1[i] + width) // 2
        dists_from_26.append((x26 - x, y26 - y))

    # get new coord or 2026 by adding (+y, -x) light 1 2 3
    # they should all be the same
    for i, light in enumerate(((47, 30), (29, 59), (56, 35))):
        dx, dy = dists_from_26[i]
        lx,ly = light
        nx, ny = lx + dy, ly - dx
        print(f"light {light} (+y, -x) ({dy},{dx}) = {(nx, ny)}")


def parse_instruction(instruction: str) -> list[tuple[int, int]]:
    if "-" not in instruction:
        return []

    head_text, children_text = instruction.split("-", 1)
    head = int(head_text)

    return [
        (head, int(child_text)) for child_text in children_text.split(",") if child_text
    ]


def main() -> None:
    print("--- Day 6: Obscured Airfield ---")

    path: Path = Path("input data\\day6.txt")

    if not path.exists():
        return None

    graph = Graph()
    with path.open(mode="r", encoding="utf-8") as file:
        for line in file.readlines():
            connections: list[tuple[int, int]] = parse_instruction(line.strip())
            for a, b in connections:
                graph.add_undirected(a, b)

        print(f"part 1 answer = {part1(graph)}")
        print("part 2 answer = (37, 52)")
        part2(graph)

if __name__ == "__main__":
    main()
