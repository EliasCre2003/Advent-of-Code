from itertools import count

TEST = True

def part1(data: str) -> str:
    lines = data.splitlines()
    locations: dict[str, tuple[int, int]] = {}
    input_length = len(lines)
    for i in count():
        line = lines[i % input_length]
        name, _ = line.split(' ', maxsplit=1)
        if name in locations: continue
        if 'at' in line:
            coord = map(int, line.split(' ')[-1].split(','))
            locations[name] = coord
        elif 'from' in line:
            relative = line.split(' ')[-1]
            if relative not in locations: continue
            dx, dy = map(int, line.split(' ')[2].split(','))
            rel_x, rel_y = locations[relative]
            locations[name] = rel_x + dx, rel_y + dy
        else:
            loc1, loc2 = line.split('between ')[1].split(' and ')
            if loc1 not in locations or loc2 not in locations:
                continue
            (x1, y1), (x2, y2) = locations[loc1], locations[loc2]
            x, y = (x1 + x2) // 2, (y1 + y2) // 2
            locations[name] = x, y
        
        if name == 'SHOVEL': 
            x, y = locations[name]
            return f"{x},{y}"


def part2(data: str) -> str:
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day07_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
