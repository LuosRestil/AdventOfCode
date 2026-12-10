import time
from input_helpers import readlines


def main():
    filename = 'day09.txt'
    lines = readlines(filename)
    grid = [list(line) for line in lines]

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
    hash_count = len([char for row in grid for char in row if char == '#'])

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

    for row in grid:
        print(''.join(row))

    # TODO look through the grid to try and eliminate more options for '.' spaces
    # for example, (1, 139) can't be a J, because if it is, its neighbor must be a -, which creates a cycle
    # maybe for each '.', we pick one of the available options,
    # then see if the next piece has only one option, and see if doing that creates a cycle
    # if it does, we can eliminate that option from the initial space, potentially leaving only one option
    # once we've made a pass like this, rerun the fill algorithm from part 1

    # possibles: list[list[str | set[str]]] = [row.copy() for row in grid] # type: ignore
    # for row in range(len(grid)):
    #     for col in range(len(grid[0])):
    #         if possibles[row][col] == '.':
    #             possibles[row][col] = get_valid_pieces(grid, row, col, dir_map)
    # grid_updated = True
    # while grid_updated:
    #     grid_updated = False
    #     for row in range(len(grid)):
    #         for col in range(len(grid[0])):
    #             if type(grid[row][col] is set and len(grid[row][col]) == 2):
    #                 # TODO try one of the two, see if it causes a cycle.
    #                 pass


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


def is_continuous(grid, row, col, dir_map, hash_count):
    return get_loop_size(grid, row, col, dir_map) == len(grid) * len(grid[0]) - hash_count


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
