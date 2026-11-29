
TEST = True


def part1(data: str) -> str:
    lines = data.splitlines()

    def check_password(line: str):
        freq_str, char_str, password = line.split(' ')
        freq_min, freq_max = map(int, freq_str.split('-'))
        char = char_str[0]
        occurences = sum(c == char for c in password)
        return freq_min <= occurences <= freq_max

    return sum(map(check_password, lines))


def part2(data: str) -> str:
    lines = data.splitlines()
    
    def check_password(line: str):
        index_str, char_str, password = line.split(' ')
        i1, i2 = map(lambda x: int(x) - 1, index_str.split('-'))
        char = char_str[0]
        return sum(password[i] == char for i in [i1, i2]) == 1

    return sum(map(check_password, lines))


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day02_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
