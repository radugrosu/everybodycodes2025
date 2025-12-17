import bisect
from collections import defaultdict
from functools import cache
import heapq
import math
from pathlib import Path
from typing import TypeAlias

import typer

Pos: TypeAlias = tuple[int, int]


def parse_inputs(inputs: str) -> list[list[int]]:
    return [[int(item) for item in line.split(",")] for line in inputs.splitlines()]


def solve1(coords: list[list[int]]):
    walls = set()
    openings = {}
    for x, h, w in coords:
        walls.add(x)
        openings[x] = h, h + w

    def is_open(x: int, y: int) -> bool:
        if x in walls:
            lo, hi = openings[x]
            return lo <= y < hi
        return True

    queue = [(0, 0, 0)]
    endx = coords[-1][0]
    seen = {(0, 0)}
    while queue:
        flaps, x, y = heapq.heappop(queue)
        if x == endx and is_open(x, y):
            return flaps
        for flap in [0, 1]:
            nxt = nx, ny = x + 1, y + (1 if flap else -1)
            if nx >= 0 and is_open(nx, ny) and nxt not in seen:
                seen.add(nxt)
                heapq.heappush(queue, (flaps + flap, nx, ny))
    raise ValueError("No path found")


def solve2(coords: list[list[int]]):
    walls = set()
    openings = defaultdict(list)
    for x, h, w in coords:
        walls.add(x)
        openings[x].append((h, h + w))

    def is_open(x: int, y: int) -> bool:
        if x in walls:
            for lo, hi in openings[x]:
                if lo <= y < hi:
                    return True
            return False
        return True

    queue = [(0, 0, 0)]
    endx = coords[-1][0]
    seen = {(0, 0)}
    while queue:
        flaps, x, y = heapq.heappop(queue)
        if x == endx and is_open(x, y):
            return flaps
        for flap in [0, 1]:
            nxt = nx, ny = x + 1, y + (1 if flap else -1)
            if nx >= 0 and is_open(nx, ny) and nxt not in seen:
                seen.add(nxt)
                heapq.heappush(queue, (flaps + flap, nx, ny))
    raise ValueError("No path found")


def solve1hn(coords: list[list[int]]) -> int:
    x, y = 0, 0
    total = 0
    for i, (nx, nh, nw) in enumerate(coords):
        miny = 0  # min height that needs to be achieved at the next wall
        for cx, ch, _ in coords[i:]:
            miny = max(miny, ch - (cx - nx))
        dy = miny - y
        dx = nx - x
        flaps = math.ceil((dx + dy) / 2)
        total += flaps
        y += flaps - (dx - flaps)
        assert nh <= y < nh + nw
        x = nx
    return total


def solve3(coords: list[list[int]]) -> int:
    walls: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for x, h, w in coords:
        walls[x].append((h, w))

    positions = sorted(p for p in walls)

    @cache
    def solve(pos: int, height: int) -> int | float:
        idx = bisect.bisect_right(positions, pos)
        future_x = positions[idx:]
        if not future_x:
            return 0
        next_x, *future_x = future_x
        best = float("inf")
        miny, maxy = float("inf"), 0
        for fx in future_x:
            lh, _ = min(walls[fx])
            hh, hw = max(walls[fx])
            miny = max(miny, lh - (fx - next_x))
            maxy = min(maxy, hh + hw - 1 + (fx - next_x))
        for h, w in walls[next_x]:
            dx = next_x - pos
            dy = min(miny, h) - height
            minflaps = max(0, math.ceil((dx + dy) / 2))

            dy = max(maxy, h + w - 1) - height
            maxflaps = max(0, (dx + dy) // 2)

            for flaps in range(minflaps, maxflaps + 1):
                next_height = height + flaps - (next_x - pos - flaps)
                best = min(best, flaps + solve(next_x, next_height))
        return best

    solution = solve(0, 0)
    return solution  # pyright: ignore[reportReturnType]


def test1(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve3(parsed)
    expected = 24
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve3(parsed)
    expected = 22
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs(inputs)
        print(solve3(parsed))
    elif part == 3:
        parsed = parse_inputs(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
