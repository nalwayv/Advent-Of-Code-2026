from pathlib import Path


def count_squares(grid: list[str]) -> int:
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

            if (r0, c1) in points and (r1, c0) in points:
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

        count_squares(grid)


if __name__ == "__main__":
    main()
