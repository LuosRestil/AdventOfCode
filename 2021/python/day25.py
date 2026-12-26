import time
import os


def main():
    filename = 'day25.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    grid = [list(line) for line in infile.read().splitlines()]
    infile.close()

    grid_changed = True
    turns = 0
    while grid_changed:
        grid_changed = False
        copy = [row[:] for row in grid]
        for i in range(len(grid)):
            for j in range(-1, len(grid[0]) - 1):
                if grid[i][j] == '>' and grid[i][j + 1] == '.':
                    copy[i][j] = '.'
                    copy[i][j + 1] = '>'
                    grid_changed = True
        grid = copy
        copy = [row[:] for row in grid]
        for i in range(-1, len(grid) - 1):
            for j in range(len(grid[0])):
                if grid[i][j] == 'v' and grid[i + 1][j] == '.':
                    copy[i][j] = '.'
                    copy[i + 1][j] = 'v'
                    grid_changed = True
        grid = copy
        turns += 1
        # for row in grid:
        #     print(''.join(row))
        # print()
        # break
    print(turns)

if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
