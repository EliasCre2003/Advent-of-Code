
from toolbox.grid import *

TEST = True


def find_square(start_x: int, start_y: int, grid: Grid[str]) -> int:
    total = 0
    # top = [x for x in range(start_x+1, grid.width) if grid.get(x, start_y) == '#']
    # for x in top:
    #     try:
    #         if grid.get(start_x, start_y+(x-start_x)) == grid.get(x, start_y+(x-start_x)) == "#":
    #             total += 1
    #     except:
    #         pass
    # return total
    # for d in range(1, grid.width - start_x):
    return sum(
        '#' ==
        grid.get(start_x + d, start_y) == 
        grid.get(start_x, start_y + d) == 
        grid.get(start_x + d, start_y + d)        
        for d in range(1, min(grid.width - start_x, grid.height - start_y))
    )
            

def part1(data: str) -> str:
    grid_map = from_string(data)
    total = 0
    for y in range(grid_map.height):
        for x in range(grid_map.width):
            if grid_map.get(x,y) == '.': continue
            total += find_square(x, y, grid_map)
    return total
            


def part2(data: str) -> str:
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day03_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
