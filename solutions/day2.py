"""Advent of Code 2026 - Day 2 Solution"""
"https://adventofcode.com/2026/day/2"


def shift(seq, n):
    n = n % len(seq)
    return seq[n:] + seq[:n]


def part1(data):
    data = data[0]
    waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
    current_distance = 0
    for command in data:
        index = waypoints.index(command)
        if index == 0:
            current_distance += 6
        else:
            current_distance += index
            waypoints = shift(waypoints, index)
    return current_distance


def part2(data):
    data = data[0]
    current_distance = 0
    counts = {
        'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0
    }
    for command in data:
        counts[command] += 1
    # Technically works only if o != 0
    # current_distance += 6 * counts['r']
    # current_distance += (5 + 6 * (counts['v'] - 1))
    # current_distance += (5 + 6 * (counts['b'] - 1))
    # current_distance += (5 + 6 * (counts['g'] - 1))
    # current_distance += (5 + 6 * (counts['y'] - 1))
    # current_distance += (5 + 6 * (counts['o'] - 1))
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    last = max(i for i, c in enumerate(order) if counts[c] > 0)
    current_distance = 6 * len(data) - last
    return current_distance


if __name__ == "__main__":
    pass
