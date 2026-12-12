from collections import deque
from heapq import heappop, heappush


UP, RIGHT, DOWN, LEFT = range(4)
INF = 10**30
DistanceMatrix = list[list[int]]

def part1(lines: list[str]) -> int:
    rooms = parse_rooms(lines)
    distances = {
        name: mundane_distances(mundane_map)
        for name, (_, mundane_map) in rooms.items()
    }

    # One composition builds the initial T map with mundane rooms; each of the
    # eight recursive expansions adds one more composition.
    for _ in range(9):
        distances = {
            name: recursive_distances(recursive_map, distances)
            for name, (recursive_map, _) in rooms.items()
        }

    return distances["T"][LEFT][RIGHT]


def part2(lines: list[str]) -> int:
    return 0

def parse_rooms(lines: list[str]) -> dict[str, tuple[list[str], list[str]]]:
    rooms: dict[str, tuple[list[str], list[str]]] = {}
    index = 0

    while index < len(lines):
        line = lines[index].strip()
        if not line.startswith("Room "):
            index += 1
            continue

        name = line.split('"')[1]
        index += 1
        while index < len(lines) and not lines[index].strip():
            index += 1

        recursive_map: list[str] = []
        while index < len(lines) and lines[index].strip():
            recursive_map.append(lines[index].strip())
            index += 1
        while index < len(lines) and not lines[index].strip():
            index += 1

        mundane_map: list[str] = []
        while index < len(lines) and lines[index].strip():
            mundane_map.append(lines[index].strip())
            index += 1

        rooms[name] = (recursive_map, mundane_map)

    return rooms


def mundane_distances(maze: list[str]) -> DistanceMatrix:
    size = len(maze)
    middle = size // 2
    doors = [(0, middle), (middle, size - 1), (size - 1, middle), (middle, 0)]
    distances: DistanceMatrix = []

    for start in doors:
        found = {start: 0}
        queue = deque([start])

        while queue:
            row, column = queue.popleft()
            for next_row, next_column in (
                (row - 1, column),
                (row, column + 1),
                (row + 1, column),
                (row, column - 1),
            ):
                point = (next_row, next_column)
                if (
                    0 <= next_row < size
                    and 0 <= next_column < size
                    and maze[next_row][next_column] == "."
                    and point not in found
                ):
                    found[point] = found[(row, column)] + 1
                    queue.append(point)

        distances.append([found.get(door, INF) for door in doors])

    return distances


def recursive_distances(
    room_map: list[str], child_distances: dict[str, DistanceMatrix]
) -> DistanceMatrix:
    size = len(room_map)
    node_count = size * size * 4
    graph: list[list[tuple[int, int]]] = [[] for _ in range(node_count)]

    for row in range(size):
        for column in range(size):
            node = (row * size + column) * 4
            inner_distances = child_distances[room_map[row][column]]

            for entry in range(4):
                for exit in range(4):
                    distance = inner_distances[entry][exit]
                    if distance < INF:
                        graph[node + entry].append((node + exit, distance))

            if row > 0:
                above = node - size * 4
                graph[node + UP].append((above + DOWN, 1))
                graph[above + DOWN].append((node + UP, 1))
            if column > 0:
                left = node - 4
                graph[node + LEFT].append((left + RIGHT, 1))
                graph[left + RIGHT].append((node + LEFT, 1))

    def boundary(side: int) -> list[int]:
        if side == UP:
            return [column * 4 + UP for column in range(size)]
        if side == RIGHT:
            return [(row * size + size - 1) * 4 + RIGHT for row in range(size)]
        if side == DOWN:
            return [((size - 1) * size + column) * 4 + DOWN for column in range(size)]
        return [row * size * 4 + LEFT for row in range(size)]

    boundaries = [boundary(side) for side in range(4)]
    result: DistanceMatrix = [[INF] * 4 for _ in range(4)]

    for entry_side in range(4):
        distances = [INF] * node_count
        queue: list[tuple[int, int]] = []
        for node in boundaries[entry_side]:
            distances[node] = 0
            heappush(queue, (0, node))

        while queue:
            distance, node = heappop(queue)
            if distance != distances[node]:
                continue

            for next_node, cost in graph[node]:
                next_distance = distance + cost
                if next_distance < distances[next_node]:
                    distances[next_node] = next_distance
                    heappush(queue, (next_distance, next_node))

        for exit_side in range(4):
            result[entry_side][exit_side] = min(
                distances[node] for node in boundaries[exit_side]
            )

    return result


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
