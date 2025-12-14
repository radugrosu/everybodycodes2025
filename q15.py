from pathlib import Path
from typing import Literal, TypeAlias

import typer

Instruction: TypeAlias = tuple[Literal["R", "L"], int]
Pos: TypeAlias = tuple[int, int]


def parse_inputs1(inputs: str) -> list[Instruction]:
    instructions: list[Instruction] = []
    for item in inputs.split(","):
        direction = item[0]
        assert direction in ("L", "R")
        value = int(item[1:])
        instructions.append((direction, value))
    return instructions


def solve1(instructions: list[Instruction]) -> int:
    heading = 0
    offsets = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    start = current = 0, 0
    path: set[Pos] = {current}
    for d, value in instructions:
        heading += 1 if d == "R" else -1
        heading %= 4
        offset = offsets[heading]
        for _ in range(value):
            current = (current[0] + offset[0], current[1] + offset[1])
            path.add(current)
    minr = min(r for r, _ in path)
    maxr = max(r for r, _ in path)
    minc = min(c for _, c in path)
    maxc = max(c for _, c in path)
    queue = [(current, 0)]
    seen = {current}
    grid = [[" "] * (maxc - minc + 1) for _ in range(maxr - minr + 1)]
    for r, c in path:
        grid[r - minr][c - minc] = "#"
    grid[start[0] - minr][start[1] - minc] = "S"
    grid[current[0] - minr][current[1] - minc] = "E"
    while queue:
        nxt: list[tuple[Pos, int]] = []
        for _ in range(len(queue)):
            pos, steps = queue.pop()
            if pos == start:
                return steps
            r, c = pos
            for dr, dc in offsets:
                nr, nc = r + dr, c + dc
                if (
                    (nr, nc) not in seen
                    and minr <= nr <= maxr
                    and minc <= nc <= maxc
                    and ((nr, nc) not in path or (nr, nc) == start)
                ):
                    seen.add((nr, nc))
                    nxt.append(((nr, nc), steps + 1))
        queue = nxt
    raise ValueError("No path found")


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(parsed)
    expected = 16
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed))
    elif part == 3:
        parsed = parse_inputs1(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
