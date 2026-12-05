import sys

TEST = True


def handle_op(op: str, value: int) -> int:
    op = op[1:-1]
    str_value = str(value)
    if op == "oct":
        return int(oct(value)[2:])
    if op == "bksp":
        if value < 10: return 0
        else: return int(str_value[:-1])
    if "->" in op:
        arg1, arg2 = op.split('->')
        return int(str_value.replace(arg1, arg2))
    match op[0]:
        case '*':
            return value * int(op[1])
        case '/':
            return value // int(op[1])
        case _:
            # return value + int(op[0])
            return int(str_value + op[0])


def eval_sequence(sequence: list[str]) -> int:
    value = 0
    for op in sequence:
        value = handle_op(op, value)
    return value



def part1(data: str) -> str:

    def all_values(ops: list[str], max_depth: int, depth: int = 0, value: int = 0) -> set[int]:
        if depth == max_depth: return {value}
        return set().union(*(
            all_values(
                ops,
                max_depth, 
                depth + 1, 
                handle_op(op, value)
            )
            for op in ops
        ))

    return sum(all_values(data.split(' '), 3))


def part2(data: str) -> str:
    sys.setrecursionlimit(9999999)
    visited: set[int] = set()
    ops = data.split(' ')
    
    def generate_all_values(value: int = 0):
        visited.add(value)
        for op in ops:
            new_value = handle_op(op, value)
            if new_value > 9999: continue
            if new_value in visited: continue
            generate_all_values(new_value)

    generate_all_values()
    return sum(visited)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day05_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()