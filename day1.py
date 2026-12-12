from pathlib import Path
from sys import maxsize


def part1(frequency: dict[int, int]) -> int:
    # get the top 3 most common values
    a_value, b_value, c_value = 0, 0, 0
    a_key, b_key, c_key = 0, 0, 0

    for key in frequency:
        value: int = frequency[key]

        if value > a_value:
            c_value = b_value
            b_value = a_value
            a_value = value

            c_key = b_key
            b_key = a_key
            a_key = key

        elif value > b_value:
            c_value = b_value
            b_value = value

            c_key = b_key
            b_key = key

        elif value > c_value:
            c_value = value

            c_key = key

    return a_key * b_key * c_key


def part2(frequency: dict[int, int]) -> int:
    # get the top 3 least common values
    a_value, b_value, c_value = maxsize, maxsize, maxsize
    a_key, b_key, c_key = 0, 0, 0

    for key in frequency:
        value: int = frequency[key]

        if value < a_value:
            c_value = b_value
            b_value = a_value
            a_value = value

            c_key = b_key
            b_key = a_key
            a_key = key

        elif value < b_value:
            c_value = b_value
            b_value = value

            c_key = b_key
            b_key = key

        elif value < c_value:
            c_value = value

            c_key = key

    return a_key * b_key * c_key


def main() -> None:
    print("--- Day 1: Dusty Shed ---")

    path: Path = Path("input data\\day1.txt")
    if not path.exists():
        return None

    frequency: dict[int, int] = {}
    with path.open(mode="r", encoding="utf-8") as file:
        for line in file.readlines():
            parse_int: int = int(line)
            frequency[parse_int] = frequency.get(parse_int, 0) + 1

    print(f"part 1 answer = {part1(frequency)}")
    print(f"part 2 answer = {part2(frequency)}")


if __name__ == "__main__":
    main()
