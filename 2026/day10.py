import time
import os
import copy
from collections import deque


def main():
    filename = 'day10sample.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    text = infile.read()
    region_grids = [[list(row) for row in region.split('\n')]
                    for region in text.split('\n\n')]

    regions = []
    p1_ans = 1
    for i, region_grid in enumerate(region_grids):
        dists = {}  # map of distance to shelter for all positions
        bots = []
        dests = []
        for row in range(len(region_grid)):
            for col in range(len(region_grid[0])):
                pos = (row, col)
                char = region_grid[row][col]
                if char != '#':
                    (cost, dest) = bfs(pos, region_grid)
                    dists[pos] = cost
                    if char == '@':
                        bots.append(pos) 
                        dests.append(dest)
        total = sum(dists[bot] for bot in bots)
        p1_ans *= total
        regions.append({
            'grid': region_grid,
            'bots': tuple([el for bot in bots for el in bot]),
            'dests': tuple([el for dest in dests for el in dest]),
            'dists': dists})
    print(f'Part 1: {p1_ans}')

    dirs: list[tuple[int, int]] = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
    ]

    p2_ans = 1
    for region in regions:
        steps = a_star(region, dirs)
        print(steps)
        p2_ans *= steps
    print(f'Part 2: {p2_ans}')


def a_star(region, dirs) -> int:
    grid = region['grid']
    start_pos = region['bots']
    end = region['dests']
    dists = region['dists']

    open_set = {start_pos: 0}  # position: cost
    closed_set = set()

    while len(open_set) > 0:
        winner_pos = None
        winner_total = float('inf')
        for pos in open_set:
            heuristic = get_max_robot_dist(pos, dists)
            total = heuristic + open_set[pos]
            if total < winner_total:
                winner_total = total
                winner_pos = pos
        if winner_pos == None:
            raise Exception('oh god oh no')

        pos = winner_pos
        cost = open_set.pop(winner_pos)
        next_cost = cost + 1

        if pos == end:
            return cost
        closed_set.add(pos)

        for direction in dirs:
            neighbor_list: list[int] = []
            for i in range(0, len(pos), 2):
                bot_pos = (pos[i], pos[i + 1])
                next_pos = (bot_pos[0] + direction[0], bot_pos[1] + direction[1])
                to_append = bot_pos if grid[next_pos[0]][next_pos[1]] == '#' else next_pos
                neighbor_list.append(to_append[0])
                neighbor_list.append(to_append[1])
            neighbor = tuple(neighbor_list)
            if neighbor in closed_set:
                continue
            existing = open_set.get(neighbor, None)
            if existing != None:
                if next_cost < existing:
                    open_set[neighbor] = next_cost
            else:
                open_set[neighbor] = next_cost
    return -1


def get_max_robot_dist(pos, dists) -> float:
    max_dist = 0
    for i in range(0, len(pos), 2):
        bot = (pos[i], pos[i + 1])
        if dists[bot] > max_dist:
            max_dist = dists[bot]
    return max_dist


def bfs(bot: tuple[int, int], region: list[list[str]]) -> tuple[int, tuple[int, int]]:
    queue = deque()
    queue.append({'pos': bot, 'cost': 0})
    seen = set([bot])
    while len(queue) > 0:
        curr = queue.popleft()
        pos = curr['pos']
        cost = curr['cost']
        char = region[pos[0]][pos[1]]
        if char == 'S':
            return (cost, pos)
        neighbors = [
            (pos[0] + 1, pos[1]),
            (pos[0] - 1, pos[1]),
            (pos[0], pos[1] + 1),
            (pos[0], pos[1] - 1),
        ]
        for neighbor in neighbors:
            if neighbor not in seen and region[neighbor[0]][neighbor[1]] != '#':
                queue.append({'pos': neighbor, 'cost': cost + 1})
                seen.add(neighbor)
    return (-1, (-1, -1))


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
