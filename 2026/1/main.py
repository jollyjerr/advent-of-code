from collections import Counter
from math import prod


def read_input(path):
    with open(path, 'r') as file:
        return file.read().strip().split('\n')


def part_one(path):
    items = Counter(read_input(path)).most_common(3)
    return prod([int(item[0]) for item in items])


def part_two(path):
    items = Counter(read_input(path)).most_common()[:-4:-1]
    return prod([int(item[0]) for item in items])


assert part_one('../data/1.1.txt') == 186276
print('pt one', part_one('../data/1.2.txt'))

assert part_two('../data/1.1.txt') == 193050
print('pt two', part_two('../data/1.2.txt'))
