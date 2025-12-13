from collections.abc import Iterable
from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[list[int]]:
    return [list(map(int, line)) for line in inputs.splitlines()]


def solve1(grid: list[list[int]]) -> int:
    R, C = len(grid), len(grid[0])
    start: tuple[int, int] = 0, 0
    frontier: list[tuple[int, int]] = [start]
    offsets: list[tuple[int, int]] = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    seen: set[tuple[int, int]] = {start}
    while frontier:
        r, c = frontier.pop()
        for dr, dc in offsets:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < R
                and 0 <= nc < C
                and (nr, nc) not in seen
                and grid[nr][nc] <= grid[r][c]
            ):
                seen.add((nr, nc))
                frontier.append((nr, nc))
    return len(seen)


def solve2(grid: list[list[int]]) -> int:
    R, C = len(grid), len(grid[0])
    frontier: list[tuple[int, int]] = [(0, 0), (R - 1, C - 1)]
    offsets: list[tuple[int, int]] = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    seen: set[tuple[int, int]] = set(frontier)
    while frontier:
        nxt: list[tuple[int, int]] = []
        for _ in range(len(frontier)):
            r, c = frontier.pop()
            for dr, dc in offsets:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < R
                    and 0 <= nc < C
                    and (nr, nc) not in seen
                    and grid[nr][nc] <= grid[r][c]
                ):
                    seen.add((nr, nc))
                    nxt.append((nr, nc))
        frontier = nxt
    return len(seen)


OFFSETS: list[tuple[int, int]] = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def get_neighbours(grid: list[list[int]], r: int, c: int) -> Iterable[tuple[int, int]]:
    R, C = len(grid), len(grid[0])
    for dr, dc in OFFSETS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C:
            yield nr, nc


def flood_from(
    grid: list[list[int]], r: int, c: int, global_seen: set[tuple[int, int]]
) -> set[tuple[int, int]]:
    R, C = len(grid), len(grid[0])
    frontier: list[tuple[int, int]] = [(r, c)]
    seen: set[tuple[int, int]] = set(frontier)
    while frontier:
        nxt: list[tuple[int, int]] = []
        for _ in range(len(frontier)):
            r, c = frontier.pop()
            for dr, dc in OFFSETS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < R
                    and 0 <= nc < C
                    and (nr, nc) not in seen
                    and (nr, nc) not in global_seen
                    and grid[nr][nc] <= grid[r][c]
                ):
                    seen.add((nr, nc))
                    nxt.append((nr, nc))
        frontier = nxt
    return seen


def flood(grid: list[list[int]], global_seen: set[tuple[int, int]]):
    max_size = 0
    best_start = 0, 0
    for r, row in enumerate(grid):
        for c, v in enumerate(row):
            if (r, c) in global_seen or any(
                grid[nr][nc] > v and (nr, nc) not in global_seen
                for nr, nc in get_neighbours(grid, r, c)
            ):
                continue
            seen = flood_from(grid, r, c, global_seen)
            if (size := len(seen)) > max_size:
                max_size = size
                best_start = r, c
    return flood_from(grid, *best_start, global_seen)


def solve3(grid: list[list[int]]) -> int:
    seen: set[tuple[int, int]] = set()
    total = 0
    for _ in range(3):
        flooded = flood(grid, seen)
        total += len(flooded)
        seen |= flooded

    return total


def test1(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve1(parsed)
    expected = 16
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve2(parsed)
    expected = 58
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve3(parsed)
    expected = 136
    assert actual == expected, f"{actual=}, {expected=}"


def test31(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve3(parsed)
    expected = 14
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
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
