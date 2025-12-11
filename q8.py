from collections import defaultdict
from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[int]:
    return list(map(int, inputs.strip().split(",")))


def solve1(pins: list[int], num_pins: int = 32) -> int:
    total = 0
    for p1, p2 in zip(pins, pins[1:]):
        if abs(p1 - p2) == num_pins // 2:
            total += 1
    return total


def solve2(pins: list[int], num_pins: int = 256) -> int:
    total = 0
    threads: set[tuple[int, int]] = set()
    for p1, p2 in zip(pins, pins[1:]):
        p1, p2 = min(p1, p2), max(p1, p2)
        for m in range(p1 + 1, p2):
            for n in range(p2 + 1, num_pins + 1):
                if (m, n) in threads:
                    total += 1
            for n in range(1, p1):
                if (n, m) in threads:
                    total += 1
        thread = p1, p2
        threads.add(thread)
    return total


def solve3(pins: list[int], num_pins: int = 256) -> int:
    threads: dict[tuple[int, int], int] = defaultdict(int)
    for p1, p2 in zip(pins, pins[1:]):
        p1, p2 = min(p1, p2), max(p1, p2)
        thread = p1, p2
        threads[thread] += 1
    best = 0
    for i in range(1, num_pins + 1):
        for j in range(i + 2, i + num_pins + 1):
            j = (j - 1) % num_pins + 1
            i, j = min(i, j), max(i, j)
            total = 0
            for (a, b), count in threads.items():
                if (
                    ((i < b < j) and ((a < i) or (a > j)))
                    or ((b > j) and (i < a < j))
                    or (a == i and b == j)
                ):
                    total += count
            best = max(best, total)
    return best


def solve3diffarray(pins: list[int], num_pins: int = 256) -> int:
    cuts = [[0] * num_pins for _ in range(num_pins)]

    def add_cuts(r1: int, c1: int, r2: int, c2: int):
        if r1 < 1 or r1 > num_pins or c1 < 1 or c1 > num_pins:
            return

        cuts[r1 - 1][c1 - 1] += 1
        if c2 < num_pins:
            cuts[r1 - 1][c2] -= 1
        if r2 < num_pins:
            cuts[r2][c1 - 1] -= 1
        if r2 < num_pins and c2 < num_pins:
            cuts[r2][c2] += 1

    for p1, p2 in zip(pins, pins[1:]):
        p1, p2 = min(p1, p2), max(p1, p2)
        add_cuts(p1 + 1, p2 + 1, p2 - 1, num_pins)
        add_cuts(1, p1 + 1, p1 - 1, p2 - 1)
        add_cuts(p1, p2, p1, p2)

    for r in range(1, num_pins):
        for c in range(num_pins):
            cuts[r][c] += cuts[r - 1][c]

    for r in range(num_pins):
        for c in range(1, num_pins):
            cuts[r][c] += cuts[r][c - 1]

    return max(max(row) for row in cuts)


def test1():
    inputs = Path("data/q8/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed, 8)
    expected = 4
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q8/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed, 8)
    expected = 21
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q8/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed, 8)
    expected = 7
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q8/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs(inputs)
        # print(solve3(parsed))
        print(solve3diffarray(parsed))


if __name__ == "__main__":
    typer.run(main)
