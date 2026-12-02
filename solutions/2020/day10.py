from functools import cache

TEST = True


def part1(data: str) -> str:
    ratings = [0] + sorted(list(map(int, data.splitlines())))
    one_diffs = three_diffs = 0
    for i in range(len(ratings)-1):
        diff = ratings[i+1] - ratings[i]
        if diff == 1: one_diffs += 1
        elif diff == 3: three_diffs += 1
    return one_diffs * (three_diffs + 1)
    


def part2(data: str) -> str:
    # ratings = set(map(int, data.splitlines()))
    
    # def recursive(rating: int, ratings: set[int]) -> bool:
        
    ...


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day10_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
