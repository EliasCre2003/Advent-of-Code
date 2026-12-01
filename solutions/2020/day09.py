
TEST = True


def part1(data: str) -> str:
    numbers = list(map(int, data.splitlines()))
    preamble = 25

    def find_pair(numbers: list[int], sum_num: int) -> tuple[int, int] | None:
        for i, num in enumerate(numbers):
            if (sum_num - num) in numbers[i+1:]:
                return num, sum_num - num
        return None

    for i in range(len(numbers) - preamble - 1):
        current_window = numbers[i:i+preamble]
        sum_num = numbers[i+preamble]
        if find_pair(current_window, sum_num) is None:
            return sum_num
        

def part2(data: str) -> str:
    inv_num = part1(data)
    numbers = list(map(int, data.splitlines()))
    i1, i2 = 0, 1

    while True:
        num_range = numbers[i1:i2+1]
        range_sum = sum(num_range)
        if range_sum == inv_num:
            return max(num_range) + min(num_range)
        elif range_sum < inv_num:
            i2 += 1
            if numbers[i2] >= inv_num:
                i1 = i2+1
                i2 += 2
        else:
            i1 += 1


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day09_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    # main()
    print([1, 2, 3][0:1])