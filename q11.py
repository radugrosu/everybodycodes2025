from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[int]:
    return [int(line) for line in inputs.splitlines()]


def phase1(birds: list[int]) -> bool:
    moved = False
    for i in range(len(birds) - 1):
        if birds[i + 1] < birds[i]:
            birds[i + 1] += 1
            birds[i] -= 1
            moved = True
    return not moved


def phase2(birds: list[int]) -> bool:
    moved = False
    for i in range(len(birds) - 1):
        if birds[i + 1] > birds[i]:
            birds[i + 1] -= 1
            birds[i] += 1
            moved = True
    return not moved


def solve1(birds: list[int], rounds: int = 10) -> int:
    turns = 0
    while turns < rounds:
        if phase1(birds):
            break
        else:
            turns += 1
    while turns < rounds:
        if phase2(birds):
            break
        else:
            turns += 1
    return sum(i * b for i, b in enumerate(birds, 1))


def solve2(birds: list[int]) -> int:
    turns = 0
    while True:
        if phase1(birds):
            break
        else:
            turns += 1
    while True:
        if phase2(birds):
            break
        else:
            turns += 1
    return turns


def solve3(birds: list[int]) -> int:
    assert birds == sorted(birds)
    avg = sum(birds) // len(birds)
    return sum(avg - b for b in birds if b < avg)


def test1():
    inputs = Path("data/q11/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 109
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q11/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 1579
    assert actual == expected, f"{actual=}, {expected=}"


def test21():
    inputs = Path("data/q11/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 11
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q11/input{part}").read_text()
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
