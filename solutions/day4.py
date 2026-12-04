"""Advent of Code 2026 - Day 4 Solution"""
"https://adventofcode.com/2026/day/4"


def replicate_barcode(barcode):
    for seq_len in range(1, len(barcode) + 1):
        seq = ["" for _ in range(seq_len)]
        good = True
        for i in range(len(barcode)):
            if barcode[i] != "?" and seq[i % seq_len] == "":
                seq[i % seq_len] = barcode[i]
            elif barcode[i] != "?" and seq[i % seq_len] != barcode[i]:
                good = False
                break
        if good:
            return seq_len


def part1(data):
    data = [d.strip() for d in data]
    total_commands = 0
    for barcode in data:
        total_commands += replicate_barcode(barcode)
    return total_commands


def part2(data):
    data = [d.strip() for d in data]
    data = "".join(data)
    total_commands = replicate_barcode(data)
    return total_commands


if __name__ == "__main__":
    pass
