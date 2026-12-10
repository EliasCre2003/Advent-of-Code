from itertools import count
from functools import cache
import z3

TEST = False

def part1(data: str) -> str:
    lines = data.splitlines()

    locations: dict[str, tuple[int, int]] = {}
    input_length = len(lines)
    for i in count():
        line = lines[i % input_length]
        name, _ = line.split(' ', maxsplit=1)
        if name in locations: continue
        if 'at' in line:
            coord = map(int, line.split(' ')[-1].split(','))
            locations[name] = coord
        elif 'from' in line:
            relative = line.split(' ')[-1]
            if relative not in locations: continue
            dx, dy = map(int, line.split(' ')[2].split(','))
            rel_x, rel_y = locations[relative]
            locations[name] = rel_x + dx, rel_y + dy
        else:
            loc1, loc2 = line.split('between ')[1].split(' and ')
            if loc1 not in locations or loc2 not in locations:
                continue
            (x1, y1), (x2, y2) = locations[loc1], locations[loc2]
            locations[name] = (x1 + x2) // 2, (y1 + y2) // 2
        
        if name == 'SHOVEL': 
            x, y = locations[name]
            return f"{x},{y}"


class Coord:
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


def part2(data: str) -> str:
    solver = z3.Solver()
    make_coord = lambda name: Coord(*z3.Reals(f"{name}_x {name}_y"))
    X = Coord(*z3.Reals(f"X_x X_y"))
    for i, line in enumerate(data.splitlines(), 1):
        name, _ = line.split(' ', maxsplit=1)
        label = f"L{i}: {line}"
        a = make_coord(name)
        if 'at' in line:
            x, y = map(int, line.split(' ')[-1].split(','))
            solver.assert_and_track(a == Coord(x, y), label)
        elif 'from' in line:
            relative = line.split(' ')[-1]
            b = make_coord(relative)
            dx, dy = map(int, line.split(' ')[2].split(','))
            solver.assert_and_track(a == b + Coord(dx, dy), label)
        else:
            loc1, loc2 = line.split('between ')[1].split(' and ')
            b, c = make_coord(loc1), make_coord(loc2)
            solver.assert_and_track(2 * a == b + c, label)

    solver.check()

    model = solver.model()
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
