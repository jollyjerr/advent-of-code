def read_input(path):
    with open(path, 'r') as file:
        return list([char for char in line.strip()] for line in file)


def get_point(grid, x, y):
    n = len(grid)
    m = len(grid[0])
    if x < 0 or x >= n or y < 0 or y >= m:
        return '#'
    return grid[x][y]


PRINT_TIMES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13
}


def print_time(grid):
    out = 0
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            if char == '.' or char == '#':
                continue
            time = PRINT_TIMES[char]
            factor = 1 + (i * 1) + (j * 1000)
            out += (time * factor)
    return out


def part_one(path):
    grid = read_input(path)

    did_change = True
    while did_change:
        did_change = False
        for i, row in enumerate(grid):
            for j, char in enumerate(row):
                if char != '.':
                    continue
                # | is a vertical trace. It connects to the tiles above and below it.
                # - is a horizontal trace. It connects to its left and right.
                # F connects to the tile below it and the tile to the right.
                # 7 connects to the tile below it and the tile to the left.
                # L connects to the tile above it and the tile to the right.
                # J connects to the tile above it and the tile to the left.
                left = get_point(grid, i, j - 1)
                left_free = left == '.' or left == '-' or left == 'F' or left == 'L'
                left_active = left == '-' or left == 'F' or left == 'L'

                above = get_point(grid, i - 1, j)
                above_free = above == '.' or above == '|' or above == 'F' or above == '7'
                above_active = above == '|' or above == 'F' or above == '7'

                right = get_point(grid, i, j + 1)
                right_free = right == '.' or right == '-' or right == '7' or right == 'J'
                right_active = right == '-' or right == '7' or right == 'J'

                below = get_point(grid, i + 1, j)
                below_free = below == '.' or below == '|' or below == 'L' or below == 'J'
                below_active = below == '|' or below == 'L' or below == 'J'

                if left_active + above_active + right_active + below_active == 2:
                    left_free, above_free, right_free, below_free = left_active, above_active, right_active, below_active

                new_char = None
                if above_free and below_free and not right_free and not left_free:
                    assert new_char is None
                    new_char = '|'
                if left_free and right_free and not above_free and not below_free:
                    assert new_char is None
                    new_char = '-'
                if below_free and right_free and not left_free and not above_free:
                    assert new_char is None
                    new_char = 'F'
                if below_free and left_free and not right_free and not above_free:
                    assert new_char is None
                    new_char = '7'
                if above_free and right_free and not left_free and not below_free:
                    assert new_char is None
                    new_char = 'L'
                if above_free and left_free and not right_free and not below_free:
                    assert new_char is None
                    new_char = 'J'

                if new_char is not None:
                    did_change = True
                    grid[i][j] = new_char

    return print_time(grid)


assert part_one('../data/9.1.txt') == 1853455
print('pt one', part_one('../data/9.2.txt'))
