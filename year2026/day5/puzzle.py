def part1(lines: list[str]) -> int:
    values = {"0"}
    buttons = set(lines)
    for i in range(3):
        new_values = apply_round_part1(values, buttons)
        values.update(new_values)

    return sum(int(value) for value in values)


def part2(lines: list[str]) -> int:
    values = {"0"}
    buttons = set(lines)
    i = 0
    while True:
        new_values = apply_round_part2(values, buttons)
        if new_values.issubset(values):
            break
        difference = new_values.difference(values)
        i += 1
        values.update(new_values)

    return sum(int(value) for value in values)


def apply_round_part1(values: set[str], buttons: set[str]) -> set[str]:
    return set(apply_button(input, button) for input in values for button in buttons)


def apply_round_part2(values: set[str], buttons: set[str]) -> set[str]:
    return set(
        value
        for input in values
        for button in buttons
        if len(value := apply_button(input, button)) < 5
    )


def apply_button(value: str, button: str) -> str:
    if button.startswith("[*"):
        a = button[2:-1]
        new_value = int(value) * int(a)
        return str(new_value)

    if button.startswith("[/"):
        a = button[2:-1]
        new_value = int(value) // int(a)
        return str(new_value)

    arrow_index = button.find("->")
    if arrow_index > -1:
        a = button[1:arrow_index]
        b = button[arrow_index + 2 : -1]
        new_value = value.replace(a, b)
        return new_value

    if button == "[oct]":
        new_value = f"{int(value):o}"
        return new_value

    if button == "[bksp]":
        new_value = value[:-1]
        return "0" if new_value == "" else new_value

    a = button[1:-1]
    return a if value == "0" else value + a


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt", sep=" ")
    run(part1, part2, input_file="input.txt", sep=" ")
