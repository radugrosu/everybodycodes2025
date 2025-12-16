import heapq
from pathlib import Path
from typing import TypeAlias

import typer

Pos: TypeAlias = tuple[int, int]


def parse_int(i: str) -> int:
    return 0 if i == "@" else 0 if i == "S" else int(i)


def parse_inputs1(inputs: str) -> list[list[int]]:
    return [list(map(parse_int, line)) for line in inputs.splitlines()]


OFFSETS = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]


def solve1(grid: list[list[int]], radius: int = 10) -> int:
    R, C = len(grid), len(grid[0])
    rs, cs = R // 2, C // 2
    assert grid[rs][cs] == 0
    total = 0
    radius2 = radius * radius
    for r, row in enumerate(grid):
        for c, num in enumerate(row):
            dr, dc = (rs - r), (cs - c)
            if dr * dr + dc * dc <= radius2:
                total += num
    return total


def solve2(grid: list[list[int]]) -> int:
    R, C = len(grid), len(grid[0])
    rs, cs = R // 2, C // 2
    assert grid[rs][cs] == 0
    total = 0
    queue = [(rs, cs)]
    seen = {(rs, cs)}
    best = 0
    best_radius = 0
    d = 0
    while queue:
        nxt: list[tuple[int, int]] = []
        total = 0
        for _ in range(len(queue)):
            r, c = queue.pop()
            total += grid[r][c]
            for dr, dc in OFFSETS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < R
                    and 0 <= nc < C
                    and (nr, nc) not in seen
                    and (nr - rs) * (nr - rs) + (nc - cs) * (nc - cs)
                    <= (d + 1) * (d + 1)
                ):
                    seen.add((nr, nc))
                    nxt.append((nr, nc))
        queue = nxt
        if total > best:
            best = total
            best_radius = d
        d += 1
    return best * best_radius


def solve3(grid: list[list[int]]) -> int:
    maxr, maxc = len(grid), len(grid[0])
    C = maxr // 2, maxc // 2
    S = next(
        iter(
            (r, c)
            for r, row in enumerate(grid)
            for c, v in enumerate(row)
            if v == 0 and (r, c) != C
        )
    )
    best = float("inf")
    best_radius = 0
    for min_radius in range(1, maxr // 2):
        dest = {(r, C[1]) for r in range(C[0] + 1, maxr)}
        if solutions := solve(grid, S, C, min_radius, dest):
            for seconds, pos in solutions:
                if solutions2 := solve(grid, pos, C, min_radius, {S}):
                    for seconds2, _ in solutions2:
                        total = seconds + seconds2
                        lava = total // 30
                        if min_radius >= lava:
                            if best > total:
                                best = total
                                best_radius = min_radius
    assert best < float("inf")
    return int(best) * best_radius


def calc_d2(a: Pos, b: Pos) -> int:
    dr = a[0] - b[0]
    dc = a[1] - b[1]
    return dr * dr + dc * dc


OFFSETS2 = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def solve(
    grid: list[list[int]], S: Pos, C: Pos, radius: int, destination: set[Pos]
) -> list[tuple[int, Pos]]:
    maxr, maxc = len(grid), len(grid[0])
    heap: list[tuple[int, Pos]] = [(0, S)]
    seen: dict[Pos, int] = {S: 0}
    parents: dict[Pos, Pos] = {}
    out: list[tuple[int, Pos]] = []
    while heap:
        plen, pos = heapq.heappop(heap)
        if pos in destination:
            out.append((plen, pos))
        r, c = pos
        for dr, dc in OFFSETS2:
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < maxr
                and 0 <= nc < maxc
                and (nlen := plen + grid[nr][nc]) < seen.get((nr, nc), float("inf"))
                and (nc <= C[1] if len(destination) > 1 else (nc >= C[1] or nr < C[0]))
                and calc_d2((nr, nc), C) > radius * radius
            ):
                seen[nr, nc] = nlen
                parents[nr, nc] = pos
                heapq.heappush(
                    heap,
                    (
                        nlen,
                        (nr, nc),
                    ),
                )
    return out


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(parsed)
    expected = 1573
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve2(parsed)
    expected = 1090
    assert actual == expected, f"{actual=}, {expected=}"


def test31(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve3(parsed)
    expected = 592
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve3(parsed)
    expected = 3180
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs1(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs1(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
