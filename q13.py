from bisect import bisect_right
from pathlib import Path

import typer


def parse_inputs1(inputs: str) -> list[int]:
    return [int(line) for line in inputs.splitlines()]


def solve1(numbers: list[int]) -> int:
    numbers = (
        [1]
        + [num for i, num in enumerate(numbers) if i % 2 == 0]
        + [num for i, num in enumerate(numbers) if i % 2 == 1][::-1]
    )
    return numbers[2025 % len(numbers)]


def parse_inputs2(inputs: str) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for line in inputs.splitlines():
        a, b = line.split("-")
        out.append((int(a), int(b)))
    return out


def solve2(ranges: list[tuple[int, int]]) -> int:
    front: list[int] = []
    back: list[int] = []
    for i, (a, b) in enumerate(ranges):
        if i % 2 == 0:
            front.extend(range(a, b + 1))
        else:
            back.extend(range(a, b + 1))
    numbers = [1, *front, *reversed(back)]
    return numbers[20252025 % len(numbers)]


def solve3(ranges: list[tuple[int, int]], mod: int = 202520252025) -> int:
    length = 1
    sizes = [1]
    tail: list[int] = []
    intervals = [(1, 1)]
    tail_intervals: list[tuple[int, int]] = []
    for i, (a, b) in enumerate(ranges):
        size = b - a + 1
        length += size
        if i % 2 == 0:
            sizes.append(size)
            intervals.append((a, b))
        else:
            tail.append(size)
            tail_intervals.append((b, a))
    sizes.extend(reversed(tail))
    intervals.extend(reversed(tail_intervals))
    idx = mod % length
    if idx == 0:
        return 1
    for i in range(1, len(sizes)):
        sizes[i] += sizes[i - 1]
    i = bisect_right(sizes, idx)
    k = idx - sizes[i - 1]
    a, b = intervals[i]
    if a < b:
        return a + k
    else:
        return a - k


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(parsed)
    expected = 67
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs2(test_input)
    actual = solve2(parsed)
    expected = 30
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs2(test_input)
    actual = solve3(parsed, 20252025)
    expected = 30
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs1(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs2(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs2(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
