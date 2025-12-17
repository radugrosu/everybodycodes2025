from functools import cache
from pathlib import Path
import re

import typer


def parse_inputs1(inputs: str):
    parts = inputs.split("\n\n")
    nodes = {}
    free_edges = {}
    edges = {}
    re_node = re.compile(r"Plant (\d+) with thickness (-?\d+):")
    re_edge = re.compile(r"- branch to Plant (\d+) with thickness (-?\d+)")
    for part in parts:
        lines = part.splitlines()
        if match := re.match(re_node, lines[0]):
            pid, thickness = match.groups()
        else:
            raise ValueError
        pid = int(pid)
        nodes[pid] = int(thickness)
        for line in lines[1:]:
            if match := re.match(re_edge, line):
                bpid, thickness = match.groups()
                bpid = int(bpid)
                if pid not in edges:
                    edges[pid] = {}
                edges[pid][bpid] = int(thickness)
            else:
                free_edges[pid] = 1
    return nodes, free_edges, edges


def parse_inputs2(inputs: str):
    head, rest = inputs.split("\n\n\n")
    nodes, _, edges = parse_inputs1(head)
    test_cases = [list(map(int, row.split())) for row in rest.splitlines()]
    return nodes, edges, test_cases


def solve1(
    nodes: dict[int, int], free_edges: dict[int, int], edges: dict[int, dict[int, int]]
):
    @cache
    def compute_plant_energy(nid: int) -> int:
        if nid not in edges:
            return free_edges[nid]
        total = 0
        for inid, thickness in edges[nid].items():
            incoming = compute_plant_energy(inid)
            if incoming < nodes[inid]:
                incoming = 0
            total += incoming * thickness
        return total if total >= nodes[nid] else 0

    return compute_plant_energy(max(nodes))


def solve2(
    nodes: dict[int, int],
    edges: dict[int, dict[int, int]],
    test_cases: list[list[int]],
):
    total = 0
    for case in test_cases:
        inputs = dict(enumerate(case, 1))
        energy = solve1(nodes, inputs, edges)
        total += energy
    return total


def dec2bin(n: int, m: int) -> list[int]:
    out = [0] * m
    i = 0
    while n:
        out[i] = n % 2
        n //= 2
        i += 1
    return out


def findbfmax(
    nodes: dict[int, int],
    edges: dict[int, dict[int, int]],
):
    best = 0
    n = len(nodes)
    for i in range(1 << n):
        case = dec2bin(i, n)
        inputs = dict(enumerate(case, 1))
        energy = solve1(nodes, inputs, edges)
        if energy > best:
            best = energy
    return best


def solve3(
    nodes: dict[int, int],
    edges: dict[int, dict[int, int]],
    test_cases: list[list[int]],
):
    total = 0
    max_energy = findbfmax(nodes, edges)
    for case in test_cases:
        inputs = dict(enumerate(case, 1))
        energy = solve1(nodes, inputs, edges)
        total += max_energy - energy if energy else 0
    return total


def test1(test_input: str):
    parsed = parse_inputs1(test_input)
    actual = solve1(*parsed)
    expected = 774
    assert actual == expected, f"{actual=}, {expected=}"


def test2(test_input: str):
    parsed = parse_inputs2(test_input)
    actual = solve2(*parsed)
    expected = 324
    assert actual == expected, f"{actual=}, {expected=}"


def test3(test_input: str):
    parsed = parse_inputs2(test_input)
    actual = solve3(*parsed)
    expected = 946
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    file = Path(__file__).stem
    inputs = Path(f"data/{file}/input{part}").read_text()
    if part == 1:
        parsed = parse_inputs1(inputs)
        print(solve1(*parsed))
    elif part == 2:
        parsed = parse_inputs2(inputs)
        print(solve2(*parsed))
    elif part == 3:
        parsed = parse_inputs2(inputs)
        print(solve3(*parsed))


if __name__ == "__main__":
    typer.run(main)
