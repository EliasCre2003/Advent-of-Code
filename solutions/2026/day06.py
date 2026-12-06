import heapq


TEST = True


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


def dist_to_edge(start_id: int, light_map: dict[int, set[int]]) -> int:
    queue: list[tuple[int, int]] = [(0, start_id)]
    visited = {start_id}
    while queue:
        depth, light = heapq.heappop(queue)
        if len(light_map[light]) < 4:
            return depth
        
        for new_light in light_map[light]:
            if new_light in visited: continue
            visited.add(new_light)
            heapq.heappush(queue, (depth + 1, new_light))


def part1(data: str) -> str:
    light_map = gen_light_map(map(parse_line, data.splitlines()))
    return max((dist_to_edge(light, light_map), light) for light in light_map)[1]

def part2(data: str) -> str:
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day06_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
