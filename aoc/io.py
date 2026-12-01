from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTION_DIR = ROOT / "solutions"
INPUT_DIR = ROOT / "inputs"


def read_inputs(day: int, test: bool = False) -> list[str]:
    input_file = INPUT_DIR / f"Day_{day:02d}"
    input_file /= ("test.txt" if test else "input.txt")
    with open(input_file) as f:
        data = f.readlines()
    data = [x.strip() for x in data]
    return data
