from collections import deque
from typing import Any


class BfsNode:
    def __init__(self, pos: tuple[int, int], cost: int, from_node: BfsNode | None, detail: dict[str, Any] = {}):
        self.pos = pos
        self.cost = cost
        self.from_node = from_node
        self.detail = detail


def bfs(start: tuple[int, int], end: tuple[int, int], grid: list[list[str]], blockers: set[str]) -> BfsNode | None:
    """
    return shortest number of steps
    """
    queue: deque[BfsNode] = deque()
    queue.append(BfsNode(start, 0, None))
    seen = set([start])
    while len(queue) > 0:
        curr = queue.popleft()
        pos = curr.pos
        cost = curr.cost
        if pos == end:
            return curr
        neighbors = [
            (pos[0] + 1, pos[1]),
            (pos[0] - 1, pos[1]),
            (pos[0], pos[1] + 1),
            (pos[0], pos[1] - 1),
        ]
        for neighbor in neighbors:
            if neighbor == end:
                return BfsNode(neighbor, cost + 1, curr)
            if (
                is_on_grid(neighbor[0], neighbor[1], grid) and
                neighbor not in seen and
                grid[neighbor[0]][neighbor[1]] not in blockers
            ):
                queue.append(BfsNode(neighbor, cost + 1, curr))
                seen.add(neighbor)
    return None


def a_star(start, end, grid, blockers):
    start_heuristic = manhattan_dist(start, end)
    open_set = {
        start: {'cost': 0, 'heuristic': start_heuristic, 'total': start_heuristic}}
    closed_set = set()

    while len(open_set) > 0:
        winner_pos = None
        winner_total = float('inf')
        winner_heuristic = float('inf')
        for pos, candidate in open_set.items():
            total = candidate['total']
            heuristic = candidate['heuristic']
            if total < winner_total or (total == winner_total and heuristic < winner_heuristic):
                winner_pos = pos
                winner_total = total
                winner_heuristic = heuristic
        if winner_pos == None:
            raise Exception("oh god oh no")

        pos = winner_pos
        elem = open_set.pop(winner_pos)
        cost = elem['cost']

        if pos == end:
            return cost
        closed_set.add(pos)

        neighbors = [
            (pos[0] + 1, pos[1]),
            (pos[0] - 1, pos[1]),
            (pos[0], pos[1] + 1),
            (pos[0], pos[1] - 1),
        ]
        for neighbor in neighbors:
            if neighbor in closed_set or not is_on_grid(grid, neighbor[0], neighbor[1]) or grid[neighbor[0]][neighbor[1]] in blockers:
                continue
            existing = open_set.get(neighbor, None)
            if existing != None:
                if cost + 1 < existing['cost']:
                    open_set[neighbor]['cost'] = cost + 1
                    open_set[neighbor]['total'] = open_set[neighbor]['heuristic'] + cost + 1
            else:
                heuristic = manhattan_dist(neighbor, end)
                open_set[neighbor] = {
                    'cost': cost + 1, 'heuristic': heuristic, 'total': heuristic + cost + 1}
    return -1


def manhattan_dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def is_on_grid(row, col, grid) -> bool:
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])
