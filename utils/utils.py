import __main__
from collections.abc import Callable
from pathlib import Path

type PuzzleFunction = Callable[[list[str]], int]


def run(part1: PuzzleFunction, part2: PuzzleFunction, input_file="input.txt"):
    lines = read_input(__main__.__file__, input_file)
    print(f"Part 1: {part1(lines)}")
    print(f"Part 2: {part2(lines)}")


def read_input(source_file: str, filename: str = "input.txt") -> list[str]:
    input_path = Path(source_file).resolve().with_name(filename)
    with open(input_path, encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]
