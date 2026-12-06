import math

type Relations = dict[int, set[int]]
type Grid = list[list[int]]
type Coord = tuple[int, int]


def part1(lines: list[str]) -> int:
    relations = build_relations(lines)
    grid = build_grid(relations)
    middle_index = len(grid) // 2
    middle_element = grid[middle_index][middle_index]
    return middle_element


def part2(
    lines: list[str],
    anchor_coordinates: tuple[Coord, Coord, Coord] = (
        (47, 30),
        (29, 59),
        (56, 35),
    ),
    target_id: int = 2026,
) -> str:
    relations = build_relations(lines)
    grid = build_grid(relations)
    positions = {
        light_id: (x, y)
        for y, row in enumerate(grid)
        for x, light_id in enumerate(row)
    }
    position1 = positions[1]
    position2 = positions[2]
    position3 = positions[3]
    target_position = positions[target_id]

    target1, target2, target3 = anchor_coordinates
    target_delta2 = (target2[0] - target1[0], target2[1] - target1[1])
    target_delta3 = (target3[0] - target1[0], target3[1] - target1[1])
    local_delta2 = (position2[0] - position1[0], position2[1] - position1[1])
    local_delta3 = (position3[0] - position1[0], position3[1] - position1[1])

    orientations = (
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    )
    for orient in orientations:
        if (
            orient(*local_delta2) == target_delta2
            and orient(*local_delta3) == target_delta3
        ):
            target_delta = orient(
                target_position[0] - position1[0],
                target_position[1] - position1[1],
            )
            return f"{target1[0] + target_delta[0]},{target1[1] + target_delta[1]}"

    raise ValueError("The anchor coordinates do not match the grid orientation")


def build_relations(lines: list[str]) -> Relations:
    relations: Relations = {}
    for line in lines:
        id_str, connected_str = line.split("-")
        id = int(id_str)
        connected_set = set(int(connection) for connection in connected_str.split(","))
        add_or_create(relations, id, *connected_set)
        for element in connected_set:
            add_or_create(relations, element, id)
    return relations


def add_or_create(relations: Relations, key: int, *values: int):
    if key not in relations:
        relations[key] = set()
    relations[key].update(values)


def build_grid(relations: Relations) -> Grid:
    length = int(math.sqrt(len(relations)))
    grid: Grid = [[0 for _ in range(length)] for _ in range(length)]
    visited: set[int] = set()
    element = min(element[0] for element in relations.items() if len(element[1]) == 2)
    for x in range(length):
        grid[0][x] = element
        visited.add(element)
        element = min(
            next_element
            for next_element in relations[element]
            if len(relations[next_element]) < 4 and not next_element in visited
        )

    for y in range(1, length):
        for x in range(length):
            up_element = grid[y - 1][x]
            element = min(
                next_element
                for next_element in relations[up_element]
                if next_element not in visited
            )
            grid[y][x] = element
            visited.add(element)

    return grid


if __name__ == "__main__":
    from utils.utils import run

    run(
        part1,
        lambda lines: part2(lines, ((11, 20), (10, 22), (12, 20)), target_id=7),
        input_file="input_sample.txt",
    )
    run(part1, part2, input_file="input.txt")
