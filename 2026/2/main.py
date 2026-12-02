from collections import defaultdict


def read_input(path):
    with open(path, 'r') as file:
        return file.read().strip().split('\n')


def walk_len(base, n, idx, jdx):
    out = jdx - idx

    if out < 0:
        out += n
    if out == 0:
        out = 6

    return out


def build_space_map(base):
    n = len(base)

    out = defaultdict(lambda: {})

    for idx, i in enumerate(base):
        for jdx, j in enumerate(base):
            out[i][j] = walk_len(base, n, idx, jdx)

    return out


def robot_distance(map, instruction):
    current = 'r'
    out = 0
    for i in instruction:
        out += map[current][i]
        current = i
    return out


def part_one(path):
    map = build_space_map('roygbv')
    instruction = read_input(path)[0]
    return robot_distance(map, instruction)


def find_best_next(map, instruction, current, cdx, i, idx):
    if cdx == len(instruction) - 1:
        return idx, i

    tail = instruction[cdx + 1:]
    options = reversed(sorted(map[current], key=map[current].get))

    for option in options:
        if option in tail:
            otx = 0
            for ldx, l in enumerate(tail):
                if l == option:
                    otx = ldx
            return otx + (cdx + 1), option


def part_two(path):
    map = build_space_map('roygbv')
    instruction = list(read_input(path)[0])

    current = 'r'
    cdx = 0
    for idx, i in enumerate(instruction):
        # greedy find best possible next step and take it
        ndx, n = find_best_next(map, instruction, current, cdx - 1, i, idx)

        copy = instruction[idx]
        instruction[idx] = instruction[ndx]
        instruction[ndx] = copy

        current = n
        cdx += 1

    return robot_distance(map, instruction)


assert part_one('../data/2.1.txt') == 16
print('pt one', part_one('../data/2.2.txt'))

assert part_two('../data/2.3.txt') == 33
print('pt two', part_two('../data/2.2.txt'))
