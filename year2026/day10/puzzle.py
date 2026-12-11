type Maze = list[str]
type Position = tuple[int, int]


def part1(lines: list[str]) -> int:
    all = str.join("\n", lines)
    mazes = [maze.split("\n") for maze in all.split("\n\n")]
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
    return 0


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
            char = maze[neighbor[1]][neighbor[0]]
            if neighbor in distances and distance >= distances[neighbor]:
                continue
            if char == ".":
                distances[neighbor] = distance + 1
                stack.append(neighbor)
            if char == "S":
                return distance + 1

    raise ValueError(f"No path for the robot from({start[0]}, {start[1]}))")


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
