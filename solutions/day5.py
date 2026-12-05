"""Advent of Code 2026 - Day 5 Solution"""
"https://adventofcode.com/2026/day/5"


def append_value(value, disp):
    return 10 * disp + value


def multiply_value(value, disp):
    return int(value * disp)


def divide_value(value, disp):
    return int(disp // value)


def backspace(disp):
    return disp // 10


def oct_value(disp):
    return int(oct(disp)[2:])


def substitute(value, sub, disp):
    return int(str(disp).replace(str(value), str(sub)))


def get_buttons(data: str):
    from functools import partial
    buttons = data.split(" ")
    functions = []
    for button in buttons:
        if "oct" in button:
            functions.append(oct_value)
        elif "bksp" in button:
            functions.append(backspace)
        elif "*" in button:
            value = int(button.strip("[*]"))
            functions.append(partial(multiply_value, value))
        elif "/" in button:
            value = int(button.strip("[/]"))
            functions.append(partial(divide_value, value))
        elif "->" in button:
            val_sub = button.split("->")
            value = int(val_sub[0].strip("["))
            sub = int(val_sub[1].strip("]"))
            functions.append(partial(substitute, value, sub))
        else:
            value = int(button.strip("[]"))
            functions.append(partial(append_value, value))
    return functions


def part1(data):
    data = data[0]
    buttons = get_buttons(data)
    seen = {0}
    presses = 0
    front = {0}
    while presses < 3:
        front = {
            b(n) for n in front for b in buttons
        } - seen
        seen |= front
        presses += 1
    return sum(seen)


def part2(data):
    data = data[0]
    buttons = get_buttons(data)
    seen = {0}
    presses = 0
    front = {0}
    while front or presses < 3:
        front = {
            m for n in front for b in buttons
            if (m := b(n)) <= 9999
        } - seen
        seen |= front
        presses += 1
    return sum(seen)


if __name__ == "__main__":
    disp = 0
    disp = append_value(9, disp)
    print(disp)
    disp = append_value(9, disp)
    print(disp)
    disp = append_value(0, disp)
    print(disp)
