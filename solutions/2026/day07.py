from itertools import count
from functools import cache

TEST = False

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
        


class Relation:
    '''
    types: 
        absolute, (int, int)
        realtive, (str, (int, int))
        middle_mid, (str, str)
        middle_edge, (str, str) [M, A]
    '''
    def __init__(self, type: str, relation_data: tuple):
        self.type = type
        self.relation_data = relation_data

    def get_data(self) -> tuple:
        return self.relation_data

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Relation):
            return NotImplemented
        return (self.type, self.relation_data) == (other.type, other.relation_data)
    def __hash__(self) -> int:
        return hash((self.type, self.relation_data))
    def __str__(self) -> str:
        return f"{self.type}: {self.relation_data}"
    def __repr__(self):
        return str(self)

def part2(data: str) -> str:
    lines = data.splitlines()
    instruction_map = {k: v for k, v in map(lambda x: x.split(' ', maxsplit=1), lines)}
    relation_map: dict[str, set[Relation]] = {}
    all_locations: set[str] = set()
    for location, instruction in instruction_map.items():
        if location not in relation_map: relation_map[location] = set()
        all_locations.add(location)
        if 'at' in instruction:
            x, y = map(int, instruction.split(' ')[-1].split(','))
            relation_map[location].add(Relation('absolute', (x, y)))
        elif 'from' in instruction:
            relative = instruction.split(' ')[-1]
            all_locations.add(relative)
            dx, dy = map(int, instruction.split(' ')[1].split(','))
            relation_map[location].add(Relation('relative', (relative, (dx, dy))))
            if relative not in relation_map: relation_map[relative] = set()
            relation_map[relative].add(Relation('relative', (location, (-dx, -dy))))
        else:
            loc1, loc2 = instruction.split('between ')[1].split(' and ')
            all_locations.add(loc1)
            all_locations.add(loc1)
            if loc1 not in relation_map: relation_map[loc1] = set()
            if loc2 not in relation_map: relation_map[loc2] = set()
            relation_map[location].add(Relation('middle_mid', (loc1, loc2)))
            relation_map[loc1].add(Relation('middle_edge', (location, loc2)))
            relation_map[loc2].add(Relation('middle_edge', (location, loc1)))

    seen_relations: set[Relation] = set()
    resolved_locations: dict[str, tuple[int, int]] = {}

    # @cache
    def recursive_search(location: str) -> tuple[int, int]:
        relations = relation_map[location]
        # print(f'\n\n{relations}')
        # print(f'{location}: ', end='')
        for relation in relations:
            if relation in seen_relations: continue
            seen_relations.add(relation)
            # print(relation, end=' | ')
            rel_data = relation.get_data()
            try:
                match relation.type:
                    case 'absolute': 
                        return rel_data
                    case 'relative':
                        rel_loc, (dx, dy) = rel_data
                        rel_x, rel_y = recursive_search(rel_loc)
                        return rel_x + dx, rel_y + dy
                    case 'middle_mid':
                        loc1, loc2 = rel_data
                        x1, y1 = recursive_search(loc1)
                        x2, y2 = recursive_search(loc2)
                        return (x1 + x2) // 2, (y1 + y2) // 2
                    case 'middle_edge':
                        m, a = rel_data
                        xm, ym = recursive_search(m)
                        xa, ya = recursive_search(a)
                        return 2*xm-xa, 2*ym-ya
            except TypeError:
                continue

    # x, y = recursive_search('X')

    found = False
    while not found:
        for location in all_locations:
            if location in resolved_locations: continue
            print(len(resolved_locations))
            try:
                x, y = recursive_search(location)
                if location == 'X':
                    found = True
                    break
                resolved_locations[location] = x, y
            except:
                pass

    return f"{x},{y}"



    # absolute_map: dict[str, tuple[int, int]] = {}
    # relative_map: dict[str, list[tuple[str, tuple[int, int]]]] = {}
    # middle_map: dict[str, list[tuple[str, str]]] = {}

    # for location, instruction in instruction_map:
    #     if 'at' in instruction:
    #         x, y = map(int, instruction.split(' ')[-1].split(','))
    #         absolute_map[location] = x, y
        # elif 'from' in instruction:
        #     relative = instruction.split(' ')[-1]
        #     dx, dy = map(int, instruction.split(' ')[1].split(','))
        #     if location not in relative_map: relative_map[location] = []
        #     relative_map[location].append(relative, (dx, dy))
        #     if relative not in relative_map: relative_map[relative] = []
        #     relative_map[relative].append(location, (-dx, -dy))
    #     else:
            # loc1, loc2 = instruction.split('between ')[1].split(' and ')
            # if location not in middle_map: middle_map[location] = []
            # middle_map[location].append((loc1, loc2))

    # def recursive_search(location: str) -> tuple[int, int]:
    #     if location in absolute_map: return absolute_map[location]
    #     instruction = instruction_map[location]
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
