import numpy as np
"""Advent of Code 2026 - Day 7 Solution"""
"https://adventofcode.com/2026/day/7"


def parse_xy(point):
    return tuple(map(int, point.split(",")))


def locate(name, instructions):
    def _resolve(instruction, instructions):
        match instruction:
            case ["at", coords]:
                return parse_xy(coords)
            case [offset, "from", reference]:
                dx, dy = parse_xy(offset)
                x, y = locate(reference, instructions)
                if x and y:
                    return (x + dx, y + dy)
                return None, None
            case ["between", point1, "and", point2]:
                x1, y1 = locate(point1, instructions)
                x2, y2 = locate(point2, instructions)
                if x1 and y1 and x2 and y2:
                    return (x1 + x2) // 2, (y1 + y2) // 2
                return None, None
    for instruction in instructions.get(name, []):
        pos = _resolve(instruction, instructions)
        if None not in pos:
            return pos
    return None, None


def point_names(instruction):
    match instruction:
        case ["at", _]:
            return [None]
        case [_, "from", reference]:
            return [reference]
        case ["between", point1, "and", point2]:
            return [point1, point2]


def part1(data):
    instructions = {}
    for line in data:
        line = line.strip()
        name, instruction = line.split(" is ")
        instructions.setdefault(name, []).append(instruction.split())
    return locate("SHOVEL", instructions)


def try_solve(rel, placed):
    match rel:
        case ("at", a, xy):
            return None if a in placed else (a, xy)
        case ("from", a, b, (dx, dy)):
            if b in placed and a not in placed:
                bx, by = placed[b]
                return a, (bx + dx, by + dy)
            if a in placed and b not in placed:
                ax, ay = placed[a]
                return b, (ax - dx, ay - dy)
            return None
        case ("between", m, p, q):
            unknown = [n for n in (m, p, q) if n not in placed]
            if len(unknown) != 1:
                return None
            if m in unknown:
                px, py = placed[p]
                qx, qy = placed[q]
                return m, ((px + qx) // 2, (py + qy) // 2)
            if p in unknown:
                mx, my = placed[m]
                qx, qy = placed[q]
                return p, (2 * mx - qx, 2 * my - qy)
            if q in unknown:
                mx, my = placed[m]
                px, py = placed[p]
                return q, (2 * mx - px, 2 * my - py)


def row_for(rel, axis, placed, idx):
    match rel:
        case ("from", a, b, offset):
            terms, rhs = [(a, 1), (b, -1)], offset[axis]
        case ("between", m, p, q):
            terms, rhs = [(m, 2), (p, -1), (q, -1)], 0
        case _:
            return None
    if not any(n in idx for n, _ in terms):
        return None
    row = np.zeros(len(idx))
    for n, c in terms:
        if n in idx:
            row[idx[n]] += c
        else:
            rhs -= c * placed[n][axis]
    return row, rhs


def part2(data):
    relations = []
    for line in data:
        line = line.strip()
        name, instruction = line.split(" is ")
        instruction = instruction.split()
        match instruction:
            case ["at", coords]:
                relations.append(("at", name, parse_xy(coords)))
            case [offset, "from", ref]:
                relations.append(("from", name, ref, parse_xy(offset)))
            case ["between", p, "and", q]:
                relations.append(("between", name, p, q))
    placed = {}
    changed = True
    while changed:
        changed = False
        for rel in relations:
            result = try_solve(rel, placed)
            if result:
                name, pos = result
                placed[name] = pos
                changed = True

    unplaced = sorted({
        n for rel in relations for n in rel[1:]
        if isinstance(n, str)
    } - placed.keys())
    idx = {n: i for i, n in enumerate(unplaced)}

    x_pos = []
    for axis in (0, 1):
        rows = [
            r for rel in relations
            if (r := row_for(rel, axis, placed, idx))
        ]
        A = np.array([row for row, _ in rows])
        b = np.array([rhs for _, rhs in rows])
        sol, *_ = np.linalg.lstsq(A, b, rcond=None)
        x_pos.append(sol[idx["X"]])
    x_pos = tuple([round(x) for x in x_pos])
    return x_pos


if __name__ == "__main__":
    pass
