from pathlib import Path


def get_distance_to_next(data: str, target: str, start: int):
    start = start % len(data)

    count: int = 1
    while data[start] != target:
        start += 1
        if start == len(data):
            start = 0

        count += 1

    return count


def part1(data: str, instructions: str):
    result: int = 0
    current_dist: int = 0

    for instruction in instructions:
        dist_to: int = get_distance_to_next(data, instruction, current_dist + 1)
        current_dist = (current_dist + dist_to) % len(data)
        result += dist_to

    return result


def part2(data: str, instructions: str) -> int:
    color_count: list[int] = [0] * 26
    for instruction in instructions:
        color_count[ord(instruction) - ord("a")] += 1

    result: int = 0
    current_dist: int = 0
    n: int = len(instructions)
    waypoint_colors: str = "roygbv"

    for _ in range(n):
        color: int = 0
        max_distance: int = 0

        for c in waypoint_colors:
            color_idx: int = ord(c) - ord("a")

            if color_count[color_idx] > 0:
                dis: int = get_distance_to_next(data, c, current_dist + 1)

                if dis > max_distance:
                    max_distance = dis
                    color = color_idx

        color_count[color] -= 1
        current_dist = (current_dist + max_distance) % len(data)
        result += max_distance

    return result


def main() -> None:
    print("--- Day 2: Fulminating Farmland ---")

    file_path: str = "input data\\day2.txt"

    path: Path = Path(file_path)
    if not path.exists():
        return None

    data: str = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

    with path.open(mode="r", encoding="utf-8") as file:
        instruction = file.readline().strip()
        print(f"part 1 answer = {part1(data, instruction)}")
        print(f"part 2 answer = {part2(data, instruction)}")


if __name__ == "__main__":
    main()
