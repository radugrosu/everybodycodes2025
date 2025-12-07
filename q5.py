from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[int]:
    inputs = inputs.strip()
    return [int(item) for item in inputs[inputs.find(":") + 1 :].split(",")]


def compute_quality(numbers: list[int]) -> int:
    fishbone: list[list[int | None]] = [[None, None, None]]
    for number in numbers:
        for row in fishbone:
            if row[1] is None:
                row[1] = number
                break
            elif number < row[1] and row[0] is None:
                row[0] = number
                break
            elif number > row[1] and row[2] is None:
                row[2] = number
                break
            else:
                continue
        else:
            fishbone.append([None, number, None])
    return int("".join(str(item[1]) for item in fishbone))


def solve1(numbers: list[int]) -> int:
    return compute_quality(numbers)


def parse_inputs2(inputs: str) -> list[list[int]]:
    return [parse_inputs(line) for line in inputs.strip().splitlines()]


def parse_inputs3(inputs: str) -> list[tuple[int, list[int]]]:
    return [
        (int(line[: line.find(":")]), parse_inputs(line))
        for line in inputs.strip().splitlines()
    ]


def solve2(swords: list[list[int]]) -> int:
    qualities = [compute_quality(numbers) for numbers in swords]
    return max(qualities) - min(qualities)


def compute_quality2(sid: int, numbers: list[int]) -> tuple[int, tuple[int, ...], int]:
    fishbone: list[list[int | None]] = [[None, None, None]]
    for number in numbers:
        for row in fishbone:
            if row[1] is None:
                row[1] = number
                break
            elif number < row[1] and row[0] is None:
                row[0] = number
                break
            elif number > row[1] and row[2] is None:
                row[2] = number
                break
            else:
                continue
        else:
            fishbone.append([None, number, None])
    quality = int("".join(str(item[1]) for item in fishbone))
    nums = [int("".join("" if n is None else str(n) for n in row)) for row in fishbone]
    return quality, tuple(nums), sid


def solve3(swords: list[tuple[int, list[int]]]) -> int:
    total = 0
    for i, (*_, sid) in enumerate(
        sorted([compute_quality2(*numbers) for numbers in swords], reverse=True),
        start=1,
    ):
        total += i * sid
    return total


def test1():
    inputs = Path("data/q5/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 581078
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q5/test2").read_text()
    parsed = parse_inputs2(inputs)
    actual = solve2(parsed)
    expected = 77053
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q5/test3").read_text()
    parsed = parse_inputs3(inputs)
    actual = solve3(parsed)
    expected = 260
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q5/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(parsed))
    elif part == 2:
        parsed = parse_inputs2(inputs)
        print(solve2(parsed))
    elif part == 3:
        parsed = parse_inputs3(inputs)
        print(solve3(parsed))


if __name__ == "__main__":
    typer.run(main)
