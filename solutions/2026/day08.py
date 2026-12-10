from math import sqrt
TEST = True


def parse_input(data: str) -> tuple[str, int, int]:
    lines = data.splitlines()
    return (
        lines[0].removeprefix('Seed: '),
        int(lines[1].removeprefix('Password start: ')),
        int(lines[2].removeprefix('Password length: '))
    )


def next_step(seed: str, step: int) -> tuple[str, int]:
    i = step - 1
    part = ''.join(reversed(seed[i:2*i+1]))
    return seed + part, step + 1


def index_approach(index_seq: list[int], step: int):
    i = step - 1
    part = list(reversed(index_seq[i:2*i+1]))
    return index_seq + part


def brute_force(seed: str, pass_start: int, pass_length: int) -> str:
    step = 1
    while len(seed) < pass_length + pass_start:
        seed, step = next_step(seed, step)
    return seed[pass_start-1:pass_start+pass_length-1]



def part1(data: str) -> str:
    return brute_force(*parse_input(data))


def part2(data: str) -> str:
    seed, pass_start, pass_length = parse_input(data)
    pass_start += 100000000000000
    # return brute_force(seed, pass_start, pass_length)
    step = 1
    index_seq = list(range(8))
    while len(index_seq) < pass_length + pass_start:
        index_seq = index_approach(index_seq, step)
        step += 1
        if step % 1_000 == 0:
            print(100 * len(index_seq) / (pass_length + pass_start))
    indices = index_seq[pass_start-1:pass_start+pass_length-1]
    return ''.join(seed[i] for i in indices)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day08_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    # main()
    index_seq = list(range(1, 9))
    print(index_seq)
    for step in range(1, 100):
        index_seq = index_approach(index_seq, step)
        print(index_seq[-16])