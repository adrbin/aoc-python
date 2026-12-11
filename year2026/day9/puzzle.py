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
SHAPES = tuple(PIPE_SHAPES.values())
OPPOSITE = (1, 0, 3, 2)
SUPPORT = tuple(
    tuple(
        sum(
            1 << other
            for other in range(len(SHAPES))
            if SHAPES[shape][direction] == SHAPES[other][OPPOSITE[direction]]
        )
        for shape in range(len(SHAPES))
    )
    for direction in range(4)
)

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
    empty: set[Coord] = set()
    for y in range(len(board)):
        for x in range(len(board[y])):
            if board[y][x] == ".":
                empty.add((x, y))

    prev_empty: set[Coord] = set()
    while len(prev_empty) != len(empty):
        prev_empty = empty
        empty = run_round(board, empty)

    # print_board(board)

    print_time = calculate_print_time(board)

    return print_time


def part2(lines: list[str]) -> int:
    return calculate_print_time(solve_circuit([list(line) for line in lines]))


def solve_circuit(board: Board) -> Board:
    height, width = len(board), len(board[0])
    shape_count = len(SHAPE_NAMES)
    all_shapes = (1 << shape_count) - 1
    neighbors = [
        [
            (y - 1) * width + x if y else None,
            (y + 1) * width + x if y + 1 < height else None,
            y * width + x - 1 if x else None,
            y * width + x + 1 if x + 1 < width else None,
        ]
        for y in range(height)
        for x in range(width)
    ]
    domains = [
        0 if tile == "#" else all_shapes if tile == "." else 1 << SHAPE_NAMES.index(tile)
        for row in board
        for tile in row
    ]

    def propagate(current: list[int], queue: list[tuple[int, int]]) -> bool:
        while queue:
            cell, direction = queue.pop()
            old_domain = current[cell]
            neighbor = neighbors[cell][direction]
            new_domain = 0
            for shape in range(shape_count):
                if not old_domain & (1 << shape):
                    continue
                supported = (
                    not SHAPES[shape][direction]
                    if neighbor is None or current[neighbor] == 0
                    else SUPPORT[direction][shape] & current[neighbor]
                )
                if supported:
                    new_domain |= 1 << shape
            if new_domain == old_domain:
                continue
            if new_domain == 0:
                return False
            current[cell] = new_domain
            for direction, other in enumerate(neighbors[cell]):
                if other is not None:
                    queue.append((other, OPPOSITE[direction]))
        return True

    def loop_status(current: list[int]) -> bool | None:
        pipe_count = sum(domain != 0 for domain in current)
        forced = [[] for _ in current]
        for cell, domain in enumerate(current):
            if domain == 0:
                continue
            for direction in (1, 3):
                neighbor = neighbors[cell][direction]
                if neighbor is not None and current[neighbor] and all(
                    not domain & (1 << shape)
                    or SHAPES[shape][direction]
                    for shape in range(shape_count)
                ):
                    forced[cell].append(neighbor)
                    forced[neighbor].append(cell)

        seen = set()
        for cell, domain in enumerate(current):
            if not domain or cell in seen:
                continue
            component, stack = [], [cell]
            while stack:
                node = stack.pop()
                if node in seen:
                    continue
                seen.add(node)
                component.append(node)
                stack.extend(forced[node])
            if all(len(forced[node]) == 2 for node in component):
                return len(component) == pipe_count
        return None

    def search(current: list[int], queue: list[tuple[int, int]]) -> list[int] | None:
        if not propagate(current, queue):
            return None
        status = loop_status(current)
        if status is not None:
            return current if status else None

        cell = min(
            (i for i, domain in enumerate(current) if domain.bit_count() > 1),
            key=lambda i: current[i].bit_count(),
            default=-1,
        )
        if cell < 0:
            return None

        for shape in range(shape_count):
            option = 1 << shape
            if not current[cell] & option:
                continue
            branch = current[:]
            branch[cell] = option
            branch_queue = [
                (neighbor, OPPOSITE[direction])
                for direction, neighbor in enumerate(neighbors[cell])
                if neighbor is not None
            ]
            solution = search(branch, branch_queue)
            if solution is not None:
                return solution
        return None

    initial_queue = [
        (cell, direction)
        for cell, domain in enumerate(domains)
        if domain
        for direction in range(4)
    ]
    solution = search(domains, initial_queue)
    if solution is None:
        raise ValueError("No single connected circuit matches the board")

    solved = [row[:] for row in board]
    for cell, domain in enumerate(solution):
        if domain:
            solved[cell // width][cell % width] = SHAPE_NAMES[domain.bit_length() - 1]
    return solved


def run_round(board: Board, empty: set[Coord]) -> set[Coord]:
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

        board[coord[1]][coord[0]] = char

    return new_empty


def get_char(board: Board, x: int, y: int) -> str | None:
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
