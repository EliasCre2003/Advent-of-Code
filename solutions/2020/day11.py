from itertools import count

from toolbox.grid import from_string, Grid

TEST = True


def count_occupied(grid: Grid[str]) -> int:
    return sum(
        grid.get(x, y) == '#'
        for x in range(grid.width)
        for y in range(grid.height)
    )


def part1(data: str) -> str:
    seat_layout = from_string(data)

    def next_layout(layout: Grid[str]) -> Grid[str]:
        new_layout = layout.copy()
        for x in range(layout.width):
            for y in range(layout.height):
                seat = layout.get(x, y)
                if seat == '.': continue
                n_neigbours = sum(n == '#' for n in layout.neighbours8(x, y))
                if seat == 'L' and n_neigbours == 0:
                    new_layout.set(x, y, '#')
                elif seat == '#' and n_neigbours >= 4:
                    new_layout.set(x, y, 'L')
        return new_layout

    while True:
        new_layout = next_layout(seat_layout)
        if seat_layout == new_layout: break
        seat_layout = new_layout

    return count_occupied(new_layout)


def scan(start_coord: tuple[int, int], direction: tuple[int, int], grid: Grid[str]) -> bool:
    for i in count(1):
        x, y = start_coord[0] + i * direction[0], start_coord[1] + i * direction[1]
        match grid.get(x, y):
            case 'L': return False
            case None: return False
            case '#': return True


def part2(data: str) -> str:
    seat_layout = from_string(data)

    def next_layout(layout: Grid[str]) -> Grid[str]:
        new_layout = layout.copy()
        for x in range(layout.width):
            for y in range(layout.height):
                seat = layout.get(x, y)
                if seat == '.': continue
                n_neigbours = sum(map(lambda dir: scan((x, y), dir, layout), Grid.NEIGHBOURS8_COORDS))
                if seat == 'L' and n_neigbours == 0:
                    new_layout.set(x, y, '#')
                elif seat == '#' and n_neigbours >= 5:
                    new_layout.set(x, y, 'L')
        return new_layout

    while True:
        new_layout = next_layout(seat_layout)
        if seat_layout == new_layout: break
        seat_layout = new_layout

    return count_occupied(new_layout)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day11_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
