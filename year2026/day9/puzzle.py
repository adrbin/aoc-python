type Coord = tuple[int, int]
type Board = list[list[str]]

VALID_UP = ["F", "|", "7"]
VALID_DOWN = ["L", "|", "J"]
VALID_LEFT = ["F", "-", "L"]
VALID_RIGHT = ["7", "-", "J"]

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

    print_board(board)

    print_time = calculate_print_time(board)

    return print_time


def part2(lines: list[str]) -> int:
    return 0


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
