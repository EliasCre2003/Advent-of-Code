from functools import cache
from collections import deque

TEST = False


def parse_line(line: str) -> tuple[int, set[int]]:
    light, list_str = line.split('-')
    return int(light), set(map(int, list_str.split(',')))


def gen_light_map(connections: list[tuple[int, set[int]]]) -> dict[int, set[int]]:
    light_map: dict[int, set[int]] = {}
    for k, v in connections:
        if k not in light_map: light_map[k] = v
        else: light_map[k] = light_map[k].union(v)
        for light in v:
            if light not in light_map: light_map[light] = {k}
            else: light_map[light].add(k)
    return light_map


@cache
def generate_possible_coordinates(coord: tuple[int, int], dist: int) -> set[tuple[int, int]]:
    coords: set[tuple[int, int]] = set()
    x, y = coord
    for dx in range(dist+1):
        dy = dist - dx
        coords = coords.union({
            (x + dx, y + dy),
            (x - dx, y + dy),
            (x + dx, y - dy),
            (x - dx, y - dy)
        })
    return coords
    

def part1(data: str) -> str:
    
    light_map = gen_light_map(map(parse_line, data.splitlines()))
    
    @cache
    def dist_to_edge(start_id: int) -> int:
        queue = deque([(0, start_id)])
        visited = {start_id}
        while queue:
            dist, light = queue.popleft()
            if len(light_map[light]) < 4:
                return dist
            for new_light in light_map[light]:
                if new_light in visited: continue
                visited.add(new_light)
                queue.append((dist + 1, new_light))
    
    _, light = max((dist_to_edge(light), light) for light in light_map)
    return light


def part2(data: str) -> str:
    light_map = gen_light_map(map(parse_line, data.splitlines()))
    
    @cache
    def manhattan_dist(start_id: int, dest_id: int) -> int:
        if start_id == dest_id: return 0
        queue = deque([(0, start_id)])
        visited = {start_id}
        while queue:
            dist, light = queue.popleft()
            for new_light in light_map[light]:
                if new_light in visited: continue
                visited.add(new_light)
                if new_light == dest_id: return dist + 1
                queue.append((dist + 1, new_light))
    
    known_points: dict[int, tuple[int, int]] = {
        1: (47, 30), 2: (29, 59), 3: (56, 35)
    }
    while True:
        for light in [2026] + list(light_map.keys()):
            if light in known_points: continue
            possible = set.intersection(*(
                generate_possible_coordinates(c, manhattan_dist(l, light))
                for l, c in known_points.items()
            ))
            if len(possible) == 1:
                x, y = next(iter(possible))
                if light == 2026: return f"{x},{y}"
                known_points[light] = x, y
                break


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/mattias_day06_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
