import time
from input_helpers import readlines


def main():
    filename = 'day09.txt'
    lines = readlines(filename)
    grid = [list(line) for line in lines]
    grid_size = len(grid) * len(grid[0])
    hash_count = len([char for row in grid for char in row if char == '#'])
    target_piece_count = grid_size - hash_count

    dir_map = {
        (-1, 0): {'connectors': set(['|', 'F', '7']), 'blockers': set(['-', 'L', 'J', '#'])},
        (1, 0): {'connectors': set(['|', 'L', 'J']), 'blockers': set(['-', 'F', '7', '#'])},
        (0, -1): {'connectors': set(['-', 'L', 'F']), 'blockers': set(['|', 'J', '7', '#'])},
        (0, 1): {'connectors': set(['-', 'J', '7']), 'blockers': set(['|', 'F', 'L', '#'])}
    }
    base_times = {
        '#': 0,
        '.': 0,
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    down = (1, 0)
    up = (-1, 0)
    left = (0, -1)
    right = (0, 1)
    connect_dirs = {
        '|': [up, down],
        '-': [left, right],
        'F': [right, down],
        '7': [left, down],
        'L': [up, right],
        'J': [up, left]
    }

    deduce_traces_1(grid, dir_map)

    print(f'Part 1: {get_time(grid, base_times)}')

    dots = len([char for row in grid for char in row if char == '.'])
    last_dots = 0
    while dots != last_dots:
        last_dots = dots
        deduce_traces_2(grid, dir_map, connect_dirs, target_piece_count)
        deduce_traces_1(grid, dir_map)
        dots = len([char for row in grid for char in row if char == '.'])

    print(f'Part 2: {get_time(grid, base_times)}')

def deduce_traces_1(grid, dir_map):
    grid_changed = True
    while grid_changed:
        grid_changed = False
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] != '.':
                    continue
                valid_pieces = get_valid_pieces(grid, row, col, dir_map)
                if len(valid_pieces) == 1:
                    grid[row][col] = valid_pieces.pop()
                    grid_changed = True


def deduce_traces_2(grid, dir_map, connect_dirs, target_piece_count):
    grid_updated = True
    while grid_updated:
        grid_updated = False
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                valid_pieces = get_valid_pieces(grid, row, col, dir_map)
                if len(valid_pieces) == 2:
                    a = valid_pieces.pop()
                    b = valid_pieces.pop()
                    change_made_a = deduce_traces_test(
                        a, b, grid, row, col, dir_map, connect_dirs, target_piece_count)
                    change_made_b = deduce_traces_test(
                        b, a, grid, row, col, dir_map, connect_dirs, target_piece_count)
                    if change_made_a or change_made_b:
                        grid_updated = True


def deduce_traces_test(piece, other_piece, grid, row, col, dir_map, connect_dirs, target_piece_count) -> bool:
    if grid[row][col] != '.':
        return False
    grid[row][col] = piece
    dirs = connect_dirs[piece]
    connect_dir = dirs[0] if grid[row + dirs[0]
                                  [0]][col + dirs[0][1]] == '.' else dirs[1]
    next_pos = [row + connect_dir[0], col + connect_dir[1]]
    valid_pieces = get_valid_pieces(grid, next_pos[0], next_pos[1], dir_map)
    if len(valid_pieces) == 1:
        grid[next_pos[0]][next_pos[1]] = valid_pieces.pop()
        loop_size = get_loop_size(grid, row, col, connect_dirs)
        if loop_size > 0 and loop_size < target_piece_count:
            grid[row][col] = other_piece
            valid_pieces = get_valid_pieces(
                grid, next_pos[0], next_pos[1], dir_map)
            if len(valid_pieces) == 1:
                grid[next_pos[0]][next_pos[1]] = valid_pieces.pop()
            else:
                grid[next_pos[0]][next_pos[1]] = '.'
            return True
        grid[next_pos[0]][next_pos[1]] = '.'
    grid[row][col] = '.'
    return False


def get_loop_size(grid, row, col, connect_dirs) -> int:
    prev = None
    curr = (row, col)
    seen = set()
    while True:
        if curr in seen:
            return len(seen)
        char = grid[curr[0]][curr[1]]
        if char == '.':
            return 0
        seen.add(curr)

        dirs = connect_dirs[char]
        dir_a = (curr[0] + dirs[0][0], curr[1] + dirs[0][1])
        dir_b = (curr[0] + dirs[1][0], curr[1] + dirs[1][1])
        connect_dir = dir_a if dir_a != prev else dir_b
        prev = curr
        curr = connect_dir


def get_valid_pieces(grid, row, col, dir_map):
    valid = set(['|', '-', 'F', 'L', 'J', '7'])
    for direction in dir_map:
        char = grid[row + direction[0]][col + direction[1]
                                        ] if is_on_grid(grid, row + direction[0], col + direction[1]) else '#'
        opposite = (direction[0] * -1, direction[1] * -1)
        if char in dir_map[direction]['connectors']:
            valid = valid.intersection(dir_map[opposite]['connectors'])
        elif char in dir_map[direction]['blockers']:
            valid = valid.difference(dir_map[opposite]['connectors'])
    return valid


def is_on_grid(grid, row, col) -> bool:
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])


def get_time(grid, base_times):
    time = 0
    for i, row in enumerate(grid):
        for j, char in enumerate(row):
            base_time = base_times[char]
            position_factor = 1 + i + j * 1000
            time += base_time * position_factor
    return time


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
