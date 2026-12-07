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
            locations[name] = (x1 + x2) // 2, (y1 + y2) // 2
        
        if name == 'SHOVEL': 
            x, y = locations[name]
            return f"{x},{y}"


def part2(data: str) -> str:
    lines = data.splitlines()
    instruction_map = {k: v for k, v in map(lambda x: x.split(' ', maxsplit=1), lines)}
    absolute_map: dict[str, tuple[int, int]] = {}
    relative_map: dict[str, list[tuple[str, tuple[int, int]]]] = {}
    middle_map: dict[str, list[tuple[str, str]]] = {}

    for location, instruction in instruction_map:
        if 'at' in instruction:
            x, y = map(int, instruction.split(' ')[-1].split(','))
            absolute_map[location] = x, y
        elif 'from' in instruction:
            relative = instruction.split(' ')[-1]
            dx, dy = map(int, instruction.split(' ')[1].split(','))
            if location not in relative_map: relative_map[location] = []
            relative_map[location].append(relative, (dx, dy))
            if relative not in relative_map: relative_map[relative] = []
            relative_map[relative].append(location, (-dx, -dy))
        else:
            loc1, loc2 = instruction.split('between ')[1].split(' and ')
            if location not in middle_map: middle_map[location] = []
            middle_map[location].append((loc1, loc2))

    def recursive_search(location: str) -> tuple[int, int]:
        if location in absolute_map: return absolute_map[location]
        instruction = instruction_map[location]
        # if 'between' in instruction: 
        #     loc1, loc2 = line.split('between ')[1].split(' and ')
        #     (x1, y1), (x2, y2) = recursive_search(loc1), recursive_search(loc2)
        #     locations[name] = (x1 + x2) // 2, (y1 + y2) // 2
        # elif 'from' in line:
        #     relative = instruction.split(' ')[-1]
        #     dx, dy = map(int, line.split(' ')[2].split(','))
        #     rel_x, rel_y = recursive_search(relative)
        #     locations[name] = rel_x + dx, rel_y + dy
        # return locations[name]

    # x, y = recursive_search('X')
    # return f"{x},{y}"


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day07_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
