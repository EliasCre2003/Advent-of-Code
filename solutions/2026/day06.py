import heapq
import pygame as pg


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


def manhattan_dist(start_id: int, dest_id: int, light_map: dict[int, set[int]]) -> int:
    if start_id == dest_id: return 0
    queue: list[tuple[int, int]] = [(0, start_id)]
    visited = {start_id}
    while queue:
        dist, light = heapq.heappop(queue)
        for new_light in light_map[light]:
            if new_light in visited: continue
            visited.add(new_light)
            if new_light == dest_id: return dist + 1
            heapq.heappush(queue, (dist + 1, new_light))
    return None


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
    _, light = max((dist_to_edge(light, light_map), light) for light in light_map)
    return light


def part2(data: str) -> str:
    light_map = gen_light_map(map(parse_line, data.splitlines()))
    anchors = [(1, (47, 30)), (2, (29, 59)), (3, (56, 35))]
    known_points: dict[int, tuple[int, int]] = {}
    for light in light_map:
        possible = set.intersection(*(
            generate_possible_coordinates(
                anchors[i][1], 
                manhattan_dist(anchors[i][0], light, light_map))
            for i in range(3)
        ))
        if len(possible) == 1:
            known_points[light] = list(possible)[0] 

    min_x = min(coord[0] for coord in known_points.values())
    min_y = min(coord[1] for coord in known_points.values())
    
    for light_id, (x, y) in known_points.items():
        if x == min_x: anchors.append((light_id, (x, y)))
    
    for light in light_map:
        if light in known_points: continue
        possible = set.intersection(*(
            generate_possible_coordinates(
                anchors[i][1], 
                manhattan_dist(anchors[i][0], light, light_map))
            for i in range(4)
        ))
        if len(possible) != 1: continue
        x, y = list(possible)[0]
        if light == 2026: return f"{x},{y}"
        known_points[light] = x, y
    
    
    debug = True
    if debug:
        pg.init()
        width, height = 800, 800
        screen = pg.display.set_mode((width, height))
        clock = pg.time.Clock()
        pixel_surface = pg.Surface((41, 41))
        pixel_surface.fill((0, 0, 0))
        for light, coord in known_points.items():
            x, y = coord
            x -= min_x
            y -= min_y
            if coord in anchors:
                color = 0, 255, 255
            elif len(light_map[light]) == 4:
                color = 255, 255, 255
            else: 
                color = 255, 0, 255
            pixel_surface.set_at((x, y), color)
        

        running = True
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False
                elif event.type == pg.KEYDOWN: 
                    if event.key == pg.K_ESCAPE:
                        running = False
                    elif event.key == pg.K_s:
                        pg.image.save(screen, "extra_solutions/2026/day06/known_image.png")

            screen.fill((0, 0, 0))

            scaled_surface = pg.transform.scale(pixel_surface, (width, height))
            screen.blit(scaled_surface, (0, 0))

            pg.display.flip()
            clock.tick(60)

        pg.quit()



def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/mattias_day06_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
