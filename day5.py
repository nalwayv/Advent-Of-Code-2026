def button_number(s: str) -> bool:
    return s.isdigit()


def button_multiply(s: str) -> bool:
    return s.find("*") != -1


def button_divide(s: str) -> bool:
    return s.find("/") != -1


def button_replace(s: str) -> bool:
    return s.find("->") != -1


def button_octal(s: str) -> bool:
    return s.find("oct") != -1


def button_bksp(s: str) -> bool:
    return s.find("bksp") != -1


def button_blank(s: str) -> bool:
    return s == ""


def concat_number(num: str, instruction: str) -> str:
    if num == "0":
        return instruction

    # part 2 new numbers can not exceed 4 digits
    if len(num) == 4:
        return num

    return num + instruction


def multiply_number(num: str, s: str) -> str:
    by = int(s.removeprefix("*"))

    if by == 1:
        return num

    # part 2 new numbers can not exceed 4 digits
    new_num = str(int(num) * by)
    if len(new_num) > 4:
        return num

    return new_num


def divide_number(num: str, s: str) -> str:
    divisor = int(s.removeprefix("/"))
    if divisor <= 1:
        return num

    return str(int(num) // divisor)


def octal_number(num: str) -> str:
    new_num = oct(int(num))[2:]

    # part 2 new numbers can not exceed 4 digits
    if len(new_num) > 4:
        return num

    return new_num


def bksp_number(num: str) -> str:
    if len(num) == 1:
        return "0"
    return num[:-1]


def replace_number(s: str, instruction: str) -> str:
    nums: list[str] = instruction.split("->")
    if len(nums) == 2:
        return s.replace(nums[0], nums[1])
    return s


def parse_instructions(instructions: str) -> list[str]:
    if not instructions:
        return []

    result: list[str] = [""]
    p1: int = 0

    while True:
        start: int = instructions.find("[", p1)
        if start == -1:
            break

        end: int = instructions.find("]", start + 1)
        if end == -1:
            break

        result.append(instructions[start + 1 : end])
        p1 = end + 1

    return result


def parse_button(num: str, instruction: str) -> str:
    if button_blank(instruction):
        return num

    if button_number(instruction):
        return concat_number(num, instruction)

    if button_multiply(instruction):
        return multiply_number(num, instruction)

    if button_divide(instruction):
        return divide_number(num, instruction)

    if button_bksp(instruction):
        return bksp_number(num)

    if button_octal(instruction):
        return octal_number(num)

    if button_replace(instruction):
        return replace_number(num, instruction)

    return "0"

def main() -> None:
    input: str = "[*6] [1->9] [9] [3] [0->4] [oct] [bksp] [/3] [*5]"

    instructions = parse_instructions(input)

    # NOTE():
    # 15 was just a guess that worked for input0 that equaled 35332647
    # and it worked for input1
    part1_range = 3
    part2_range = 15

    states: set[str] = {"0"}
    for _ in range(part1_range):
        nxt: set[str] = set()
        for s in states:
            for btn in instructions:
                result: str = parse_button(s, btn)
                nxt.add(result)
        states = nxt

    print("answer =", sum(map(int, states)))

if __name__ == "__main__":
    main()
