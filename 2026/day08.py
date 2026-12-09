import time
import math
from input_helpers import readlines


def main():
    filename = 'day08.txt'
    lines = readlines(filename)
    seed = lines[0].split(': ')[1]
    password_start = int(lines[1].split(': ')[1])
    password_length = int(lines[2].split(': ')[1])

    password = ""
    for i in range(password_start - 1, password_start - 1 + password_length):
        password += get_letter_at(i, seed)
    print(f'Part 1: {password}')

    password_start += 100_000_000_000_000
    password = ""
    for i in range(password_start - 1, password_start - 1 + password_length):
        password += get_letter_at(i, seed)
    print(f'Part 2: {password}')


def get_letter_at(index: int, seed: str) -> str:
    seed_len = len(seed)
    if index < seed_len:
        return seed[index]
    iteration = get_iteration_for_index(index, seed_len)
    str_size = get_size_for_iteration(iteration, seed_len)
    dist_from_end = str_size - index - 1
    source_idx = iteration - 1 + dist_from_end
    return get_letter_at(source_idx, seed)


def get_iteration_for_index(index: int, start_size: int) -> int:
    index = index - start_size + 1
    return math.ceil((-1 + math.sqrt(-4 * (-2 * index))) / 2)


def get_size_for_iteration(iteration: int, start_size: int) -> int:
    return ((iteration * (iteration + 1)) // 2) + start_size


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
