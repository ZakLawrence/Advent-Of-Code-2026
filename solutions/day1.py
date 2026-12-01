"""Advent of Code 2026 - Day 1 Solution"""


def get_counts(data, reverse=True):
    counts = {}
    for Id in data:
        if Id in counts.keys():
            counts[Id] += 1
        else:
            counts[Id] = 1

    counts = sorted(counts.items(), key=lambda x: x[1], reverse=reverse)
    return counts


def part1(data):
    data = [int(x.strip()) for x in data]
    counts = get_counts(data)
    counts = counts[:3]
    total = 1
    for Id, _ in counts:
        total *= Id
    return total


def part2(data):
    data = [int(x.strip()) for x in data]
    counts = get_counts(data, reverse=False)
    counts = counts[:3]
    total = 1
    for Id, _ in counts:
        total *= Id
    return total


if __name__ == "__main__":
    input_file = "inputs/Day_01/input.txt"
    with open(input_file) as f:
        data = f.readlines()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
