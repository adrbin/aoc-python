def part1(lines: list[str]) -> int:
    pattern_lengths = 0
    for line in lines:
        pattern_lengths += find_pattern_length(line)
    return pattern_lengths


def part2(lines: list[str]) -> int:
    return find_pattern_length(str.join("", lines))


def find_pattern_length(line: str) -> int:
    for i in range(len(line)):
        is_correct_pattern = True
        for j in range(i + 1):
            if not is_char_pattern(line, j, i + 1):
                is_correct_pattern = False
        if not is_correct_pattern:
            continue
        pattern = line[: i + 1]
        does_match = True
        for j, line_char in enumerate(line):
            pattern_char = pattern[j % len(pattern)]
            if pattern_char != line_char and pattern_char != "?" and line_char != "?":
                does_match = False
                break
        if does_match:
            return len(pattern)
    return 0


def is_char_pattern(line: str, j: int, step: int) -> bool:
    if line[j] != "?":
        return True

    substituted_char = ""
    for k in range(j, len(line), step):
        if line[k] == "?":
            continue
        if substituted_char == "":
            substituted_char = line[k]
            continue
        if line[k] != substituted_char:
            return False

    return True


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input.txt")
