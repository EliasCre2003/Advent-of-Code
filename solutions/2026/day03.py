
from toolbox.grid import *

TEST = True
            

def part1(data: str) -> str:
    grid_map = from_string(data)
    total = 0
    for y in range(grid_map.height):
        for x in range(grid_map.width):
            if grid_map.get(x,y) == '.': continue
            total += sum(
                '#' ==
                grid_map.get(x + l, y) == 
                grid_map.get(x, y + l) == 
                grid_map.get(x + l, y + l)        
                for l in range(1, min(grid_map.width - x, grid_map.height - y))
            )
    return total


def corners(dx, dy):
    return [
        (dx, dy),
        (dx-dy, dy+dx),
        (-dy, dx)
    ]


def check_square(start_coords: tuple[int, int], top_line_delta: tuple[int, int], grid: Grid[str]) -> bool:
    for dx, dy in corners(*top_line_delta):
        if grid.get(
            start_coords[0] + dx, 
            start_coords[1] + dy
        ) != '#':
            return False
    return True


def find_all_squares(start_x: int, start_y: int, grid: Grid[str]) -> int:
    total = 0
    for dy in range(grid.height - start_y):
        for dx in range(1, grid.width - start_x):
            total += check_square((start_x, start_y), (dx, dy), grid)
    return total


def part2(data: str) -> str:
    grid_map = from_string(data)
    total = 0
    for y in range(grid_map.height):
        for x in range(grid_map.width):
            if grid_map.get(x, y) != '#': continue
            total += find_all_squares(x, y, grid_map)
    return total


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day03_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
