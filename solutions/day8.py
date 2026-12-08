"""Advent of Code 2026 - Day 8 Solution"""
"https://adventofcode.com/2026/day/8"


def generate_password(seed, start, length):
    gen_length = start + length
    current_length = len(seed)
    step = 1
    while current_length < gen_length:
        f = step - 1
        t = f + step
        to_add = seed[f:t]
        seed.extend(to_add[::-1])
        step += 1
        current_length = len(seed)
    return seed[start-1:start-1+length]


def parse_input(data):
    info = []
    for line in data:
        line.strip()
        line = line.split(": ")
        match line:
            case ["Seed", sd]:
                info.append(list(sd))
            case ["Password start", st]:
                info.append(int(st))
            case ["Password length", lgth]:
                info.append(int(lgth))
    return info


def part1(data):
    info = parse_input(data)
    password = generate_password(*info)
    return "".join(password)


def letter_at(p, seed):
    import math
    l0 = len(seed)
    while p > len(seed):
        m = p - l0
        discrim = 1 + 8 * m
        N = (-1 + math.isqrt(discrim)) // 2
        if N * (N + 1) // 2 < m:
            N += 1
        k = m - (N - 1) * N // 2
        p = 2 * N - k
    return seed[p - 1]


def part2(data):
    offset = 100_000_000_000_000
    seed, start, length = parse_input(data)
    password = ""
    for p in range(start + offset, offset + start + length):
        password += letter_at(p, seed)
    return password


if __name__ == "__main__":
    pass
