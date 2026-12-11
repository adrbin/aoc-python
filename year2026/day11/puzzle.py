def part1(lines: list[str]) -> int:
    fixed_lines = [line + " else acc" if "if" in line else line for line in lines]
    namespace = {"acc": 2026}
    exec(str.join("\n", fixed_lines), namespace)
    return namespace["acc"]

def part2(lines: list[str]) -> int:
    possible = [(2026, 2026)]

    for line in reversed(lines):
        instruction, *condition = line.split(" if ")
        expression = instruction.removeprefix("acc = ")
        constant = eval(expression, {"acc": 0})

        def reverse(interval: tuple[int, int]) -> tuple[int, int]:
            low, high = interval
            if expression.startswith("acc +"):
                return low - constant, high - constant
            return constant - high, constant - low

        earlier = []

        for interval in possible:
            low, high = interval
            if not condition:
                earlier.append(reverse(interval))
                continue

            _, operator, threshold = condition[0].split()
            threshold = int(threshold)
            if operator == "<":
                # Skipped inputs are >= threshold; executed inputs are < threshold.
                if high >= threshold:
                    earlier.append((max(low, threshold), high))
                low, high = reverse(interval)
                if low < threshold:
                    earlier.append((low, min(high, threshold - 1)))
            else:
                # Skipped inputs are <= threshold; executed inputs are > threshold.
                if low <= threshold:
                    earlier.append((low, min(high, threshold)))
                low, high = reverse(interval)
                if high > threshold:
                    earlier.append((max(low, threshold + 1), high))

        # Merge overlapping or adjacent ranges to keep branching compact.
        possible = []
        for low, high in sorted(earlier):
            if possible and low <= possible[-1][1] + 1:
                previous_low, previous_high = possible[-1]
                possible[-1] = (previous_low, max(previous_high, high))
            else:
                possible.append((low, high))

    return sum(high - low + 1 for low, high in possible)


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
