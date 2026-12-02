from collections import Counter

colors = ["r", "o", "y", "g", "b", "v"]


def part1(lines: list[str]) -> int:
    return calculate_distance(lines[0])

def part2(lines: list[str]) -> int:
    order = ["r", "v", "b", "g", "y", "o"]
    sorted_line = sorted(lines[0], key=order.index)
    joined = str.join("", sorted_line)
    return calculate_distance(joined)

def calculate_distance(line: str) -> int:
    index = 0
    distance = 0
    for color in line:
        index = get_new_index(index)
        distance += 1
        while colors[index] != color:
            index = get_new_index(index)
            distance += 1
    return distance

def get_new_index(index: int) -> int:
    if index >= len(colors) - 1:
        return 0
    return index + 1


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input.txt")
