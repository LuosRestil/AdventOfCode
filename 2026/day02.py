import time
from input_helpers import readlines


def main():
    filename = 'day02.txt'
    lines = readlines(filename)
    program = lines[0]
    path = 'roygbv'

    i = 0
    for letter in program:
        i += 1
        while path[i % 6] != letter:
            i += 1
    print(f"Part 1: {i}")

    i = 0
    counts = dict.fromkeys(path, 0)
    for letter in program:
        counts[letter] += 1
    for _ in range(len(program)):
        i += 6
        while counts[path[i % 6]] == 0:
            i -= 1
        counts[path[i % 6]] -= 1
    print(f"Part 2: {i}")


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
