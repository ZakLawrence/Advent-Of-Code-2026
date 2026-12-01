import argparse
import sys
from aoc.tools import new_day, run_day, run_all


def day_number(value: str) -> int:
    day = int(value)
    if not 1 <= day <= 25:
        raise argparse.ArgumentTypeError("Day number must be between 1 and 25")
    return day


def parse_args():
    parser = argparse.ArgumentParser(description="Advent of Code 2026 runner")
    sub = parser.add_subparsers(dest="command", required=True)

    p_new = sub.add_parser("new", help="Add files for a new day")
    p_new.add_argument("day", type=day_number, help="Day number")

    p_run = sub.add_parser("run", help="Run the files for a day")
    p_run.add_argument("day", type=day_number, help="Day number")
    p_run.add_argument("-t", "--test", action="store_true",
                       help="use the example inputs")
    p_run.add_argument("-p", "--part", type=int, choices=(1, 2),
                       help="run only this part")

    p_all = sub.add_parser("all", help="Run all days with an input")
    p_all.add_argument("-t", "--test", action="store_true",
                       help="use the example inputs")
    p_all.add_argument("-p", "--part", type=int, choices=(1, 2),
                       help="run only this part")

    args = parser.parse_args()
    return args


def main() -> int:
    args = parse_args()
    try:
        if args.command == "new":
            new_day(args.day)
        elif args.command == "run":
            parts = (args.part,) if args.part else (1, 2)
            run_day(args.day, args.test, parts)
        else:
            parts = (args.part,) if args.part else (1, 2)
            run_all(args.test, parts)
    except FileNotFoundError as err:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
