from dataclasses import dataclass

type Maze = list[str]
type Position = tuple[int, int]


@dataclass(frozen=True)
class DistanceRecord:
    distance: int
    positions: list[Position]


def part1(lines: list[str]) -> int:
    mazes = get_mazes(lines)
    total = 1
    for maze in mazes:
        sum = 0
        start_positions = find_char_positions(maze, "@")
        for start in start_positions:
            distance = find_distance(maze, start)
            sum += distance
        total *= sum
    return total


def part2(lines: list[str]) -> int:
    mazes = get_mazes(lines)
    total = 1
    for maze in mazes:
        start_positions = find_char_positions(maze, "@")
        distance = find_distance_part2(maze, start_positions)
        total *= distance
    return total


def get_mazes(lines: list[str]) -> list[Maze]:
    all = str.join("\n", lines)
    mazes = [maze.split("\n") for maze in all.split("\n\n")]
    return mazes


def find_char_positions(maze: Maze, char: str) -> list[Position]:
    positions: list[Position] = []
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if maze[y][x] == char:
                positions.append((x, y))
    return positions


def find_distance(maze: Maze, start: Position) -> int:
    distances: dict[Position, int] = {start: 0}
    stack = [start]
    distance = 0
    while len(stack) > 0:
        position = stack.pop()
        distance = distances[position]
        up = (position[0], position[1] - 1)
        right = (position[0] + 1, position[1])
        down = (position[0], position[1] + 1)
        left = (position[0] - 1, position[1])
        for neighbor in [up, right, down, left]:
            if neighbor in distances and distance >= distances[neighbor]:
                continue
            char = maze[neighbor[1]][neighbor[0]]
            if char == ".":
                distances[neighbor] = distance + 1
                stack.append(neighbor)
            if char == "S":
                return distance + 1

    raise ValueError(f"No path for the robot from({start[0]}, {start[1]}))")


def find_distance_part2(maze: Maze, start_positions: list[Position]) -> int:
    distances: dict[tuple[Position, ...], int] = {tuple(start_positions): 0}
    stack = [tuple(start_positions)]
    while len(stack) > 0:
        position = stack.pop(0)
        distance = distances[position]
        up = (0, -1)
        right = (1, 0)
        down = (0, 1)
        left = (-1, 0)
        for direction in [up, right, down, left]:
            neighbors = [
                (
                    (p[0] + direction[0], p[1] + direction[1])
                    if maze[p[1] + direction[1]][p[0] + direction[0]] != "#"
                    else (p[0], p[1])
                )
                for p in position
            ]
            if all(maze[n[1]][n[0]] == "S" for n in neighbors):
                return distance + 1
            neighbors = tuple(neighbors)
            if neighbors not in distances:
                distances[neighbors] = distance + 1
                stack.append(neighbors)

    raise ValueError(f"No path for the maze")


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
