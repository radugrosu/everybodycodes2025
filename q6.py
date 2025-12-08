from pathlib import Path

import typer


def parse_inputs(inputs: str) -> str:
    return inputs.strip()


def solve1(inputs: str) -> int:
    total_pairs = 0
    num_mentors = 0
    for c in inputs:
        if c == "A":
            num_mentors += 1
        elif c == "a":
            total_pairs += num_mentors
    return total_pairs


def solve2(inputs: str) -> int:
    total_pairs = [0, 0, 0]
    num_mentors = [0, 0, 0]
    mentors = "ABC"
    novices = "abc"
    for c in inputs:
        for i, mentor in enumerate(mentors):
            if c == mentor:
                num_mentors[i] += 1
                break
        else:
            for i, novice in enumerate(novices):
                if c == novice:
                    total_pairs[i] += num_mentors[i]
                    break
    return sum(total_pairs)


def solve3(inputs: str, repeat: int = 1000, window: int = 1000) -> int:
    n = len(inputs)
    N = n * repeat
    total_pairs = [0, 0, 0]
    num_mentors = [0, 0, 0]
    mentors = "ABC"
    novices = "abc"
    for hi in range(N + window):
        if hi < N:
            c = inputs[hi % n]
            for i, mentor in enumerate(mentors):
                if c == mentor:
                    num_mentors[i] += 1
                    break
        cx = hi - window
        if cx < 0:
            continue
        lx = cx - window - 1
        if lx >= 0:
            c = inputs[lx % n]
            for i, mentor in enumerate(mentors):
                if c == mentor:
                    num_mentors[i] -= 1
                    break
        c = inputs[cx % n]
        for i, novice in enumerate(novices):
            if c == novice:
                total_pairs[i] += num_mentors[i]
                # print(f"{hi=} {cx=} {lx=} {novice=}={num_mentors[i]}")
                break
    return sum(total_pairs)


def test1():
    inputs = Path("data/q6/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 5
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q6/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 11
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q6/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed, 2, 10)
    expected = 72
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q6/input{part}").read_text()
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
