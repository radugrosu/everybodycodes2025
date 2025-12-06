from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[int]:
    return [int(item) for item in inputs.strip().split(",")]


def solve1(crates: list[int]) -> int:
    total = 0
    last = float("inf")
    for crate in sorted(crates, reverse=True):
        if crate < last:
            total += crate
            last = crate
    return total


def test1():
    inputs = Path("data/q3/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 29
    assert actual == expected, f"{actual=}, {expected=}"


def solve2(crates: list[int]) -> int:
    crates = sorted(crates)
    num_crates = 1
    last_crate = crates[0]
    total = last_crate
    i = 0
    while i < len(crates) and num_crates < 20:
        if crates[i] > last_crate:
            num_crates += 1
            last_crate = crates[i]
            total += crates[i]
        i += 1
    return total


def test2():
    inputs = Path("data/q3/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 781
    assert actual == expected, f"{actual=}, {expected=}"


def solve3(crates: list[int]) -> int:
    crates = sorted(crates)
    n = len(crates)
    used = 0
    remaining = range(1, n)
    last_idx = 0
    num_sets = 0
    while used < n:
        new_remaining: list[int] = []
        for i in remaining:
            if crates[i] > crates[last_idx]:
                last_idx = i
                used += 1
            else:
                new_remaining.append(i)
        num_sets += 1
        if new_remaining:
            last_idx = new_remaining[0]
            remaining = new_remaining[1:]
            if not remaining:
                used += 1
                num_sets += 1
                break
    return num_sets


def test3():
    inputs = Path("data/q3/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed)
    expected = 3
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q3/input{part}").read_text()
    parsed = parse_inputs(inputs)
    if part == 1:
        print(solve1(parsed))
    elif part == 2:
        print(solve2(parsed))
    elif part == 3:
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
