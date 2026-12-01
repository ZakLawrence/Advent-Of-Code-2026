from aoc.io import SOLUTION_DIR, INPUT_DIR, ROOT, read_inputs
from aoc.file_template import TEMPLATE
from pathlib import Path
import importlib
from types import ModuleType
import glob
import os


def solutions_path(day: int) -> Path:
    return SOLUTION_DIR / f"day{day}.py"


def input_path(day: int) -> dict[Path]:
    Base = INPUT_DIR / f"Day_{day:02d}"
    return {
        Base / "test.txt": "",
        Base / "input.txt": ""
    }


def new_day(day: int) -> None:
    targets = {
        solutions_path(day): TEMPLATE.format(day=day),
        **input_path(day)
    }
    for path, content in targets.items():
        rel = path.relative_to(ROOT)
        if path.exists():
            print(f"Path: {rel} exists, skipping.")
        else:
            print(f"Path: {rel} creating.")
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)


def load_solution(day: int) -> ModuleType:
    if not solutions_path(day).exists():
        raise FileNotFoundError(
            f"No solution found for Day {day}.py"
        )
    return importlib.import_module(f"solutions.day{day}")


def run_day(day: int, test: bool = False, parts: tuple[int] = (1, 2)):
    module = load_solution(day)

    input_data = read_inputs(day, test=test)

    if test:
        print("Running test")
    else:
        print("Running full input")

    for part in parts:
        func = getattr(module, f"part{part}")
        print(f"Part {part}: {func(input_data)}")


def run_all(test: bool = False, parts: tuple[int] = (1, 2)):
    all_solutions = glob.glob(str(SOLUTION_DIR / "day*.py"))
    for solution in all_solutions:
        file_name = os.path.basename(solution)
        day = int(file_name.split("day")[1].split(".py")[0])
        print(f"Day: {day}")
        run_day(day, test=test, parts=parts)
