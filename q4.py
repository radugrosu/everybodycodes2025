from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[int]:
    return [int(item) for item in inputs.strip().splitlines()]


def solve1(gears: list[int]) -> int:
    return int(2025 * gears[0] / gears[-1])


def test1():
    inputs = Path("data/q4/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 32400
    assert actual == expected, f"{actual=}, {expected=}"

    inputs = Path("data/q4/test11").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 15888
    assert actual == expected, f"{actual=}, {expected=}"


def solve2(gears: list[int]) -> int:
    turns = 10000000000000 * gears[-1] / gears[0]
    if turns % 1 != 0:
        turns += 1
    return int(turns)


def test2():
    inputs = Path("data/q4/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 625000000000
    assert actual == expected, f"{actual=}, {expected=}"

    inputs = Path("data/q4/test11").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 1274509803922
    assert actual == expected, f"{actual=}, {expected=}"


def parse_inputs3(inputs: str) -> tuple[int, list[tuple[int, int]], int]:
    lines = inputs.strip().splitlines()
    first = int(lines[0])
    last = int(lines[-1])
    mid: list[tuple[int, int]] = []
    for line in lines[1:-1]:
        a, b = line.split("|")
        mid.append((int(a), int(b)))
    return first, mid, last


def solve3(first: int, gears: list[tuple[int, int]], last: int) -> int:
    multiplier = 100
    prev = first
    for left, right in gears:
        multiplier *= prev / left
        prev = right
    multiplier *= prev / last
    return int(multiplier)


def test3():
    inputs = Path("data/q4/test3").read_text()
    parsed = parse_inputs3(inputs)
    actual = solve3(*parsed)
    expected = 400
    assert actual == expected, f"{actual=}, {expected=}"

    inputs = Path("data/q4/test31").read_text()
    parsed = parse_inputs3(inputs)
    actual = solve3(*parsed)
    expected = 6818
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q4/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs3(inputs)
        print(solve3(*parsed))


if __name__ == "__main__":
    typer.run(main)
