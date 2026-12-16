from pathlib import Path


def parse_at(line: str) -> tuple[str, int, int]:
    key, _, rest = line.partition(" is at ")
    x, y = rest.split(",")
    return (key, int(x), int(y))


def parse_from(line: str) -> tuple[str, int, int, str]:
    key, _, rest = line.partition(" is ")
    coords, _, origin = rest.partition(" from ")
    x, y = coords.split(",")
    return (key, int(x), int(y), origin)


def parse_between(line: str) -> tuple[str, str, str]:
    key, _, rest = line.partition(" is between ")
    first, _, second = rest.partition(" and ")
    return (key, first, second)


def parse_key(line: str) -> str:
    return line.partition(" is ")[0]


def between_coords(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    ax, ay = a
    bx, by = b
    return (bx + (ax - bx) // 2, by + (ay - by) // 2)


def add_coords(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return (a[0] + b[0], a[1] + b[1])


def solve_part1(
    coords: dict[str, tuple[int, int]], instructions: dict[str, str], current: str
) -> None:
    if current in coords:
        return

    line = instructions.get(current)
    if line is None:
        return

    if "is at" in line:
        key, x, y = parse_at(line)
        coords[key] = (x, y)
        return

    if "is between" in line:
        key, first, second = parse_between(line)

        solve_part1(coords, instructions, first)
        solve_part1(coords, instructions, second)

        coords[key] = between_coords(coords[first], coords[second])
        return

    if "from" in line:
        key, x, y, origin = parse_from(line)

        solve_part1(coords, instructions, origin)

        coords[key] = add_coords(coords[origin], (x, y))


def main() -> None:
    print("--- Day 7: Lava Flows ---")

    path: Path = Path("input data\\day7.txt")
    if not path.exists():
        return None

    with path.open(mode="r", encoding="utf-8") as file:
        instructions: dict[str, str] = {}

        for line in file.readlines():
            ln = line.strip().lower()
            key = parse_key(ln)
            instructions[key] = ln

        coords: dict[str, tuple[int, int]] = {}
        solve_part1(coords, instructions, "shovel")
        print(f"part 1 answer = {coords.get('shovel')}")


if __name__ == "__main__":
    main()
