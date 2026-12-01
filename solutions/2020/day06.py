
TEST = True


def part1(data: str) -> str:
    groups = data.split('\n\n')
    def group_yes(group: str) -> int:
        answers = set(group.replace('\n', ''))
        return len(answers)
    return sum(map(group_yes, groups))


def part2(data: str) -> str:
    groups = data.split('\n\n')
    def group_yes(group: str) -> int:
        persons = group.splitlines()
        return len(set.intersection(*map(set, persons)))
    return sum(map(group_yes, groups))


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day06_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
