from math import isqrt


def part1(lines: list[str]) -> str:
    seed = lines[0][len("Seed: ") :]
    password_start = int(lines[1][len("Password start: ") :])
    password_length = int(lines[2][len("Password length: ") :])

    i = 0
    letters = list(seed)
    while len(letters) < password_start + password_length:
        new_letters = list(reversed(letters[i : 2 * i + 1]))
        letters.extend(new_letters)
        i += 1

    string = str.join("", letters)
    print(string)

    password = str.join(
        "", letters[password_start - 1 : password_start - 1 + password_length]
    )

    return password


def part2(lines: list[str]) -> str:
    seed = lines[0][len("Seed: ") :]
    password_start = int(lines[1][len("Password start: ") :]) + 100000000000000
    password_length = int(lines[2][len("Password length: ") :])

    letters: list[str] = []
    for i in range(password_start - 1, password_start - 1 + password_length):
        index = find_index(seed, i)
        letters.append(seed[index])

    password = str.join("", letters)
    return password


def find_index(seed: str, index: int) -> int:
    if index < len(seed):
        return index

    offset = index - len(seed)
    step = (isqrt(8 * offset + 1) - 1) // 2
    block_start = step * (step + 1) // 2
    position_in_block = offset - block_start
    next_index = 2 * step - position_in_block

    return find_index(seed, next_index)


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
