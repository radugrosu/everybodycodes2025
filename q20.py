from collections import deque
from pathlib import Path
from typing import TypeAlias
from colorama import Fore, Back, Style
import typer
from typer.colors import BLUE, GREEN

Pos: TypeAlias = tuple[int, int]


def parse_inputs(inputs: str) -> list[list[str]]:
    return [list(line) for line in inputs.splitlines()]


def solve1(grid: list[list[str]]) -> int:
    total = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "T":
                left = c > 0 and row[c - 1] == "T"
                is_base_up = (r % 2 == 1 and c % 2 == 1) or (r % 2 == 0 and c % 2 == 0)
                up = r > 0 and is_base_up and grid[r - 1][c] == "T"
                total += left + up
    return total


def solve2(grid: list[list[str]]) -> int:
    S = next(
        iter(
            (r, c)
            for r, row in enumerate(grid)
            for c, ch in enumerate(row)
            if ch == "S"
        )
    )
    queue = deque([(0, S)])
    seen = {S}
    parents = {}
    while queue:
        steps, pos = queue.popleft()
        r, c = pos
        if grid[r][c] == "E":
            return steps
        is_base_up = (r % 2 == 1 and c % 2 == 1) or (r % 2 == 0 and c % 2 == 0)
        if is_base_up:
            nr, nc = r - 1, c
            if nr >= 0 and (nr, nc) not in seen and grid[nr][nc] in "TE":
                seen.add((nr, nc))
                parents[nr, nc] = r, c
                queue.append((steps + 1, (nr, nc)))
        else:
            nr, nc = r + 1, c
            if nr < len(grid) and (nr, nc) not in seen and grid[nr][nc] in "TE":
                seen.add((nr, nc))
                parents[nr, nc] = r, c
                queue.append((steps + 1, (nr, nc)))
        for dc in (-1, 1):
            nr, nc = r, c + dc
            if (
                (nr, nc) in seen
                or nc < 0
                or nc >= len(grid[0])
                or grid[nr][nc] not in "TE"
            ):
                continue
            seen.add((nr, nc))
            parents[nr, nc] = r, c
            queue.append((steps + 1, (nr, nc)))
    raise ValueError("No solution found")


def rotate(grid: list[list[str]]) -> list[list[str]]:
    rotated = [["."] * len(grid[0]) for _ in range(len(grid))]
    pivot = len(grid) - 1, len(grid[0]) // 2
    sr, sc = pivot
    dr, dc = 0, 0
    k = 1
    for i in range(1, len(grid) + 1):
        rotated[dr][dc] = grid[sr][sc]
        for _ in range(len(grid) - k):
            sr -= 1
            dc += 1
            rotated[dr][dc] = grid[sr][sc]
            sc -= 1
            dc += 1
            rotated[dr][dc] = grid[sr][sc]
        sr, sc = pivot[0] - i, pivot[1] + i
        dr += 1
        dc = i
        k += 1
    return rotated


def solve3(grid: list[list[str]], debug: bool = False) -> int:
    rot = rotate(grid)
    grids = [grid, rot, rotate(rot)]
    if debug:
        for a, b, c in zip(*grids):
            print("".join(a), " ", "".join(b), " ", "".join(c))

    S = next(
        iter(
            (r, c)
            for r, row in enumerate(grid)
            for c, ch in enumerate(row)
            if ch == "S"
        )
    )
    queue = deque([(0, S)])
    seen = {(*S, 0)}
    parents = {}
    while queue:
        steps, pos = queue.popleft()
        gidx = (steps + 1) % 3
        grid = grids[gidx]
        r, c = pos
        if grids[steps % 3][r][c] == "E":
            if debug:
                path = {S: 0}
                cr, cc = pos
                s = steps % 3
                while grids[0][cr][cc] != "S":
                    path[cr, cc] = s
                    cr, cc, s = parents[cr, cc, s]

                def colour(ch: str, idx: int):
                    col = (
                        Fore.RED if idx == 0 else Fore.GREEN if idx == 1 else Fore.BLUE
                    )
                    return f"{col}{ch}{Style.RESET_ALL}"

                print(
                    "\n".join(
                        "".join(
                            ch if (r, c) not in path else colour(ch, path[r, c])
                            for c, ch in enumerate(row)
                        )
                        for r, row in enumerate(grids[0])
                    )
                )
            return steps

        # jump in place
        if (r, c, gidx) not in seen and grid[r][c] in "STE":
            parents[r, c, gidx] = r, c, steps % 3
            seen.add((r, c, gidx))
            queue.append((steps + 1, (r, c)))

        is_base_up = (r % 2 == 1 and c % 2 == 1) or (r % 2 == 0 and c % 2 == 0)
        if is_base_up:
            nr, nc = r - 1, c
            if nr >= 0 and (nr, nc, gidx) not in seen and grid[nr][nc] in "STE":
                seen.add((nr, nc, gidx))
                parents[nr, nc, gidx] = r, c, steps % 3
                queue.append((steps + 1, (nr, nc)))
        else:
            nr, nc = r + 1, c
            if nr < len(grid) and (nr, nc, gidx) not in seen and grid[nr][nc] in "STE":
                seen.add((nr, nc, gidx))
                parents[nr, nc, gidx] = r, c, steps % 3
                queue.append((steps + 1, (nr, nc)))
        for dc in (-1, 1):
            nr, nc = r, c + dc
            if (
                (nr, nc, gidx) in seen
                or nc < 0
                or nc >= len(grid[0])
                or grid[nr][nc] not in "STE"
            ):
                continue
            seen.add((nr, nc, gidx))
            parents[nr, nc, gidx] = r, c, steps % 3
            queue.append((steps + 1, (nr, nc)))
    raise ValueError("No solution found")


def test1(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve1(parsed)
    expected = 7
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve2(parsed)
    expected = 32
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs(test_input)
    actual = solve3(parsed)
    expected = 23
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
        print(solve3(parsed, True))


if __name__ == "__main__":
    typer.run(main)
