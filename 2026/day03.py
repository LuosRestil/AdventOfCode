import time
from input_helpers import readlines


def main():
    filename = 'day03.txt'
    lines = readlines(filename)
    grid = lines

    straight = 0
    angled = 0
    for row in range(len(lines) - 1):
        for col in range(len(lines[0]) - 1):
            char = grid[row][col]
            if char != '#':
                continue
            max_dim = min(len(grid) - row, len(grid[0]) - col)
            for i in range(1, max_dim):
                a = grid[row][col + i]
                b = grid[row + i][col + i]
                c = grid[row + i][col]
                if (a == '#' and b == '#' and c == '#'):
                    straight += 1

            max_dim = max(len(grid) - row, len(grid[0]) - col)
            for i in range(1, max_dim):
                for j in range(1, max_dim):
                    a = [row + i, col + j]
                    b = [a[0] + j, a[1] - i]
                    c = [b[0] - i, b[1] - j]
                    points = [a, b, c]
                    if all(is_on_grid(point[0], point[1], grid) for point in points) and all(grid[point[0]][point[1]] == '#' for point in points):
                        angled += 1
    print(f'Part 1: {straight}')
    print(f'Part 2: {straight + angled}')


def is_on_grid(row, col, grid):
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
