import time
from input_helpers import readlines
from functools import reduce

start = time.time()

lines = [int(line) for line in readlines('day01.txt')]
inventory = {}
for line in lines:
    inventory[line] = inventory.get(line, 0) + 1
items = list(inventory.items())
items.sort(key=lambda item: item[1])
least_common = items[:3]
most_common = items[-3:]
print(f'Part 1: {reduce(lambda acc, curr: acc * curr[0], most_common, 1)}')
print(f'Part 2: {reduce(lambda acc, curr: acc * curr[0], least_common, 1)}')

print(f"{round((time.time() - start) * 1000, 3)}ms")
