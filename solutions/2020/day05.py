
TEST = False


def seat_id(line: str) -> int:
    seat_range = [0, 127]
    range_size = 128
    for i in range(6):
        range_size //= 2
        if line[i] == 'F':
            seat_range[1] -= range_size
        else:
            seat_range[0] += range_size 
    row = seat_range[0] if line[6] == 'F' else seat_range[1]

    seat_range = [0, 7]
    range_size = 8
    for i in range(2):
        range_size //= 2
        if line[i+7] == 'L':
            seat_range[1] -= range_size
        else:
            seat_range[0] += range_size
    col = seat_range[0] if line[-1] == 'L' else seat_range[1]

    return row * 8 + col


def part1(data: str) -> str:
    return max(map(seat_id, data.splitlines()))



def part2(data: str) -> str:
    seat_ids = list(map(seat_id, data.splitlines()))
    seat_ids.sort()
    start = seat_ids[0]
    for i in range(len(seat_ids)):
        if seat_ids[i] != i + start:
            return i + start


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day05_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()