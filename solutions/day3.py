"""Advent of Code 2026 - Day 3 Solution"""
"https://adventofcode.com/2026/day/3"


def print_squares(nrows, ncols, trees, squares):
    for square in squares:
        to_print = ""
        for r in range(nrows):
            for c in range(ncols):
                if (r, c) in square:
                    to_print += "O"
                elif (r, c) in trees:
                    to_print += "#"
                else:
                    to_print += "."
            to_print += "\n"
        print(to_print)


def get_trees(data):
    data = [x.strip() for x in data]
    nrows = len(data)
    ncols = len(data[0])
    trees = []
    for i, row in enumerate(data):
        for j, col in enumerate(row):
            if col == "#":
                trees.append((i, j))

    trees = set(trees)
    return nrows, ncols, trees


def part1(data):
    nrows, ncols, trees = get_trees(data)

    squares = []
    for r in range(nrows):
        row_trees = set(filter(lambda x: x[0] == r, trees))
        for tree in row_trees:
            max_square_size = max(ncols - tree[0], nrows - tree[1])
            for size in range(1, max_square_size):
                corners = [
                    (tree[0], tree[1]),
                    (tree[0] + size, tree[1]),
                    (tree[0], tree[1] + size),
                    (tree[0] + size, tree[1] + size)
                ]
                corners = set(corners)
                if corners.issubset(trees):
                    squares.append(corners)
    return len(squares)


def part2(data):
    from itertools import combinations

    nrows, ncols, trees = get_trees(data)
    squares = []
    pairs = combinations(trees, 2)

    def select_pars(x):
        cond1 = (x[0][0] <= x[1][0]) & (x[0][1] < x[1][1])
        cond2 = (x[1][0] <= x[0][0]) & (x[1][1] < x[0][1])
        return cond1 or cond2

    pairs = set(filter(select_pars, pairs))
    for p1, p2 in pairs:
        p1, p2 = sorted((p1, p2))
        dx = (p2[1] - p1[1])
        dy = (p2[0] - p1[0])
        corners = [
            p1,
            p2,
            (p1[0] + dx, p1[1] - dy),
            (p2[0] + dx, p2[1] - dy)
        ]
        corners = set(corners)
        if corners.issubset(trees):
            squares.append(corners)
    return len(squares)


if __name__ == "__main__":
    pass
