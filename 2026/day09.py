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

    print(f'Part 1: {get_time(grid, base_times)}')

    # for row in grid:
    #     print(''.join(row))

    possibles: list[list[str | set[str]]] = [row.copy() for row in grid] # type: ignore
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if possibles[row][col] == '.':
                possibles[row][col] = get_valid_pieces(grid, row, col, dir_map)

    #deduce two and 1 back and forth
                
    for row in grid:
        print(''.join(row))
                    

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


def deduce_traces_2(grid, possibles, dir_map, connect_dirs, target_piece_count):
    grid_updated = True
    while grid_updated:
        grid_updated = False
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                val = possibles[row][col]
                if isinstance(val, str):
                    continue
                loop_makers = set()
                for attempt in val:
                    grid[row][col] = attempt
                    dirs = connect_dirs[attempt]
                    for direction in dirs:
                        curr = [row + direction[0], col + direction[1]]
                        if grid[curr[0]][curr[1]] != '.':
                            continue
                        options = get_valid_pieces(grid, curr[0], curr[1], dir_map)
                        if len(options) == 1:
                            grid[curr[0]][curr[1]] = options.pop()
                            loop_size = get_loop_size(grid, row, col, dir_map)
                            if loop_size < target_piece_count and loop_size > 0:
                                grid[curr[0]][curr[1]] = '.'
                                loop_makers.add(attempt)
                            elif loop_size == target_piece_count:
                                print('done')
                                return
                    grid[row][col] = '.'
                possibles[row][col] = val.difference(loop_makers)
                if len(possibles[row][col]) == 1:
                    possibles[row][col] = possibles[row][col].pop() # type: ignore
                    grid[row][col] = possibles[row][col] # type: ignore
                    grid_updated = True


def get_loop_size(grid, row, col, dir_map) -> int:
    prev = None
    curr = (row, col)
    seen = set([(row, col)])
    while True:
        if curr in seen:
            return len(seen)
        seen.add(curr)
        dir_found = False
        for direction in dir_map:
            dest = (curr[0] + direction[0], curr[1] + direction[1])
            if not is_on_grid(grid, dest[0], dest[1]):
                continue
            opposite_dir = (direction[0] * -1, direction[1] * -1)
            if grid[curr[0]][curr[1]] in dir_map[opposite_dir]['connectors'] and dest != prev:
                prev = curr
                curr = dest
                dir_found = True
                break
        if not dir_found:
            return 0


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
