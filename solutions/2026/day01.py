# from math 

TEST = True


def part1(data: str) -> str:
    ids = list(map(int, data.splitlines()))

    occurences: dict[int, int] = {}
    for _id in ids:
        if _id not in occurences:
            occurences[_id] = 1
        else:
            occurences[_id] += 1

    id_occ = [(k, v) for k, v in occurences.items()]

    most_common: set[int] = set()
    for _ in range(3):
        best = max(id_occ, key=lambda x: x[1])
        most_common.add(best)
        id_occ.remove(best)

    prod = 1
    for _id in most_common:
        prod *= _id[0]

    return prod


def part2(data: str) -> str:
    ids = list(map(int, data.splitlines()))
    
    occurences: dict[int, int] = {}
    for _id in ids:
        if _id not in occurences:
            occurences[_id] = 1
        else:
            occurences[_id] += 1

    id_occ = [(k, v) for k, v in occurences.items()]
    
    most_common: set[int] = set()
    for _ in range(3):
        best = min(id_occ, key=lambda x: x[1])
        most_common.add(best)
        id_occ.remove(best)

    prod = 1
    for _id in most_common:
        prod *= _id[0]

    return prod


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day01_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
