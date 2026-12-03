from aoc.io import SOLUTION_DIR, INPUT_DIR, ROOT, read_inputs
from aoc.file_template import TEMPLATE
from pathlib import Path
import importlib
from types import ModuleType
import glob
import os
import requests
import subprocess


def get_session_token() -> str:
    """Read the AoC session cookie"""
    token_file = ROOT / ".aoc_session"
    if not token_file.exists():
        raise FileNotFoundError("No session token found!")
    return token_file.read_text().strip()


def get_contact_email() -> str | None:
    """Return the user's git email for User-Agent, or None if not set"""
    try:
        result = subprocess.run(
            ["git", "config", "user.email"],
            capture_output=True,
            text=True,
            check=True,
            cwd=ROOT,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None
    else:
        return result.stdout.strip() or None


def get_user_agent() -> str:
    user_agent = "github.com/ZakLawrence/Advent-Of-Code-2026"
    if email := get_contact_email():
        user_agent += f" by ({email})"
    return user_agent


def get_input_data(day: int):
    url = f"https://adventofcode.com/2026/day/{day}/input"
    token = get_session_token()
    user_agent = get_user_agent()
    response = requests.get(
        url,
        cookies={"session": token},
        headers={"User-Agent": user_agent},
    )
    response.raise_for_status()
    return response.text.strip()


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
            if path.name == "input.txt":
                content = get_input_data(day)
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
