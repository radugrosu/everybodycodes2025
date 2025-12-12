from collections import Counter
import itertools
from pathlib import Path

import typer


def parse_inputs(inputs: str) -> list[str]:
    out: list[str] = []
    for line in inputs.strip().splitlines():
        dna = line[line.find(":") + 1 :]
        out.append(dna)
    return out


def solve1(strands: list[str]) -> int:
    parents: set[int] = set()
    for a, b, c in zip(*strands[:3]):  # pyright: ignore[reportAny]
        if not (a == b == c):
            if a == b:
                parents.add(2)
            elif a == c:
                parents.add(1)
            else:
                parents.add(0)
        if len(parents) == 2:
            break
    mom, dad = parents
    (child,) = set(range(3)) - parents
    n1 = sum(1 for a, b in zip(strands[mom], strands[child]) if a == b)
    n2 = sum(1 for a, b in zip(strands[dad], strands[child]) if a == b)
    return n1 * n2


def compute_sim(strands: tuple[str, str, str]) -> int | None:
    for c in range(3):
        m, d = [i for i in range(3) if i != c]
        mom, dad, child = strands[m], strands[d], strands[c]
        if all(c == m or c == d for m, d, c in zip(mom, dad, child)):
            n1 = sum(1 for a, b in zip(mom, child) if a == b)
            n2 = sum(1 for a, b in zip(dad, child) if a == b)
            return n1 * n2


def is_family(strands: tuple[str, str, str]) -> bool:
    for c in range(3):
        m, d = [i for i in range(3) if i != c]
        mom, dad, child = strands[m], strands[d], strands[c]
        if all(c == m or c == d for m, d, c in zip(mom, dad, child)):
            return True
    return False


def solve2(strands: list[str]) -> int:
    total = 0
    for comb in itertools.combinations(strands, 3):
        if sim := compute_sim(comb):
            total += sim
    return total


def solve3(strands: list[str]) -> int:
    indexes = list(range(len(strands)))
    parents = list(range(len(strands)))
    ranks = [0] * len(indexes)

    def find(i: int) -> int:
        if parents[i] == i:
            return i
        parents[i] = find(parents[i])
        return parents[i]

    def union(i: int, j: int):
        i = find(i)
        j = find(j)
        if i == j:
            return
        if ranks[i] == ranks[j]:
            ranks[i] += 1
            parents[j] = i
        elif ranks[i] > ranks[j]:
            parents[j] = i
        else:
            parents[i] = j

    for i, j, k in itertools.combinations(indexes, 3):
        triple = (strands[i], strands[j], strands[k])
        if is_family(triple):
            union(i, j)
            union(j, k)
    idx, _ = Counter(find(i) for i in indexes).most_common(1)[0]
    total = 0
    for i in indexes:
        if find(i) == idx:
            total += i + 1
    return total


def test1():
    inputs = Path("data/q9/test1").read_text()
    parsed = parse_inputs(inputs)
    actual = solve1(parsed)
    expected = 414
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q9/test2").read_text()
    parsed = parse_inputs(inputs)
    actual = solve2(parsed)
    expected = 1245
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q9/test3").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed)
    expected = 12
    assert actual == expected, f"{actual=}, {expected=}"


def test31():
    inputs = Path("data/q9/test31").read_text()
    parsed = parse_inputs(inputs)
    actual = solve3(parsed)
    expected = 36
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q9/input{part}").read_text()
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
