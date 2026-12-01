from functools import cache


TEST = True


def parse_rule(line: str) -> tuple[str, list[tuple[str, int]]]:
    bag, contain_str = line[:-1].split(' contain ')
    bag = bag[:-1]
    if contain_str == 'no other bags':
        return bag, []

    def parse_contains(bag_str: str) -> tuple[str, int]:
        amount_str, bag = bag_str.split(' ', maxsplit=1)
        amount = int(amount_str)
        if amount > 1: bag = bag[:-1]
        return bag, amount
    return bag, list(map(parse_contains, contain_str.split(', ')))

    
def part1(data: str) -> str:
    rule_map = {bag: bags for bag, bags in map(parse_rule, data.splitlines())}

    @cache
    def contains_gold(bag: str) -> bool:
        content = list(map(lambda x: x[0], rule_map[bag]))
        if "shiny gold bag" in content:
            return True
        for sub_bag in content:
            if contains_gold(sub_bag): return True
        return False

    return sum(map(contains_gold, rule_map.keys()))

    


def part2(data: str) -> str:
    rule_map = {bag: bags for bag, bags in map(parse_rule, data.splitlines())}
    
    @cache
    def required_bags(bag: str) -> bool:
        return sum(
            amount * (1 + required_bags(sub_bag))
            for sub_bag, amount in rule_map[bag]
        )
    
    return required_bags("shiny gold bag")


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day07_{"test" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()