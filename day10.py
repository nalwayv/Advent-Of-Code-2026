import heapq
from sys import maxsize

Cell = tuple[int, int]
State = tuple[Cell, ...]


def solve1(grid: list[str]):
    rows: int = len(grid)
    cols: int = len(grid[0])

    def robots():
        result = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "@":
                    result.append((r, c))
        return result

    def shelters():
        result = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "S":
                    result.append((r, c))
        return result

    def heuristic(a: tuple[int, int], b: tuple[int, int]):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    # astar
    def search(start: tuple[int, int], goal: tuple[int, int]):
        pq = [(0, start)]
        g_values = {start: 0}

        while pq:
            val, curr_cell = heapq.heappop(pq)

            if curr_cell == goal:
                return val

            cx, cy = curr_cell
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nx, ny = cx + dx, cy + dy

                if not (0 <= nx < rows and 0 <= ny < cols):
                    continue

                if grid[nx][ny] == "#":
                    continue

                if (nx, ny) in g_values:
                    continue

                g = g_values[curr_cell] + 1
                h = heuristic(goal, (nx, ny))
                f = g + h

                heapq.heappush(pq, (f, (nx, ny)))
                g_values[(nx, ny)] = g

        return 0

    ans: int = 0
    for r, s in zip(robots(), shelters()):
        ans += search(r, s)
    return ans


def solve2(grid: list[str]):
    cells = {(r, c): ch for r, row in enumerate(grid) for c, ch in enumerate(row)}
    open_cells = {pos for pos, ch in cells.items() if ch != "#"}

    def find(target):
        return tuple(p for p, c in cells.items() if c == target)

    def move(cell, dx, dy):
        nxt = (cell[0] + dx, cell[1] + dy)
        # if can move else stay the same
        return nxt if nxt in open_cells else cell

    def heuristic(a: State, b: State):
        return max(abs(ax - bx) + abs(ay - by) for (ax, ay), (bx, by) in zip(a, b))

    def search(start: State, goal: State):
        # state current pos of each robot
        pq = [(0, start)]
        g_values = {start: 0}

        while pq:
            f, curr = heapq.heappop(pq)
            if curr == goal:
                return f

            g = g_values[curr] + 1
            for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
                nxt = tuple(move(cell, dx, dy) for cell in curr)
                if g < g_values.get(nxt, maxsize):
                    g_values[nxt] = g
                    heapq.heappush(pq, (g + heuristic(nxt, goal), nxt))
        return 0

    return search(find("@"), find("S"))


def main() -> None:
    print("--- Day 10: Icy Expanse ---")

    grid: list[str] = [
        "###################",
        "#@#...#@....#@....#",
        "#.#.#.#.###.#.#####",
        "#...#.#.#.#.#.#...#",
        "#.#####.#.#.#.#.#.#",
        "#....S#...#S#...#S#",
        "###################",
    ]

    print(f"Part 1 answer = {solve1(grid)}")
    print(f"Part 2 answer = {solve2(grid)}")


if __name__ == "__main__":
    main()
