
TEST = True


def part1(data: str) -> str:
    entries = set(map(int, data.splitlines()))
    for entry in entries:
        if (diff := (2020 - entry)) in entries:
            return entry * diff



def part2(data: str) -> str:
    entries = set(map(int, data.splitlines()))
    for e1 in entries:
        if e1 > 2020:
            continue
        for e2 in entries:
            if e1 == e2: continue
            if (e1 + e2) > 2020:
                continue
            if (diff := (2020 - e1 - e2)) in entries and diff not in (e1, e2):
                return diff * e1 * e2



def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day01_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()