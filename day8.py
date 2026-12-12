from math import isqrt


def get_word1(seed: str, start: int, length: int):
    chrs: list[str] = list(seed)
    i: int = 0
    offset: int = 1
    while len(chrs) < start + length:
        chrs.extend(chrs[i : i + offset][::-1])
        i += 1
        offset += 1
    return "".join(chrs[start : start + length])


def get_word2(seed: str, start: int, length: int) -> str:
    n = len(seed)

    def char_at(pos: int) -> str:
        while pos >= n:
            m: int = pos - n
            k: int = (isqrt(8 * m + 1) - 1) // 2
            j: int = m - k * (k + 1) // 2

            pos = 2 * k - j

        return seed[pos]

    return "".join(char_at(p) for p in range(start, start + length))


def main() -> None:
    print("--- Day 8: Word Pass ---")

    seed = "cthspkfg"
    password_start = 1402
    password_length = 16
    add = 100000000000000

    print("part1 answer =", get_word2(seed, password_start - 1, password_length))
    print("part2 answer =", get_word2(seed, (password_start + add) - 1, password_length))


if __name__ == "__main__":
    main()
