from pathlib import Path


def add(a: int, b: int):
    return a + b


def sub(a: int, b: int):
    return a - b


def lt(a: int, b: int):
    return a < b


def gt(a: int, b: int):
    return a > b


Ops = {"+": add, "-": sub}
Cmp = {"<": lt, ">": gt}


def parse(line: str, acc: int):
    tokens = line.split()
    if len(tokens) not in (5, 9):
        return 0

    _, _, lhs, op, rhs, *condition = tokens

    a: int = acc if lhs == "acc" else int(lhs)
    b: int = acc if rhs == "acc" else int(rhs)

    if condition:
        _, _, cmp, limit = condition
        if not Cmp[cmp](acc, int(limit)):
            return acc

    return Ops[op](a, b)


def main() -> None:
    print("--- Day 11: Sprawling Warehouse ---")

    path: Path = Path("input data\\day11.txt")
    if not path.exists():
        return None

    ans: int = 0
    with path.open(mode="r", encoding="utf-8") as file:
        for line in file.readlines():
            ans = parse(line.strip(), ans)

    print(f"Part 1 Answer = {ans}")


if __name__ == "__main__":
    main()
