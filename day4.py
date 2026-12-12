from pathlib import Path


# get first accorance of a ch at offet
# then any other character at that offset after has to equal first if its not ?
# abca?c?bc
# a  a  a
#  b  b  b
#   c  c  c
def is_valid_length(s: str, ln: int) -> bool:
    n: int = len(s)
    for offset in range(ln):
        first: str | None = None
        for step in range(offset, n, ln):
            # Skip "?" as it is treated as a wildcard character
            if s[step] == "?":
                continue

            if first is None:
                first = s[step]
            elif s[step] != first:
                return False
    return True


def min_length(s: str) -> int:
    for ln in range(1, len(s) + 1):
        if is_valid_length(s, ln):
            return ln
    return 0


def main() -> None:
    print("--- Day 4: Perilous Pier ---")

    path: Path = Path("input data\\day4.txt")
    if not path.exists():
        return None

    ans1: int = 0
    ans2: int = 0
    with path.open(mode="r", encoding="utf-8") as file:
        combine: list[str] = []
        for _, line in enumerate(file.readlines()):
            combine.append(line.strip())
            ans1 += min_length(line.strip())

        ans2 = min_length("".join(combine))

    print("part 1 answer =", ans1)
    print("part 2 answer =", ans2)


if __name__ == "__main__":
    main()
