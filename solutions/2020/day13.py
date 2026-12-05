from math import ceil, prod, gcd
TEST = True


def part1(data: str) -> str:
    lines = data.splitlines()
    earliest = int(lines[0])
    busses = [int(bus) for bus in lines[1].split(',') if bus != 'x']
    return prod(min(
        (int(ceil(earliest / bus)) * bus - earliest, bus)
        for bus in busses
    ))


def euclids_algorithm(a: int, b: int) -> tuple[int, int]:
    ...


def part2(data: str) -> str:

    busses = data.splitlines()[1].split(',')

    def earliest_common(bus1: int, bus2: int, offset: int) -> int:
        a, b, c = -bus1, bus2, offset
        # ska lösa a*x + b*y = c där bus1 = -a, bus2 = b och offset c
        # det är en diofantisk ekvation
        # t = a*x


        

    bus1 = int(busses.pop(0))
    offset = 1
    while busses:
        bus2 = busses.pop(0)
        if bus2 == 'x': 
            offset += 1
        else:
            bus2 = int(bus2)
            bus1 = earliest_common(bus1, bus2, offset)
            offset = 1


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day13_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()