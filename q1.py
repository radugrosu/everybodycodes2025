from pathlib import Path


def parse_inputs(inputs: str) -> tuple[list[str], list[int]]:
    names, instructions = inputs.strip().split("\n\n")
    jumps = [int(i[1:]) * (1 if i[0] == "R" else -1) for i in instructions.split(",")]
    return names.split(","), jumps


def solve1(names: list[str], jumps: list[int]) -> str:
    pos = 0
    n = len(names)
    for jump in jumps:
        pos += jump
        if pos < 0:
            pos = 0
        if pos >= n:
            pos = n - 1
    return names[pos]


def test1():
    inputs = Path("data/q1/test").read_text()
    names, jumps = parse_inputs(inputs)
    actual = solve1(names, jumps)
    expected = "Fyrryn"
    assert actual == expected, f"{actual=}, {expected=}"


def solve2(names: list[str], jumps: list[int]) -> str:
    pos = 0
    n = len(names)
    for jump in jumps:
        pos += jump
        pos %= n
    return names[pos]


def test2():
    inputs = Path("data/q1/test").read_text()
    names, jumps = parse_inputs(inputs)
    actual = solve2(names, jumps)
    expected = "Elarzris"
    assert actual == expected, f"{actual=}, {expected=}"


def solve3(names: list[str], jumps: list[int]) -> str:
    n = len(names)
    for jump in jumps:
        pos = jump % n
        names[pos], names[0] = names[0], names[pos]
    return names[0]


def test3():
    inputs = Path("data/q1/test3").read_text()
    names, jumps = parse_inputs(inputs)
    actual = solve3(names, jumps)
    expected = "Drakzyph"
    assert actual == expected, f"{actual=}, {expected=}"


def main():
    inputs = Path("data/q1/input1").read_text()
    names, jumps = parse_inputs(inputs)
    name = solve1(names, jumps)
    print(name)

    inputs = Path("data/q1/input2").read_text()
    names, jumps = parse_inputs(inputs)
    name = solve2(names, jumps)
    print(name)

    inputs = Path("data/q1/input3").read_text()
    names, jumps = parse_inputs(inputs)
    name = solve3(names, jumps)
    print(name)


if __name__ == "__main__":
    main()
