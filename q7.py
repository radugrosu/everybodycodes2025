from functools import cache
from pathlib import Path

import typer


def parse_inputs(inputs: str) -> tuple[list[str], dict[str, set[str]]]:
    names, rules = inputs.split("\n\n")
    rule_map: dict[str, set[str]] = {}
    for rule in rules.splitlines():
        key, values = rule.split(" > ")
        rule_map[key] = set(values.split(","))
    return names.split(","), rule_map


def is_valid(name: str, rules: dict[str, set[str]]) -> bool:
    for a, b in zip(name, name[1:]):
        if a not in rules or b not in rules[a]:
            return False
    return True


def solve1(names: list[str], rules: dict[str, set[str]]) -> str:
    for name in names:
        if is_valid(name, rules):
            return name
    raise ValueError


def solve2(names: list[str], rules: dict[str, set[str]]) -> int:
    valid = 0
    for i, name in enumerate(names, 1):
        if is_valid(name, rules):
            valid += i
    return valid


def solve3(names: list[str], rules: dict[str, set[str]]) -> int:
    total = 0
    names.sort()
    accepted: list[str] = []
    for i, name in enumerate(names):
        if is_valid(name, rules):
            if i == 0 or not any(name.startswith(prev) for prev in accepted):
                total += count_names(name[-1], rules, 7 - len(name), 11 - len(name))
                accepted.append(name)
    return total


def count_names(
    last: str, rules: dict[str, set[str]], min_len: int, max_len: int
) -> int:
    @cache
    def search(last: str, length: int) -> int:
        if length > max_len:
            return 0
        count = 1 if min_len <= length <= max_len else 0
        for letter in rules.get(last, []):
            count += search(letter, length + 1)
        return count

    return search(last, 0)


def test1():
    inputs = Path("data/q7/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(*parsed)
    expected = "Oroneth"
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q7/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(*parsed)
    expected = 23
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q7/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(*parsed)
    expected = 25
    assert actual == expected, f"{actual=}, {expected=}"


def test31():
    inputs = Path("data/q7/test31").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(*parsed)
    expected = 1154
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q7/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs(inputs)
        print(solve1(*parsed))
    elif part == 2:
        parsed = parse_inputs(inputs)
        print(solve2(*parsed))
    elif part == 3:
        parsed = parse_inputs(inputs)
        print(solve3(*parsed))


if __name__ == "__main__":
    typer.run(main)
