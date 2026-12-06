import __main__
from collections.abc import Callable
from pathlib import Path

type PuzzleFunction = Callable[[list[str]], int | str]


def run(part1: PuzzleFunction, part2: PuzzleFunction, input_file="input.txt", sep="\n"):
    lines = read_input(__main__.__file__, input_file, sep)
    print(f"{input_file}:")
    print(f"\tPart 1: {part1(lines)}")
    print(f"\tPart 2: {part2(lines)}")


def read_input(source_file: str, filename: str, sep="\n") -> list[str]:
    input_path = Path(source_file).resolve().with_name(filename)
    with open(input_path, encoding="utf-8") as f:
        return [line.strip() for line in f.read().split(sep)]
