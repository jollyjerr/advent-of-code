def read_input(path):
    with open(path, 'r') as file:
        return file.read().strip().split('\n')


def is_cycle_segment(segment):
    first_seen = None

    for char in segment:
        if char == '?':
            continue
        elif first_seen is None:
            first_seen = char
        else:
            if char != first_seen:
                return False

    return True


def min_instruction_count(barcode):
    cycle_len = 1
    while cycle_len < len(barcode):
        segments = [barcode[i::cycle_len] for i in range(len(barcode))]
        valid = all([is_cycle_segment(segment) for segment in segments])
        if valid:
            break
        cycle_len += 1
    return cycle_len


def part_one(path):
    return sum([min_instruction_count(barcode) for barcode in read_input(path)])


def part_two(path):
    return min_instruction_count(''.join(read_input(path)))


assert part_one('../data/4.1.txt') == 16
print('pt one', part_one('../data/4.2.txt'))

print('pt two', part_two('../data/4.2.txt'))
