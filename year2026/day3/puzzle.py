def part1(lines: list[str]) -> int:
    squares_count = 0
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == ".":
                continue
            for dx in range(1, len(line)):
                if x + dx >= len(line) or y + dx >= len(lines):
                    break
                if line[x + dx] == lines[y + dx][x] == lines[y + dx][x + dx] == "#":
                    squares_count += 1
    return squares_count


def part2(lines: list[str]) -> int:
    squares_count = 0
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == ".":
                continue
            for dx in range(1, len(line)):
                for dy in range(0, len(lines)):
                    if (
                        x + dx >= len(line)
                        or x - dy < 0
                        or x + dx - dy < 0
                        or x + dx - dy >= len(line)
                        or y + dy >= len(lines)
                        or y + dx >= len(lines)
                        or y + dx + dy >= len(lines)
                    ):
                        break
                    if (
                        lines[y + dy][x + dx]
                        == lines[y + dx][x - dy]
                        == lines[y + dx + dy][x + dx - dy]
                        == "#"
                    ):
                        squares_count += 1
    return squares_count


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input.txt")
