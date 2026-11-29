import toolbox.grid as grid
from itertools import count
from math import prod


TEST = True


def slope(grid_map: grid.Grid[str], dx: int, dy: int) -> int:
    x = trees = 0
    for y in count(dy, dy):
        if y >= grid_map.height:
            return trees
        x = (x + dx) % grid_map.width
        if grid_map.get(x, y) == '#':
            trees += 1


def part1(data: str) -> str:
    grid_map = grid.from_string(data)
    return slope(grid_map, 3, 1)


def part2(data: str) -> str:
    grid_map = grid.from_string(data)
    return prod(map(
        lambda d: slope(grid_map, d[0], d[1]), 
        [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]
    ))


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day03_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
