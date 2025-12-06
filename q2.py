from pathlib import Path
from dataclasses import dataclass
from typing import Self, override
import re
import typer

regex = re.compile(r"-?\d+")


def floordiv(x: int, y: int):
    if x * y >= 0:
        return x // y
    else:
        return -(abs(x) // abs(y))


@dataclass
class Complex:
    x: int
    y: int

    def __add__(self, other: Self) -> Self:
        return self.__class__(self.x + other.x, self.y + other.y)

    def __iadd__(self, other: Self) -> Self:
        self.x += other.x
        self.y += other.y
        return self

    def __mul__(self, other: Self) -> Self:
        return self.__class__(
            self.x * other.x - self.y * other.y, self.x * other.y + self.y * other.x
        )

    def __imul__(self, other: Self) -> Self:
        x = self.x * other.x - self.y * other.y
        y = self.x * other.y + self.y * other.x
        self.x = x
        self.y = y
        return self

    def __ifloordiv__(self, other: Self) -> Self:
        self.x = floordiv(self.x, other.x)
        self.y = floordiv(self.y, other.y)
        return self

    @override
    def __eq__(self, value: object, /) -> bool:
        if isinstance(value, self.__class__):
            return self.x == value.x and self.y == value.y
        return False

    @override
    def __repr__(self) -> str:
        return f"[{self.x},{self.y}]"


def parse_inputs(inputs: str) -> Complex:
    x, y = re.findall(regex, inputs.strip())  # pyright: ignore[reportAny]
    return Complex(int(x), int(y))  # pyright: ignore[reportAny]


def solve1(A: Complex) -> Complex:
    result = A + Complex(1000, 1000)
    for _ in range(3):
        result *= result
        result //= Complex(10, 10)
        result += A
    return result


def solve2(A: Complex, step: int = 10) -> int:
    B = A + Complex(1000, 1000)
    div = Complex(100_000, 100_000)
    total = 0
    limit = 1_000_000
    for x in range(A.x, B.x + 1, step):
        for y in range(A.y, B.y + 1, step):
            result = Complex(0, 0)
            for _ in range(100):
                result *= result
                result //= div
                result += Complex(x, y)
                if (
                    result.x < -limit
                    or result.x > limit
                    or result.y < -limit
                    or result.y > limit
                ):
                    break
            else:
                total += 1
    return total


def solve3(A: Complex) -> int:
    return solve2(A, step=1)


def test1():
    inputs = Path("data/q2/test1").read_text()
    A = parse_inputs(inputs)
    actual = solve1(A)
    expected = Complex(357, 862)
    assert actual == expected, f"{actual=}, {expected=}"


def test2():
    inputs = Path("data/q2/test2").read_text()
    A = parse_inputs(inputs)
    actual = solve2(A)
    expected = 4076
    assert actual == expected, f"{actual=}, {expected=}"


def test3():
    inputs = Path("data/q2/test3").read_text()
    A = parse_inputs(inputs)
    actual = solve3(A)
    expected = 406954
    assert actual == expected, f"{actual=}, {expected=}"


def main(part: int):
    inputs = Path(f"data/q2/input{part}").read_text()
    A = parse_inputs(inputs)
    if part == 1:
        print(solve1(A))
    elif part == 2:
        print(solve2(A))
    elif part == 3:
        print(solve3(A))


if __name__ == "__main__":
    typer.run(main)
