def read_input(path):
    with open(path, 'r') as file:
        return [list(line) for line in file.read().strip().split('\n')]


def is_tree(grid, i, j):
    row = i >= 0 and i < len(grid)
    if not row:
        return False
    col = j >= 0 and j < len(grid[row])
    return row and col and grid[i][j] == '#'


def count(grid, i, j):
    out = 0

    for col in range(j + 1, len(grid[i])):
        if is_tree(grid, i, col):
            delta = col - j
            blc = is_tree(grid, i + delta, j)
            brc = is_tree(grid, i + delta, j + delta)
            if blc and brc:
                out += 1

    return out


def part_one(path):
    grid = read_input(path)

    out = 0

    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if is_tree(grid, row, col):
                out += count(grid, row, col)

    return out


def count_with_turns(grid, i, j):
    out = 0

    for d_col in range(j + 1, len(grid[i])):
        for d_row in range(i, len(grid)):
            if is_tree(grid, d_row, d_col):
                width = d_col - j
                angle = d_row - i
                blc = is_tree(grid, i + width, j - angle)
                brc = is_tree(grid, d_row + width, d_col - angle)
                if blc and brc:
                    out += 1

    return out


def part_two(path):
    grid = read_input(path)

    out = 0

    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if is_tree(grid, row, col):
                out += count_with_turns(grid, row, col)

    return out


assert part_one('../data/3.1.txt') == 2
print('pt one', part_one('../data/3.2.txt'))

assert part_two('../data/3.3.txt') == 6
print('pt two', part_two('../data/3.2.txt'))
