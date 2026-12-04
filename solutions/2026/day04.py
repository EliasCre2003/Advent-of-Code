
TEST = False


def test_inst_len(length: int, barcode: str) -> bool:
    instructions = list(barcode[:length])
    for i in range(length, len(barcode), length):
        for j in range(length):
            if i+j >= len(barcode): return True
            if barcode[i+j] == '?' or instructions[j] == barcode[i+j]: continue
            elif instructions[j] == '?': instructions[j] = barcode[i+j]
            else: return False
    return True


def min_instruction(barcode: str) -> int:
        for inst_len in range(1, len(barcode)):
            if test_inst_len(inst_len, barcode): return inst_len
        return len(barcode)

    
def part1(data: str) -> str:
    return sum(map(min_instruction, data.splitlines()))


def part2(data: str) -> str:
    return min_instruction(data.replace("\n", ""))


def load_input(test: bool = False) -> str:
    with open(f'inputs/2026/day04_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
