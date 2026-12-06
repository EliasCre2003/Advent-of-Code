import heapq
import pygame as pg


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
        dist, light = heapq.heappop(queue)
        if len(light_map[light]) < 4:
            return dist
        
        for new_light in light_map[light]:
            if new_light in visited: continue
            visited.add(new_light)
            heapq.heappush(queue, (dist + 1, new_light))


def manhattan_dist(start_id: int, stop_id: int, light_map: dict[int, set[int]]) -> int:
    queue: list[tuple[int, int]] = [(0, start_id)]
    visited = {start_id}
    while queue:
        dist, light = heapq.heappop(queue)
        for new_light in light_map[light]:
            if new_light in visited: continue
            visited.add(new_light)
            if new_light == stop_id: return dist + 1
            heapq.heappush(queue, (dist + 1, new_light))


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
    return max((dist_to_edge(light, light_map), light) for light in light_map)[1]


def part2(data: str) -> str:
    light_map = gen_light_map(map(parse_line, data.splitlines()))
    print(f"1, 2: {manhattan_dist(1, 2, light_map)}")
    print(f"1, 3: {manhattan_dist(1, 3, light_map)}")
    print(f"2, 3: {manhattan_dist(2, 3, light_map)}")
    print()
    for i in range(3):
        print(f"2026, {i+1}: {manhattan_dist(i+1, 2026, light_map)}")

    coords = [(47, 30), (29, 59), (59, 35)]
    # coords = {
    #     1: (47, 30),
    #     2: (29, 59),
    #     3: (59, 35)
    # }
    # dists = {
    #     1: manhattan_dist(1, 2026, light_map),
    #     2: manhattan_dist(2, 2026, light_map),
    #     3: manhattan_dist(3, 2026, light_map)
    # }
    valid = generate_possible_coordinates(coords[0], manhattan_dist(1, 2026))
    for i in range(2, 4):
        # res = generate_possible_coordinates(coords[i], dists[i])
        print(valid)
        valid = valid.intersection(generate_possible_coordinates(coords[i], dists[i]))
        
    print(valid)
    # print(set().intersection(*(generate_possible_coordinates(coords[i+1], dists[i+1]) for i in range(3))))

    debug = False
    if debug:
        pg.init()
        width, height = 800, 800
        screen = pg.display.set_mode((width, height))
        pg.display.set_caption("2026 Day 06 - Part 2")
        clock = pg.time.Clock()

        running = True
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False
                elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    running = False

            screen.fill((0, 0, 0))

            scale = 8
            y_offset = 400
            for i in range(3):
                x, y = coords[i+1]
                dist = dists[i+1]
                y += y_offset
                dist *= scale
                x *= scale
                y * scale
                pg.draw.circle(screen, (255, 255, 255), (x, y), dist, 2)
                # pg.draw.rect(screen, (255, 255, 255), (x - dist, y - dist, dist * 2, dist * 2), 5)


            pg.display.flip()
            clock.tick(60)

        pg.quit()



def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day06_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
