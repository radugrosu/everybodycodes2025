from pathlib import Path

import typer


def parse_inputs1(inputs: str) -> list[list[str]]:
    return [list(line) for line in inputs.splitlines()]


def solve1(grid: list[list[str]], rounds: int = 10) -> int:
    total = 0
    for rnd in range(rounds):
        grid, active = evolve(grid)
        total += active
    return total


def evolve(grid: list[list[str]]) -> tuple[list[list[str]], int]:
    R, C = len(grid), len(grid[0])
    g: list[list[str]] = []
    total = 0
    for r, row in enumerate(grid):
        next_row: list[str] = []
        for c, ch in enumerate(row):
            count = 0
            for nr, nc in [
                (r - 1, c - 1),
                (r + 1, c + 1),
                (r + 1, c - 1),
                (r - 1, c + 1),
            ]:
                if 0 <= nr < R and 0 <= nc < C:
                    if grid[nr][nc] == "#":
                        count += 1
            match (ch, count % 2):
                case ("#", 0):
                    next_row.append(".")
                case ("#", 1):
                    next_row.append("#")
                    total += 1
                case (".", 0):
                    next_row.append("#")
                    total += 1
                case _:
                    next_row.append(".")
        g.append(next_row)
    return g, total


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(parsed, 10)
    expected = 200
    assert actual == expected, f"{actual=}, {expected=}"


def solve3(pattern: list[list[str]]) -> int:
    grid = [["."] * 34 for _ in range(34)]
    ro, co = (34 - len(pattern)) // 2, (34 - len(pattern[0])) // 2

    def check() -> bool:
        for r, row in enumerate(pattern):
            for c, ch in enumerate(row):
                if grid[r + ro][c + co] != ch:
                    return False
        return True

    prev = None
    deltas: set[tuple[int, int]] = set()
    num_iters = 0
    total_active = 0
    period = 0
    while True:
        grid, active = evolve(grid)
        if check():
            if prev:
                delta = num_iters - prev
                if (delta, active) not in deltas:
                    deltas.add((delta, active))
                    period += delta
                    total_active += active
                else:
                    break
            prev = num_iters
        num_iters += 1
    rounds = 1_000_000_000
    mul, rounds = divmod(rounds, period)
    total = 0
    total = total_active * mul
    grid = [["."] * 34 for _ in range(34)]
    for _ in range(rounds):
        grid, active = evolve(grid)
        if check():
            total += active
    return total


def test3(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve3(parsed)
    expected = 278388552
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed, 2025))
    elif part == 3:
        parsed = parse_inputs1(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
