from collections import Counter


def part1(lines: list[str]) -> int:
    counter = Counter(int(line) for line in lines)
    most_common = counter.most_common(3)
    return most_common[0][0] * most_common[1][0] * most_common[2][0]


def part2(lines: list[str]) -> int:
    counter = Counter(int(line) for line in lines)
    most_common = counter.most_common()
    return most_common[-1][0] * most_common[-2][0] * most_common[-3][0]


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input.txt")
