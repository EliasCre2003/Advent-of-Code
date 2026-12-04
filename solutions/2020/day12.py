
from math import cos, sin, radians

TEST = True


def part1(data: str) -> str:
    x = y = d = 0
    for line in data.splitlines():
        action, value = line[0], int(line[1:])
        match action:
            case 'N': y -= value
            case 'S': y += value
            case 'E': x += value
            case 'W': x -= value
            case 'R': d += value
            case 'L': d -= value
            case 'F':
                rad = radians(d)
                x += int(value * cos(rad))
                y += int(value * sin(rad))
    return abs(x) + abs(y)


def part2(data: str) -> str:
    x = y = 0
    dx, dy = 10, -1
    for line in data.splitlines():
        action, value = line[0], int(line[1:])
        match action:
            case 'N': dy -= value
            case 'S': dy += value
            case 'E': dx += value
            case 'W': dx -= value
            case 'R': 
                for _ in range(value // 90):
                    dx, dy = -dy, dx
            case 'L':
                for _ in range(value // 90):
                    dx, dy = dy, -dx
            case 'F':
                x += dx * value
                y += dy * value

    return abs(x) + abs(y)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day12_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()