import time
from input_helpers import readlines


def main():
    filename = 'day09sample1.txt'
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

    # solved = solve(grid, 0, 0, dir_map, hash_count)
    # if not solved:
    #     raise Exception('grid not solved')

    solved = solve_iter(grid, dir_map, hash_count)
    if not solved:
        raise Exception('grid not solved')

    print(f'Part 2: {get_time(grid, base_times)}')

    
def solve_iter(grid, dir_map, hash_count):
    first_unsolved = None
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '.':
                first_unsolved = [i, j, get_valid_pieces(grid, i, j, dir_map)]
                break
        if first_unsolved != None: break
    if first_unsolved == None:
        raise Exception("oh god oh fuck")
    stack = [first_unsolved]
    while len(stack) > 0:
        curr = stack.pop()
        row = curr[0]
        col = curr[1]
        possibles = curr[2]
        if row == len(grid) - 1 and col == len(grid[0]):
            if is_continuous(grid, dir_map, hash_count):
                return True
            else:
                continue
        if len(possibles) == 0:
            grid[row][col] = '.'
            continue
        else:
            grid[row][col] = possibles.pop()
            stack.append(curr)
            # move forward until we hit the next available or the end
            while grid[row][col] != '.':
                col += 1
                if col == len(grid[0]):
                    if row == len(grid) - 1:
                        stack.append([row, col, set()])
                        continue
                    else:
                        col = 0
                        row += 1
                print(row, col, len(grid), len(grid[len(grid[0]) - 1]))
            stack.append([row, col, get_valid_pieces(grid, row, col, dir_map)])
    return False
    
                
        
        


def solve(grid, row, col, dir_map, hash_count):
    # base case
    if row == len(grid) - 1 and col == len(grid[0]):
        return is_continuous(grid, dir_map, hash_count)

    if col == len(grid[0]):
        row += 1
        col = 0

    if grid[row][col] != '.':
        # If cell is already occupied then move forward
        return solve(grid, row, col + 1, dir_map, hash_count)

    valid_pieces = get_valid_pieces(grid, row, col, dir_map)
    for piece in valid_pieces:
        grid[row][col] = piece
        if solve(grid, row, col + 1, dir_map, hash_count):
            return True
        grid[row][col] = '.'

    return False


def is_continuous(grid, dir_map, hash_count):
    prev = (0, 0)
    curr: tuple[int, int] = (0, 1)
    seen: set[tuple[int, int]] = set([(0, 0)])
    while True:
        if curr in seen:
            return curr == (0, 0) and len(seen) == len(grid) * len(grid[0]) - hash_count
        seen.add(curr)
        for direction in dir_map:
            dest = (curr[0] + direction[0], curr[1] + direction[1])
            if not is_on_grid(grid, dest[0], dest[1]):
                continue
            opposite_dir = (direction[0] * -1, direction[1] * -1)
            if grid[curr[0]][curr[1]] in dir_map[opposite_dir]['connectors'] and dest != prev:
                prev = curr
                curr = dest
                break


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
