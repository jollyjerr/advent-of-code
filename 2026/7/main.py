from collections import defaultdict


def read_input(path):
    with open(path, 'r') as file:
        out = defaultdict(list)
        for line in file:
            parts = line.strip().split(' ')
            out[parts[0]].append(parts[1:])
        return out


def parse_cords(cord_str):
    return tuple(int(v) for v in cord_str.split(','))


def encode_cords(cord_tup):
    return ','.join(str(v) for v in cord_tup)


def read_point_location(graph, instructions, known):
    for instruction in instructions:
        if instruction[1] == 'at':
            return parse_cords(instruction[2])
        elif instruction[1] == 'between':
            a = instruction[2]
            b = instruction[4]
            if a in known and b in known:
                (x, y) = known[a]
                (i, j) = known[b]
                return ((x + i) // 2, (y + j) // 2)
        else:
            a = instruction[3]
            if a in known:
                (x, y) = known[a]
                (dx, dy) = parse_cords(instruction[1])
                return (x + dx, y + dy)

    return None


def fill_known(graph):
    known = {}
    did_find_more = True
    while did_find_more:
        did_find_more = False
        for key, path in graph.items():
            if key in known:
                continue
            location = read_point_location(graph, path, known)
            if location is not None:
                did_find_more = True
                known[key] = location
    return known


def part_one(path):
    graph = read_input(path)
    known = fill_known(graph)

    return encode_cords(known['SHOVEL'])


def part_two(path):
    graph = read_input(path)
    known = fill_known(graph)

    hvqp = known['HVQP']
    jvc = known['jvc']

    print(hvqp, jvc)

    return 0


assert part_one('../data/7.1.txt') == '10185,13797'
print('pt one', part_one('../data/7.2.txt'))
print('pt two', part_two('../data/7.2.txt'))
