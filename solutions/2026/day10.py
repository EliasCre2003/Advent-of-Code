from toolbox.grid import Grid, from_string
from math import prod
from collections import deque


TEST = True


def all_robots(grid: Grid[str]) -> list[tuple[int, int]]:
    robots: list[str] = []
    for x in range(grid.width):
        for y in range(grid.height):
            if grid.get(x, y) == '@': robots.append((x, y))
    return robots


def valid_moves(robot_coords: tuple[int, int], grid: Grid[str]) -> list[tuple[int, int]]:
    x, y = robot_coords
    valid_moves = []
    for dx, dy in grid.NEIGHBOURS4_COORDS:
        new_x, new_y = x + dx, y + dy
        if grid.get(new_x, new_y) in ('.', 'S'):
            valid_moves.append((new_x, new_y))
    return valid_moves


def fewest_instructions(grid: Grid[str]) -> int:
    robots = all_robots(grid)
    for rx, ry in robots: grid.set(rx, ry, '.')
    queue = deque([(0, {robot_id: (coord, {coord}) for robot_id, coord in enumerate(robots)})])
    while queue:
        total_moves, robot_coords = queue.popleft()
        print(total_moves)
        for robot_id, (coords, visited) in robot_coords.items():
            for new_coords in valid_moves(coords, grid):
                if new_coords in visited: continue
                if new_coords in robot_coords.values(): continue
                new_map = robot_coords.copy()
                if grid.get(*new_coords) == 'S':
                    del new_map[robot_id]
                if len(robot_coords) == 0: return total_moves + 1
                new_visited = visited.copy()
                new_visited.add(new_coords)
                new_map[robot_id] = (new_coords, new_visited)
                queue.append((total_moves + 1, new_map))




def part1(data: str) -> str:
    regions = map(from_string, data.split('\n\n'))
    return prod(map(fewest_instructions, regions))


def part2(data: str) -> str:
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day10_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
