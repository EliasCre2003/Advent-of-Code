from itertools import count
from functools import cache
import z3

TEST = False


class Coord:

    @staticmethod
    def variable(name: str, dtype=z3.Reals) -> Coord:
        return Coord(*dtype(f"{name}_x {name}_y"))

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other: Coord):
        return Coord(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Coord):
        return Coord(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: int):
        return Coord(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: int):
        return self * scalar

    def __eq__(self, other):
        return z3.And(self.x == other.x, self.y == other.y)


@cache
def solve_input(data: str) -> z3.ModelRef:
    solver = z3.Solver()
    for i, line in enumerate(data.splitlines(), 1):
        name, _ = line.split(' ', maxsplit=1)
        label = f"L{i}: {line}"
        a = Coord.variable(name)
        if 'at' in line:
            x, y = map(int, line.split(' ')[-1].split(','))
            solver.assert_and_track(a == Coord(x, y), label)
        elif 'from' in line:
            relative = line.split(' ')[-1]
            b = Coord.variable(relative)
            dx, dy = map(int, line.split(' ')[2].split(','))
            solver.assert_and_track(a == b + Coord(dx, dy), label)
        else:
            loc1, loc2 = line.split('between ')[1].split(' and ')
            b, c = Coord.variable(loc1), Coord.variable(loc2)
            solver.assert_and_track(2 * a == b + c, label)

    solver.check()
    return solver.model()


def part1(data: str) -> str:
    model = solve_input(data)
    X = Coord.variable('SHOVEL')
    x = model[X.x].as_long()
    y = model[X.y].as_long()
    return f"{x},{y}"


def part2(data: str) -> str:
    model = solve_input(data)
    X = Coord.variable('X')
    x = model[X.x].as_long()
    y = model[X.y].as_long()
    return f"{x},{y}"


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day07_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
