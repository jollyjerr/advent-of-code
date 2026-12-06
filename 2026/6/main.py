from collections import deque


def read_input(path):
    with open(path, 'r') as file:
        graph = {}

        for line in file:
            data = line.strip().split('-')
            node = int(data[0])
            edges = [int(v) for v in data[1].strip().split(',')]

            for edge in edges:
                if edge in graph:
                    graph[edge].append(node)
                else:
                    graph[edge] = [node]

            if node in graph:
                graph[node] = graph[node] + edges
            else:
                graph[node] = edges

        return graph


def breadth_first_scan(graph, start):
    seen = set([start])
    queue = deque([(start, 1)])

    path = []

    while queue:
        node, depth = queue.popleft()
        path.append((node, depth))

        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, depth + 1))

    return path


def part_one(path):
    graph = read_input(path)

    # This is sketch but the input seems guaranteed to support this?
    corners = [k for (k, v) in graph.items() if len(v) == 2]
    paths = [breadth_first_scan(graph, corner) for corner in corners]

    for item in paths[0]:
        if all(item in path for path in paths):
            return item[0]

    return 0


def part_two(path, coordinates, target):
    graph = read_input(path)

    corners = [k for (k, v) in graph.items() if len(v) == 2]
    paths = [breadth_first_scan(graph, corner) for corner in corners]

    for path in paths:
        print(path)

    return 0


assert part_one('../data/6.1.txt') == 6
print('pt one', part_one('../data/6.2.txt'))

assert part_two('../data/6.1.txt', [(11, 20), (10, 22), (12, 20)], 7) == (12, 22)
print('pt two', part_two('../data/6.2.txt'), [(47, 30), (29, 59), (56, 35)], 2026)

