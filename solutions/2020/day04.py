import re


TEST = True


def part1(data: str) -> str:
    passport_strings = data.split('\n\n')
    required_fields = {'byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid'}

    def check_passport(passport_string: str) -> bool:
        fields = set(map(
            lambda x: x.split(':')[0], 
            passport_string.replace('\n', ' ').split(' ')
        ))

        return (fields & required_fields) == required_fields

    return sum(map(check_passport, passport_strings))





def part2(data: str) -> str:
    passport_strings = data.split('\n\n')
    required_fields = {'byr', 'iyr', 'eyr', 'hgt', 'hcl', 'ecl', 'pid'}
    
    def check_passport(passport_string: str) -> bool:
        fields = passport_string.replace('\n', ' ').split(' ')
        field_keys = set(map(lambda x: x.split(':')[0], fields))
        
        if (field_keys & required_fields) != required_fields:
            return False

        for field in fields:
            print(field)
            key, val = field.split(':')

            match key:
                case 'byr':    
                    if (len(val) != 4) or (int(val) < 1920) or (int(val) > 2002):
                        return False
                
                case 'iyr':
                    if (len(val) != 4) or (int(val) < 2010) or (int(val) > 2020):
                        return False

                case 'eyr':
                    if (len(val) != 4) or (int(val) < 2020) or (int(val) > 2030):
                        return False

                case 'hgt':
                    if (not val[:-2].isnumeric()) or (val[-2:] not in ('in', 'cm')):
                        return False

                case 'hcl':
                    if val[0] != '#':
                        return False
                    accepted_ascii = list(range(48, 58)) + list(range(97, 103))
                    if not all(ord(c) in accepted_ascii for c in val[1:]):
                        return False

                case 'ecl':
                    if val not in ('amb', 'blu', 'brn', 'gry', 'grn', 'hzl', 'oth'):
                        return False

                case 'pid':
                    if (len(val) != 9) or not val.isnumeric():
                        return False

        return True


    return sum(map(check_passport, passport_strings))


def load_input(test: bool = False) -> str:
    with open(f'inputs/2020/day04_{"test2" if test else "input"}.txt', 'r') as f:
        return f.read().rstrip()


def main():
    data = load_input(TEST)
    print(f'Part 1: {part1(data)}')
    print(f'Part 2: {part2(data)}')


if __name__ == '__main__':
    main()
    # val = '165cm'
    # print(val[:-2], val[-2:])

    # print(ord('a'))