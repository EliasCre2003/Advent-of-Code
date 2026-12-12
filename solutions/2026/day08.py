from math import sqrt, ceil


TEST = False


def parse_input(data: str) -> tuple[str, int, int]:
    lines = data.splitlines()
    return (
        lines[0].removeprefix('Seed: '),
        int(lines[1].removeprefix('Password start: ')),
        int(lines[2].removeprefix('Password length: '))
    )


def min_step_for_index(seed_size: int, index: int) -> int:
    return ceil(-0.5 + sqrt(0.25 + 2 * (index - seed_size)))


def length_at_step(step: int, seed_size: int) -> int:
    return int(step * (step + 1) / 2 + seed_size)


def local_index(step: int, index: int, seed_size: int) -> str:
    while index >= seed_size:
        cur_length = length_at_step(step, seed_size)
        if index >= cur_length - step:
            reverse_start = cur_length - step
            offset = index - reverse_start
            index = 2 * step - offset - 2
        step -= 1
    return index


def solution(seed: int, pass_start: int, pass_length: int) -> str:
    n = min_step_for_index(len(seed), pass_start + pass_length - 2)
    return ''.join(
        seed[local_index(n, i, len(seed))] 
        for i in range(pass_start-1, pass_start + pass_length - 1))


def part1(data: str) -> str:
    return solution(*parse_input(data))


def part2(data: str) -> str:
    seed, pass_start, pass_length = parse_input(data)
    pass_start += 100000000000000
    return solution(seed, pass_start, pass_length)
    

def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day08_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
    # seed = 'abcde'
    # pass_start = 12
    # pass_length = 4
    # # print(final_step_num(5, 7, 2))
    # n = final_step_num(len(seed), pass_start, pass_length)
    # print(''.join(seed[local_index(n, i, len(seed))] for i in range(pass_start-1, pass_start + pass_length - 1)))