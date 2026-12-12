from pathlib import Path


def count_squares1(grid: list[str]) -> int:
    points = {
        (row, col)
        for row, line in enumerate(grid)
        for col, cell in enumerate(line)
        if cell == "#"
    }

    count: int = 0

    for p0 in points:
        for p1 in points:
            r0, c0 = p0
            r1, c1 = p1

            if r1 <= r0 and c1 <= c0:
                continue

            if r1 - r0 != c1 - c0:
                continue

            p1 = (r0, c1)
            p2 = (r1, c0)
            if p1 in points and p2 in points:
                count += 1

    return count


def count_squares2(grid: list[str]) -> int:
    points = {
        (row, col)
        for row, line in enumerate(grid)
        for col, cell in enumerate(line)
        if cell == "#"
    }

    seen = set()
    count = 0
    for p0 in points:
        for p1 in points:
            r0, c0 = p0
            r1, c1 = p1

            if r1 <= r0:
                continue

            drow = abs(r1 - r0)  # y
            dcol = abs(c1 - c0)  # x
            if drow == 0 or dcol == 0:
                continue

            a = p0
            b = (a[0] + drow, a[1] + dcol)
            c = (a[0] + dcol, a[1] - drow)
            d = (c[0] + drow, c[1] + dcol)
            if b in points and c in points and d in points:
                pts = (b, c, d)
                if pts in seen:
                    continue
                seen.add(pts)
                count += 1

    return count


def main() -> None:
    print("--- Day 3: Foggy Forest ---")

    path: Path = Path("input data\\day3.txt")
    if not path.exists():
        return None

    with path.open(mode="r", encoding="utf-8") as file:
        grid: list[str] = []
        for line in file.readlines():
            grid.append(line.strip())

        p1 = count_squares1(grid)
        p2 = count_squares2(grid)
        print("part 1 answer = ", p1)
        print("part 2 answer = ", p1 + p2)

    # g2 = [
    #     "#######",
    #     "#######",
    #     "#######",
    #     "#######",
    #     "#######",
    #     "#######",
    #     "#######",
    # ]
    # print(count_squares(g2))
    # print(count_squares(g2) + count_squares2(g2))


if __name__ == "__main__":
    main()
