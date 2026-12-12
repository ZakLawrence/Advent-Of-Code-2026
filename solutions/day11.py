"""Advent of Code 2026 - Day 11 Solution"""
"https://adventofcode.com/2026/day/11"
INF = float("inf")


def run_acc(acc, data):
    for command in data:
        command = command.split(" = ")[1]
        if "if" in command:
            command = command + " else acc"
        acc = eval(command)
    return acc


def part1(data):
    return run_acc(2026, data)


def slplit_command(command):
    import re
    pattern = r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?"
    add, sub, cmp, t = re.fullmatch(pattern, command).groups()
    s, c = (1, int(add)) if add else (-1, int(sub))
    cond = (cmp, int(t)) if cmp else None
    return s, c, cond


def get_ops(data):
    ops = []
    for line in data:
        ops.append(slplit_command(line))
    return ops


def cond_ranges(cond):
    op, t = cond
    return ((t + 1, INF), (-INF, t)) if op == ">" else ((-INF, t - 1), (t, INF))


def inverse(ivs, s, c):
    if s == 1:
        return [(a - c, b - c) for a, b in ivs]
    return [(c - b, c - a) for a, b in ivs]


def clip(ivs, box):
    return [(max(a, box[0]), min(b, box[1])) for a, b in ivs
            if max(a, box[0]) <= min(b, box[1])]


def merge(ivs):
    out = []
    for a, b in sorted(ivs):
        if out and a <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], b))
        else:
            out.append((a, b))
    return out


def get_intervals(target, data):
    Y = [(target, target)]
    ops = get_ops(data)
    for s, c, cond in reversed(ops):
        if cond is None:
            Y = inverse(Y, s, c)
        else:
            T, F = cond_ranges(cond)
            Y = clip(inverse(Y, s, c), T) + clip(Y, F)
        Y = merge(Y)
    return Y


def part2(data):
    intervals = get_intervals(2026, data)
    count = sum(b - a + 1 for a, b in intervals)
    return count


if __name__ == "__main__":
    pass
