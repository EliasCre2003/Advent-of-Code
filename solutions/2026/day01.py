from math import prod
from toolbox.list import unique_by_frequency


TEST = True


def generate_ordered_list(data: str) -> list[int]:
    return unique_by_frequency(map(int, data.splitlines()))


def part1(data: str) -> str:  
    return prod(generate_ordered_list(data)[-3:])


def part2(data: str) -> str:
    return prod(generate_ordered_list(data)[:3])


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day01_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
