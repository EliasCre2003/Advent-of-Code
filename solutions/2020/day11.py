from toolbox.grid import from_string, Grid

TEST = True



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

    occupied = 0
    for x in range(new_layout.width):
        for y in range(new_layout.height):
            occupied += new_layout.get(x, y) == '#'
    return occupied


def part2(data: str) -> str:
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day11_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
