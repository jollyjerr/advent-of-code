def read_input(path):
    with open(path, 'r') as file:
        return [line.strip().split(' ') for line in file]


def execute(instruction, acc):
    a = instruction[2]
    op = instruction[3]
    b = instruction[4]

    a = acc if a == 'acc' else int(a)
    b = acc if b == 'acc' else int(b)

    legitness = False
    if len(instruction) > 7 and instruction[5] == 'if':
        c = instruction[6]
        cop = instruction[7]
        d = instruction[8]

        c = acc if c == 'acc' else int(c)
        d = acc if d == 'acc' else int(d)

        if cop == '>':
            legitness = c > d
        else:
            legitness = c < d
    else:
        legitness = True

    if legitness:
        if op == '+':
            acc = a + b
        else:
            acc = a - b

    return acc


def part_one(path):
    instructions = read_input(path)

    acc = 2026

    for instruction in instructions:
        acc = execute(instruction, acc)

    return acc


assert part_one('../data/11.1.txt') == 3545
print('pt one', part_one('../data/11.2.txt'))
