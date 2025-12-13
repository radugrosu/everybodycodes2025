from collections.abc import Iterable
from functools import cache
from pathlib import Path
from typing import TypeAlias

import typer


def parse_inputs(inputs: str) -> list[list[str]]:
    out: list[list[str]] = []
    for line in inputs.strip().splitlines():
        row = list(line)
        out.append(row)
    return out


def get_next_pos(r: int, c: int) -> Iterable[tuple[int, int]]:
    for dr, dc in ((0, 1), (0, -1), (-1, 0), (1, 0)):
        nr, nc = r + 2 * dr, c + 2 * dc
        if dr == 0:
            yield nr - 1, nc
            yield nr + 1, nc
        else:
            yield nr, nc - 1
            yield nr, nc + 1


def solve1(grid: list[list[str]], max_steps: int = 4) -> int:
    total = 0

    def jump_from(r: int, c: int, left: int):
        nonlocal total
        if left == 0:
            return
        for nr, nc in get_next_pos(r, c):
            if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                if grid[nr][nc] == "S":
                    total += 1
                    grid[nr][nc] = "."
                jump_from(nr, nc, left - 1)

    start = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "D":
                start = r, c
    assert start
    jump_from(*start, max_steps)
    return total


def solve2(grid: list[list[str]], rounds: int = 20):
    R, C = len(grid), len(grid[0])
    sheep = {(r, c) for r in range(R) for c in range(C) if grid[r][c] == "S"}
    hide = {(r, c) for r in range(R) for c in range(C) if grid[r][c] == "#"}
    start = next(
        ((r, c) for r in range(R) for c in range(C) if grid[r][c] == "D"), None
    )
    assert start is not None

    frontier = {start}
    eaten = 0

    for _ in range(rounds):
        nxt: set[tuple[int, int]] = set()
        for r, c in frontier:
            for nr, nc in get_next_pos(r, c):
                if 0 <= nr < R and 0 <= nc < C:
                    nxt.add((nr, nc))
        frontier = nxt
        edible = frontier - hide
        hit = sheep & edible
        round_total = len(hit)
        sheep -= hit

        sheep = {(r + 1, c) for (r, c) in sheep if r + 1 < R}

        hit = sheep & edible
        round_total += len(hit)
        sheep -= hit
        eaten += round_total

    return eaten


Pos: TypeAlias = tuple[int, int]


def can_strike(pos: Pos, other: Pos) -> bool:
    a, b = pos
    p, q = other
    rdif = abs(a - p)
    cdif = abs(b - q)
    return (rdif == 2 and cdif == 1) or (rdif == 1 and cdif == 2)


def solve3(grid: list[list[str]]) -> int:
    R, C = len(grid), len(grid[0])
    sheep: list[Pos] = []
    shelter: set[Pos] = set()
    dragon = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                sheep.append((r, c))
            elif ch == "#":
                shelter.add((r, c))
            elif ch == "D":
                dragon = (r, c)
    assert dragon

    def is_valid(r: int, c: int) -> bool:
        return 0 <= r < R and 0 <= c < C

    @cache
    def count_paths(sheep: tuple[Pos, ...], dragon: Pos, dragon_moves: bool) -> int:
        count = 0
        if dragon_moves:
            assert sheep
            for pos in get_next_pos(*dragon):
                if is_valid(*pos):
                    next_sheep = tuple(p for p in sheep if p != pos or p in shelter)
                    count += count_paths(next_sheep, pos, not dragon_moves)
        else:
            if not sheep:
                return 1
            moved = False
            for i in range(len(sheep)):
                r, c = sheep[i]
                if r == R - 1:
                    moved = True
                elif (r + 1, c) in shelter or dragon != (r + 1, c):
                    moved = True
                    next_sheep = (*sheep[:i], (r + 1, c), *sheep[i + 1 :])
                    count += count_paths(next_sheep, dragon, not dragon_moves)
            if not moved:
                count += count_paths(sheep, dragon, not dragon_moves)
        return count

    return count_paths(tuple(sheep), dragon, False)


def test1():
    inputs = Path("data/q10/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed, 3)
    expected = 27
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q10/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed, 3)
    expected = 27
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q10/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed)
    expected = 15
    assert actual == expected, f"{actual=}, {expected=}"


def test31():
    inputs = Path("data/q10/test31").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed)
    expected = 8
    assert actual == expected, f"{actual=}, {expected=}"


#
#
# def test32():
#     inputs = Path("data/q10/test32").read_text()
#     parsed = parse_inputs(inputs)
#     actual = solve3(parsed)
#     expected = 44
#     assert actual == expected, f"{actual=}, {expected=}"

#
# def test33():
#     inputs = Path("data/q10/test32").read_text()
#     parsed = parse_inputs(inputs)
#     actual = solve3(parsed)
#     expected = 4406
#     assert actual == expected, f"{actual=}, {expected=}"
#


def main(part: int):
    inputs = Path(f"data/q10/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
