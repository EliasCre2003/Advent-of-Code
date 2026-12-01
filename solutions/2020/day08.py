
TEST = True

class CPU:
    def __init__(self, program: list[tuple[str, int]]):
        self.acc = self.pc = 0
        self.program = program

    def __call__(self):
        operation, argument = self.program[self.pc]
        match operation:
            case 'nop':
                self.pc += 1
            case 'acc':
                self.acc += argument
                self.pc += 1
            case 'jmp':
                self.pc += argument            


def parse_line(line: str) -> tuple[str, int]:
    operation, arg_str = line.split(' ')
    return operation, int(arg_str)

def part1(data: str) -> str:
    instructions = list(map(parse_line, data.splitlines()))
    visited_lines: set[int] = set()
    cpu = CPU(instructions)
    while cpu.pc not in visited_lines:
        visited_lines.add(cpu.pc)
        cpu()
    return cpu.acc


def part2(data: str) -> str:
    instructions = list(map(parse_line, data.splitlines()))
    
    def program_loops(program: list[tuple[str, int]]) -> bool:
        cpu = CPU(program)
        visited_lines: set[int] = set()
        while True:
            if cpu.pc in visited_lines: return True, cpu.acc
            if cpu.pc >= len(program): return False, cpu.acc
            visited_lines.add(cpu.pc)
            cpu()

    for i, (op, arg) in enumerate(instructions):
        if op == 'acc': continue
        new_program = instructions.copy()
        new_op = 'nop' if op == 'jmp' else 'jmp'
        new_program[i] = new_op, arg
        loops, acc = program_loops(new_program)
        if not loops: return acc




def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day08_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
