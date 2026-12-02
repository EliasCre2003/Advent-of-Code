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
    ratings = sorted(map(int, data.splitlines()))
    final_rating = ratings[-1]
    
    def recursive(rating: int, ratings: list[int], cache: dict[tuple[int, list[int]], int] = {}) -> int:
        if (key := (rating, tuple(ratings))) in cache:
            return cache[key]
        if rating == final_rating:
            return 1
        total = 0
        for i in range(len(ratings)):
            next_rating = ratings[i]
            diff = next_rating - rating
            if diff <= 3: total += recursive(next_rating, ratings[i+1:])
        cache[key] = total
        return total

    return recursive(0, ratings)


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day10_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
