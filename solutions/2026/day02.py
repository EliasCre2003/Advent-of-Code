
TEST = True


def part1(data: str) -> str:
    positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
    current = 'r'

    total = 0
    for instruction in data:
        if current == instruction:
            total += 6
        elif positions[current] < positions[instruction]:
            total += positions[instruction] - positions[current]
        else:
            total += (6 - positions[current]) + positions[instruction]
        current = instruction
            
    return total


def part2(data: str) -> str:
    program = list(data)
    new_program = []
    i1 = 0
    order = ['r', 'v', 'b', 'g', 'y', 'o']
    while len(new_program) < len(data):
        i2 = 0
        while i2 < len(program):
            if program[i2] == order[i1]:
                new_program.append(program.pop(i2))
            else:
                i2 += 1
        i1 += 1
    return part1(new_program)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day02_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
