from collections import defaultdict, deque
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal, TypedDict

from z3 import Real, Solver, sat

Kind = Literal["at", "between", "relative"]
# Instruction = TypedDict("Instruction", {"kind": Kind, "operands": Sequence[str | int]})
type Coords = tuple[int, int]
Locations = dict[str, Coords]

@dataclass(frozen=True)
class Instruction:
    kind: Kind
    operands: Sequence[str | int]

Instructions = dict[str, list[Instruction]]

def part1(lines: list[str]) -> str:
    instructionsDict = build_instructions(lines)
    locations: Locations = {}
    location = get_locations(instructionsDict, locations, "SHOVEL")
    return f"{location[0]},{location[1]}"


def part2(lines: list[str]) -> str:
    instructions_by_location = build_instructions(lines)
    neighbors: dict[str, set[str]] = defaultdict(set)
    for location, instructions in instructions_by_location.items():
        for instruction in instructions:
            if instruction.kind == "between":
                first, second = map(str, instruction.operands)
                neighbors[location].update((first, second))
                neighbors[first].add(location)
                neighbors[second].add(location)
            elif instruction.kind == "relative":
                base = str(instruction.operands[2])
                neighbors[location].add(base)
                neighbors[base].add(location)

    component = {"X"}
    queue = deque(component)
    while queue:
        location = queue.popleft()
        for neighbor in neighbors[location] - component:
            component.add(neighbor)
            queue.append(neighbor)

    variables: dict[str, tuple] = {}

    def coords(location: str):
        if location not in variables:
            variables[location] = (Real(f"{location}_x"), Real(f"{location}_y"))
        return variables[location]

    solver = Solver()
    for location, instructions in instructions_by_location.items():
        if location not in component:
            continue
        x, y = coords(location)
        for instruction in instructions:
            if instruction.kind == "at":
                solver.add(x == instruction.operands[0], y == instruction.operands[1])
            elif instruction.kind == "between":
                first_x, first_y = coords(str(instruction.operands[0]))
                second_x, second_y = coords(str(instruction.operands[1]))
                solver.add(2 * x == first_x + second_x, 2 * y == first_y + second_y)
            else:
                base_x, base_y = coords(str(instruction.operands[2]))
                solver.add(
                    x == base_x + int(instruction.operands[0]),
                    y == base_y + int(instruction.operands[1]),
                )

    if solver.check() != sat:
        raise ValueError("The instructions for X are inconsistent")

    x, y = coords("X")
    model = solver.model()
    x_value, y_value = model.eval(x), model.eval(y)
    solver.add((x != x_value) | (y != y_value))
    if solver.check() != sat:
        return f"{x_value},{y_value}"
    raise ValueError("The instructions do not uniquely determine X")


def build_instructions(lines: list[str]) -> Instructions:
    instructionsDict: Instructions = {}
    for line in lines:
        location, instruction_text = line.split(" is ")
        instruction: Instruction | None = None
        if instruction_text.startswith("at "):
            instruction = Instruction("at", [int(op) for op in instruction_text[len("at ") :].split(",")])
        elif instruction_text.startswith("between "):
            operands = [location2.strip() for location2 in instruction_text[len("between") :].split(" and ")]
            instruction = Instruction("between", operands)
        else:
            coords_text, location2 = instruction_text.split(" from ")
            coords = [int(coord) for coord in coords_text.split(",")]
            instruction = Instruction("relative", coords + [location2.strip()])
        if not location in instructionsDict:
            instructionsDict[location] = []
        instructionsDict[location].append(instruction)
    return instructionsDict

def get_locations(instructionsDict: Instructions, locations: Locations, location: str) -> Coords:
    if location in locations:
        return locations[location]
    
    instructions = instructionsDict[location]
    coords: Coords | None = None
    for instruction in instructions:
        if instruction.kind == "at":
            coords = (int(instruction.operands[0]), int(instruction.operands[1]))
        elif instruction.kind == "between":
            if "X" in instruction.operands:
                continue
            location1 = get_locations(instructionsDict, locations, str(instruction.operands[0]))
            location2 = get_locations(instructionsDict, locations, str(instruction.operands[1]))
            coords = ((location1[0] + location2[0]) // 2, (location1[1] + location2[1]) // 2)
        else:
            location1 = get_locations(instructionsDict, locations, str(instruction.operands[2]))
            coords = (location1[0] + int(instruction.operands[0]), location1[1] + int(instruction.operands[1]))

    if coords is None:
        raise ValueError("Coords is not assigned")

    locations[location] = coords
    return coords



if __name__ == "__main__":
    from utils.utils import run

    run(part1, lambda _: "", input_file="input_sample.txt")
    run(part1, part2, input_file="input.txt")
