from toolbox.grid import *
from sys import setrecursionlimit

TEST = False


trace_set = {'|', '-', 'F', '7', 'L', 'J'}
time_map = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}
connection_map = {
    '|': {(0, 1), (0, -1)},
    '-': {(-1, 0), (1, 0)},
    'F': {(0, 1), (1, 0)},
    '7': {(-1, 0), (0, 1)},
    'L': {(0, -1), (1, 0)},
    'J': {(0, -1), (-1, 0)}
}


def parse_input(data: str) -> Grid[str]:
    return from_string(data)


def time_factor(x: int, y: int) -> int:
    return x * 1000 + y + 1


def print_time(grid: Grid[str]) -> int:
    total = 0
    for x in range(grid.width):
        for y in range(grid.height):
            trace = grid.get(x, y)
            if trace in ('.', '#'): continue
            total += time_map[trace] * time_factor(x, y)
    return total


def possible_traces(x: int, y: int, grid: Grid[str]) -> set[str]:
    if grid.get(x, y) != '.': return {}
    set_list = []
    for dx, dy in grid.NEIGHBOURS4_COORDS:
        n_trace = grid.get(x + dx, y + dy)
        if n_trace == '.':
            set_list.append(trace_set)
        elif n_trace in ('#', None) or (-dx, -dy) not in connection_map[n_trace]:
            set_list.append({
                t for t in trace_set 
                if (dx, dy) not in connection_map[t]
            })
        else:
            set_list.append({
                t for t in trace_set 
                if (dx, dy) in connection_map[t]
            })
    return set.intersection(*set_list)


def possibility_map(grid: Grid[str]) -> dict[tuple[int, int], set[str]]:
    all_possibilities = {}
    for x in range(grid.width):
        for y in range(grid.height):
            if grid.get(x, y) != '.': continue
            possibilities = possible_traces(x, y, grid)
            all_possibilities[(x, y)] = possibilities
    return all_possibilities


def initial_fix(grid: Grid[str]) -> Grid[str]:
    grid = grid.copy()
    while True:
        change_list: list[tuple[int, int], str] = []
        for (x, y), possibilities in possibility_map(grid).items():
            if len(possibilities) == 1:
                change_list.append(((x, y), next(iter(possibilities))))
        if len(change_list) == 0: break
        for (x, y), trace in change_list:
            grid.set(x, y, trace)
    return grid


def part1(data: str) -> str:
    grid = parse_input(data)
    return print_time(initial_fix(grid))


def find_first_broken(grid: Grid[str]) -> tuple[int, int]:
    for x in range(grid.width):
        for y in range(grid.height):
            if grid.get(x, y) == '.': return x, y


def recursive_check(grid: Grid[str], depth: int = 0) -> Grid[str]:
    coords = find_first_broken(grid)
    print(depth)
    if coords is None: return grid
    x, y = coords
    possibilities = possible_traces(x, y, grid)
    best_grid = None
    lowest_cost = 0
    for trace in possibilities:
        new_grid = grid.copy()
        new_grid.set(x, y, trace)
        new_grid = recursive_check(new_grid, depth + 1)
        if new_grid is None: continue
        cost = print_time(new_grid)
        if best_grid is None or cost < lowest_cost:
            lowest_cost = cost
            best_grid = new_grid
    return best_grid
    

def part2(data: str) -> str:
    setrecursionlimit(1_000_000)
    grid = initial_fix(parse_input(data))

    total_dots = 0
    for x in range(grid.width):
        for y in range(grid.height):
            total_dots += grid.get(x, y) == '.'
    print(total_dots)

    fixed_grid = recursive_check(grid)
    print(fixed_grid)
    return print_time(fixed_grid)



def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day09_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
