from collections import deque
from pathlib import Path


class Graph:
    def __init__(self) -> None:
        self.head: dict[int, int] = {}
        self.to: list[int] = []
        self.nxt: list[int] = []
        self.n: int = 0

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

        self.n = max(self.n, u, v)

    def add_undirected(self, u: int, v: int) -> None:
        self.add_directed(u, v)
        self.add_directed(v, u)

    def get_corners(self) -> list[int]:
        deg: list[int] = [0] * (self.n + 1)
        for u in range(1, self.n + 1):
            e: int = self.get_head(u)
            while e != -1:
                deg[u] += 1
                e = self.get_nxt(e)

        return [x for x in range(1, self.n + 1) if deg[x] == 2]

    def get_center(self):
        dist = [-1] * (self.n + 1)
        corners: list[int] = self.get_corners()
        for c in corners:
            dist[c] = 0

        max_dist: int = 0
        que = deque([c for c in corners])

        while que:
            u = que.popleft()
            e = self.get_head(u)
            while e != -1:
                v = self.get_to(e)
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    max_dist = max(max_dist, dist[v])
                    que.append(v)
                e = self.get_nxt(e)

        for i in range(1, self.n + 1):
            if dist[i] == max_dist:
                return i

        return -1


def parse_instruction(instruction: str) -> list[tuple[int, int]]:
    if "-" not in instruction:
        return []

    head_text, children_text = instruction.split("-", 1)
    head = int(head_text)

    return [(head, int(child_text)) for child_text in children_text.split(",") if child_text]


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

        print("ans", graph.get_center())


if __name__ == "__main__":
    main()
