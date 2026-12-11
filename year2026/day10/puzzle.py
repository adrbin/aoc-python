from dataclasses import dataclass
from collections import deque
from heapq import heappop, heappush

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
    shelters = find_char_positions(maze, "S")
    shelter_distances = {shelter: 0 for shelter in shelters}
    pending = deque(shelters)
    directions = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    while pending:
        x, y = pending.popleft()
        for dx, dy in directions:
            neighbor = (x + dx, y + dy)
            if (
                maze[neighbor[1]][neighbor[0]] != "#"
                and neighbor not in shelter_distances
            ):
                shelter_distances[neighbor] = shelter_distances[(x, y)] + 1
                pending.append(neighbor)

    start = tuple(start_positions)
    distances: dict[tuple[Position, ...], int] = {start: 0}
    pending_states = [(max(shelter_distances[p] for p in start), 0, start)]
    while pending_states:
        _, distance, position = heappop(pending_states)
        if distance != distances[position]:
            continue
        if all(maze[p[1]][p[0]] == "S" for p in position):
            return distance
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
            neighbors = tuple(neighbors)
            next_distance = distance + 1
            if next_distance < distances.get(neighbors, float("inf")):
                distances[neighbors] = next_distance
                heuristic = max(shelter_distances[p] for p in neighbors)
                heappush(
                    pending_states,
                    (next_distance + heuristic, next_distance, neighbors),
                )

    raise ValueError(f"No path for the maze")


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
