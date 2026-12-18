import time
import pprint
from collections import deque
from input_helpers import readfile
from utils import bfs, BfsNode


def main():
    filename = 'day12.txt'
    text = readfile(filename)
    chunks = text.split('\n\n')

    rooms: dict[str, Room] = {}
    for i in range(0, len(chunks), 3):
        name_text = chunks[i].strip()
        recursive_room = chunks[i + 1].strip()
        mundane_room = chunks[i + 2].strip()

        name = name_text[6]
        recursive_grid = [list(row) for row in recursive_room.split('\n')]
        mundane_grid = [list(row) for row in mundane_room.split('\n')]

        room = Room(name, recursive_grid, mundane_grid, rooms)
        room.set_doors()
        room.set_mundane_traversal_distances()
        rooms[name] = room

    for name, room in rooms.items():
        print(name)
        pprint.pp(room.mundane_traversal_distances)


class Room:
    def __init__(self, name: str, recursive_grid: list[list[str]], mundane_grid: list[list[str]], rooms: dict[str, Room]):
        self.name = name
        self.recursive_grid = recursive_grid
        self.mundane_grid = mundane_grid
        self.rooms = rooms

    def set_doors(self):
        mg = self.mundane_grid
        for i in range(len(mg[0])):
            if mg[0][i] == '.':
                self.top = (0, i)
        for i in range(len(mg[0])):
            if mg[-1][i] == '.':
                self.bottom = (len(mg) - 1, i)
        for i in range(len(mg)):
            if mg[i][0] == '.':
                self.left = (i, 0)
        for i in range(len(mg)):
            if mg[i][-1] == '.':
                self.right = (i, len(mg[0]) - 1)

    def set_mundane_traversal_distances(self):
        blockers = set(['#'])
        left_top = bfs(self.left, self.top, self.mundane_grid, blockers)
        left_right = bfs(self.left, self.right, self.mundane_grid, blockers)
        left_bottom = bfs(self.left, self.bottom, self.mundane_grid, blockers)
        bottom_right = bfs(self.bottom, self.right,
                           self.mundane_grid, blockers)
        bottom_top = bfs(self.bottom, self.top, self.mundane_grid, blockers)
        right_top = bfs(self.right, self.top, self.mundane_grid, blockers)

        self.mundane_traversal_distances = {
            'left': {
                'top': (left_top.cost + 1 if left_top is not None else left_top),
                'right': (left_right.cost + 1 if left_right is not None else left_right),
                'bottom': (left_bottom.cost + 1 if left_bottom is not None else left_bottom),
            },
            'right': {
                'left': (left_right.cost + 1 if left_right is not None else left_right),
                'top': (right_top.cost + 1 if right_top is not None else right_top),
                'bottom': (bottom_right.cost + 1 if bottom_right is not None else bottom_right),
            },
            'top': {
                'left': (left_top.cost + 1 if left_top is not None else left_top),
                'right': (right_top.cost + 1 if right_top is not None else right_top),
                'bottom': (bottom_top.cost + 1 if bottom_top is not None else bottom_top),
            },
            'bottom': {
                'left': (left_bottom.cost + 1 if left_bottom is not None else left_bottom),
                'right': (bottom_right.cost + 1 if bottom_right is not None else bottom_right),
                'top': (bottom_top.cost + 1 if bottom_top is not None else bottom_top),
            }
        }

    def set_recursive_traversal_distances(self):
        blockers = set()
        left_top = first_recursive_mode_bfs(self.left, self.top, self.mundane_grid)
        left_right = first_recursive_mode_bfs(self.left, self.right, self.mundane_grid)
        left_bottom = first_recursive_mode_bfs(self.left, self.bottom, self.mundane_grid)
        bottom_right = first_recursive_mode_bfs(self.bottom, self.right, self.mundane_grid)
        bottom_top = first_recursive_mode_bfs(self.bottom, self.top, self.mundane_grid)
        right_top = first_recursive_mode_bfs(self.right, self.top, self.mundane_grid)


def first_recursive_mode_bfs(start: tuple[int, int], end: tuple[int, int], grid: list[list[str]]) -> BfsNode | None:
    queue: deque[BfsNode] = deque()
    queue.append(BfsNode(start, 0, None))
    seen = set([start])
    while len(queue) > 0:
        curr = queue.popleft()
        pos = curr.pos
        cost = curr.cost
        if pos == end:
            return curr # plus cost to exit
        neighbors = [
            (pos[0] + 1, pos[1]),
            (pos[0] - 1, pos[1]),
            (pos[0], pos[1] + 1),
            (pos[0], pos[1] - 1),
        ]
        for neighbor in neighbors:
            if (
                is_on_grid(neighbor[0], neighbor[1], grid) and
                neighbor not in seen
            ):
                queue.append(BfsNode(neighbor, cost + 1, curr))
                seen.add(neighbor)
    return None


def is_on_grid(grid, row, col):
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
