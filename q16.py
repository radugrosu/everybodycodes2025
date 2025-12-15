from pathlib import Path

import typer


def parse_inputs1(inputs: str) -> list[int]:
    return [int(item) for item in inputs.strip().split(",")]


def solve1(numbers: list[int]) -> int:
    grid = [[0] * 90 for _ in range(len(numbers))]
    for skip in numbers:
        for pos in range(skip - 1, 90, skip):
            for r in range(len(grid)):
                if grid[r][pos] == 0:
                    grid[r][pos] = 1
                    break
    return sum(i for row in grid for i in row)


def solve2(numbers: list[int]) -> int:
    known: set[int] = set()
    for i, num in enumerate(numbers, 1):
        # num number of numbers divide i
        for k in known:
            if i % k == 0:
                num -= 1
        if num:
            assert num == 1
            known.add(i)
    total = 1
    for num in known:
        total *= num
    return total


def solve3(pattern: list[int]) -> int:
    known: set[int] = set()
    for i, num in enumerate(pattern, 1):
        # num number of numbers divide i
        for k in known:
            if i % k == 0:
                num -= 1
        if num:
            assert num == 1
            known.add(i)
    numbers = sorted(known)
    max_blocks = 202520252025000
    num_blocks = 0
    wlen = 10
    while num_blocks < max_blocks:
        used = sum(wlen // n for n in numbers)
        if used > max_blocks:
            break
        else:
            num_blocks = used
        wlen *= 2
    lo, hi = wlen // 2, wlen
    bmid = 0
    while lo < hi:
        mid = lo + (hi - lo) // 2
        bmid = sum(mid // n for n in numbers)
        if bmid < max_blocks:
            lo = mid + 1
        else:
            hi = mid
    if bmid == max_blocks:
        return lo
    else:
        return lo - 1


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(parsed)
    expected = 193
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve2(parsed)
    expected = 270
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve3(parsed)
    expected = 94439495762954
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
