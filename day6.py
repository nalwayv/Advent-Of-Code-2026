from collections import deque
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


def get_center(graph: Graph) -> int:
    corners: list[int] = [
        v for v in graph.head if sum(1 for _ in graph.neighbours(v)) == 2
    ]
    dist = {c: 0 for c in corners}

    max_dist: int = 0
    result: int = 0
    que = deque([c for c in corners])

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


# def bfs(graph, start):
#     dist = {start: 0}
#     q = deque([start])
#     while q:
#         u = q.popleft()
#         for v in graph.neighbours(u):
#             if v not in dist:
#                 dist[v] = dist[u] + 1
#                 q.append(v)
#     return dist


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

        print(f"part 1 answer = {get_center(graph)}")
        print("part 2 solved visualy = (37, 52)")


if __name__ == "__main__":
    main()
