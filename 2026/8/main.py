def read_input(path):
    with open(path, 'r') as file:
        lines = list(line.strip() for line in file)
        return (lines[0].split(': ')[1], int(lines[1].split(': ')[1]), int(lines[2].split(': ')[1]))


def part_one(path):
    seed, start, length = read_input(path)

    step = 1
    while len(seed) < start + length:
        seed += seed[step - 1:(step - 1) + step][::-1]
        step += 1

    return seed[start - 1:(start - 1) + length]


assert part_one('../data/8.1.txt') == 'dceacbed'
print('pt one', part_one('../data/8.2.txt'))
