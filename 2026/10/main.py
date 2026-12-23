import math
from dataclasses import dataclass
from collections import defaultdict


@dataclass
class Region:
    graph: []
    robots: []
    shelters: []


def read_input(path):
    with open(path, 'r') as file:
        regions = []

        deltas = [(0, -1), (-1, 0), (0, 1), (1, 0)]

        graph = defaultdict(list)
        robots = []
        shelters = []
        offset = 0

        lines = list(file)
        for i, line in enumerate(lines):
            if line == '\n':
                regions.append(Region(graph, robots, shelters))
                graph = defaultdict(list)
                robots = []
                shelters = []
                offset = i + 1
            else:
                line = line.strip()
                row = i - offset
                for col, char in enumerate(line):
                    if char == '#':
                        continue
                    elif char == '@':
                        robots.append((row, col))
                    elif char == 'S':
                        shelters.append((row, col))
                    for (dr, dc) in deltas:
                        if lines[i + dr][col + dc] != '#':
                            graph[(row, col)].append((row + dr, col + dc))

        return regions


def bfs_shortest_len(graph, start, end):
    queue = [start]
    visited = {start}
    parent = {}

    while queue:
        v = queue.pop(0)
        for u in graph[v]:
            if u not in visited:
                queue.append(u)
                visited.add(u)
                parent[u] = v

    key = end
    path = []
    while key in parent.keys():
        key = parent[key]
        path.insert(0, key)
    # not needed because we are counting instructions
    # path.append(end)

    return len(path)


def part_one(path):
    regions = read_input(path)

    out = []
    for region in regions:
        instructions = []
        for i, robot in enumerate(region.robots):
            instructions.append(bfs_shortest_len(region.graph, robot, region.shelters[i]))
        out.append(sum(instructions))

    return math.prod(out)


assert part_one('../data/10.1.txt') == 48384
print('part one', part_one('../data/10.2.txt'))
