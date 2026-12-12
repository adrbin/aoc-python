type Coord = tuple[int, int]
type Board = list[list[str]]

VALID_UP = ["F", "|", "7"]
VALID_DOWN = ["L", "|", "J"]
VALID_LEFT = ["F", "-", "L"]
VALID_RIGHT = ["7", "-", "J"]

PIPE_SHAPES = {
    "|": (True, True, False, False),
    "-": (False, False, True, True),
    "F": (False, True, False, True),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (True, False, True, False),
}
SHAPE_NAMES = tuple(PIPE_SHAPES)
SHAPE_INDEX = {name: index for index, name in enumerate(SHAPE_NAMES)}
SHAPES = tuple(PIPE_SHAPES.values())
OPPOSITE = (1, 0, 3, 2)

PRINT_TABLE = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def part1(lines: list[str]) -> int:
    board = [list(line) for line in lines]
    deduce_traces(board)
    return calculate_print_time(board)


def deduce_traces(board: Board) -> set[Coord] | None:
    empty: set[Coord] = set()
    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == ".":
                empty.add((x, y))

    prev_empty: set[Coord] = set()
    while len(prev_empty) != len(empty):
        prev_empty = empty
        next_empty = run_round(board, empty)
        if next_empty is None:
            return None
        empty = next_empty
    return empty


def part2(lines: list[str]) -> int:
    solved = solve_circuit([list(line) for line in lines])
    if solved is None:
        raise ValueError("No single connected circuit matches the board")
    return calculate_print_time(solved)


def solve_circuit(board: Board) -> Board | None:
    while True:
        empty = deduce_traces(board)
        if empty is None:
            return None
        if has_early_loop(board):
            return None
        if not empty:
            return board
        choices = {coord: possible_shapes(board, *coord) for coord in empty}
        if not propagate_choices(choices):
            return None
        (x, y), shapes = min(
            choices.items(), key=lambda item: (len(item[1]), item[0][1], item[0][0])
        )
        for shape in shapes:
            branch = [row[:] for row in board]
            branch[y][x] = shape
            solution = solve_circuit(branch)
            if solution is not None:
                return solution
        return None


def possible_shapes(board: Board, x: int, y: int) -> list[str]:
    result = []
    for name, shape in zip(SHAPE_NAMES, SHAPES):
        fits = True
        for direction, (dx, dy) in enumerate(((0, -1), (0, 1), (-1, 0), (1, 0))):
            neighbor = get_char(board, x + dx, y + dy)
            if neighbor == ".":
                continue
            connected = (
                SHAPES[SHAPE_INDEX[neighbor]][OPPOSITE[direction]]
                if neighbor != "#"
                else False
            )
            if shape[direction] != connected:
                fits = False
                break
        if fits:
            result.append(name)
    return result


def propagate_choices(choices: dict[Coord, list[str]]) -> bool:
    directions = ((0, -1), (0, 1), (-1, 0), (1, 0))
    queue = [
        (coord, neighbor, direction)
        for coord in choices
        for direction, (dx, dy) in enumerate(directions)
        if (neighbor := (coord[0] + dx, coord[1] + dy)) in choices
    ]
    while queue:
        coord, neighbor, direction = queue.pop()
        remaining = [
            name
            for name in choices[coord]
            if any(
                SHAPES[SHAPE_INDEX[name]][direction]
                == SHAPES[SHAPE_INDEX[other]][OPPOSITE[direction]]
                for other in choices[neighbor]
            )
        ]
        if not remaining:
            return False
        if len(remaining) == len(choices[coord]):
            continue
        choices[coord] = remaining
        x, y = coord
        for other_direction, (dx, dy) in enumerate(directions):
            other = (x + dx, y + dy)
            if other in choices and other != neighbor:
                queue.append((other, coord, OPPOSITE[other_direction]))
    return True


def has_early_loop(board: Board) -> bool:
    traces = sum(tile != "#" for row in board for tile in row)
    pipes = {
        (x, y)
        for y, row in enumerate(board)
        for x, tile in enumerate(row)
        if tile not in (".", "#")
    }
    connections = {coord: set() for coord in pipes}
    for x, y in pipes:
        shape = SHAPES[SHAPE_INDEX[board[y][x]]]
        for direction, (dx, dy) in ((1, (0, 1)), (3, (1, 0))):
            nx, ny = x + dx, y + dy
            if (nx, ny) in pipes and shape[direction] and SHAPES[
                SHAPE_INDEX[board[ny][nx]]
            ][OPPOSITE[direction]]:
                connections[(x, y)].add((nx, ny))
                connections[(nx, ny)].add((x, y))

    seen = set()
    for start in pipes:
        if start in seen:
            continue
        component, stack = set(), [start]
        while stack:
            coord = stack.pop()
            if coord in component:
                continue
            component.add(coord)
            seen.add(coord)
            stack.extend(connections[coord] - component)
        if len(component) < traces and all(len(connections[coord]) == 2 for coord in component):
            return True
    return False


def run_round(board: Board, empty: set[Coord]) -> set[Coord] | None:
    new_empty: set[Coord] = set()
    for coord in empty:
        up = get_char(board, coord[0], coord[1] - 1)
        down = get_char(board, coord[0], coord[1] + 1)
        left = get_char(board, coord[0] - 1, coord[1])
        right = get_char(board, coord[0] + 1, coord[1])

        char: str | None = None
        if (left in VALID_LEFT and up in VALID_UP) or (
            right not in VALID_RIGHT + ["."] and down not in VALID_DOWN + ["."]
        ):
            char = "J"
        elif (up in VALID_UP and right in VALID_RIGHT) or (
            down not in VALID_DOWN + ["."] and left not in VALID_LEFT + ["."]
        ):
            char = "L"
        elif (right in VALID_RIGHT and down in VALID_DOWN) or (
            left not in VALID_LEFT + ["."] and up not in VALID_UP + ["."]
        ):
            char = "F"
        elif (down in VALID_DOWN and left in VALID_LEFT) or (
            up not in VALID_UP + ["."] and right not in VALID_RIGHT + ["."]
        ):
            char = "7"
        elif (left in VALID_LEFT and right in VALID_RIGHT) or (
            up not in VALID_UP + ["."] and down not in VALID_DOWN + ["."]
        ):
            char = "-"
        elif (up in VALID_UP and down in VALID_DOWN) or (
            left not in VALID_LEFT + ["."] and right not in VALID_RIGHT + ["."]
        ):
            char = "|"
        else:
            new_empty.add(coord)
            continue

        if char not in possible_shapes(board, *coord):
            return None
        board[coord[1]][coord[0]] = char

    return new_empty


def get_char(board: Board, x: int, y: int) -> str:
    if x < 0 or x >= len(board[0]) or y < 0 or y >= len(board):
        return "#"

    return board[y][x]


def calculate_print_time(board):
    print_time = 0
    for y in range(len(board)):
        for x in range(len(board[y])):
            char = board[y][x]
            if char in PRINT_TABLE:
                time = (1 + y + 1000 * x) * PRINT_TABLE[char]
                print_time += time

    return print_time


def print_board(board: Board):
    for line in board:
        print(str.join("", line))


if __name__ == "__main__":
    from utils.utils import run

    run(part1, part2, input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
