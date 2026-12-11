def part1(lines: list[str]) -> int:
    fixed_lines = [line + " else acc" if "if" in line else line for line in lines]
    namespace = {"acc": 2026}
    exec(str.join("\n", fixed_lines), namespace)
    return namespace["acc"]

# Not gonna work
def part2(lines: list[str]) -> int:
    # fixed_lines = [line + " else acc" if "if" in line else line for line in lines]
    # code = str.join("\n", fixed_lines)
    count = 0
    # for acc in range(1000000):
    #     namespace = {"acc": acc}
    #     exec(code, namespace)
    #     if namespace["acc"] == 2026:
    #         count += 1
    
    return count


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
