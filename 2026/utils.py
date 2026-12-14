from collections import deque


def bfs(start: tuple[int, int], end: tuple[int, int], grid: list[list[str]], blockers: set[str]) -> int:
    """
    return shortest number of steps
    """
    queue = deque()
    queue.append([start, 0])
    seen = set([start])
    while len(queue) > 0:
        curr = queue.popleft()
        pos = curr[0]
        cost = curr[1]
        if pos == end:
            return cost
        neighbors = [
            (pos[0] + 1, pos[1]),
            (pos[0] - 1, pos[1]),
            (pos[0], pos[1] + 1),
            (pos[0], pos[1] - 1),
        ]
        for neighbor in neighbors:
            if (
                is_on_grid(neighbor[0], neighbor[1], grid) and 
                neighbor not in seen and 
                grid[neighbor[0]][neighbor[1]] not in blockers
            ):
                queue.append([neighbor, cost + 1])
                seen.add(neighbor)
    return -1

    
def is_on_grid(row, col, grid) -> bool:
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])
