import time
from collections import deque
from input_helpers import readfile
from utils import bfs, BfsNode, is_on_grid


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
        room.set_traversal_distances()
        rooms[name] = room

    for i in range(9):
        for room in rooms.values():
            room.set_recursive_traversal_distances(rooms)
        for room in rooms.values():
            room.traversal_distances = room.recursive_traversal_distances
        print(rooms['T'].traversal_distances['left']['right'].cost) # type: ignore
        print(rooms['T'].traversal_distances['right']['left'].cost) # type: ignore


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

    def set_traversal_distances(self):
        blockers = set(['#'])
        self.traversal_distances = {
            'left': {
                'top': bfs(self.left, (self.top[0] - 1, self.top[1]), self.mundane_grid, blockers),
                'right': bfs(self.left, (self.right[0], self.right[1] + 1), self.mundane_grid, blockers),
                'bottom': bfs(self.left, (self.bottom[0] + 1, self.bottom[1]), self.mundane_grid, blockers),
            },
            'right': {
                'left': bfs(self.right, (self.left[0], self.left[1] - 1), self.mundane_grid, blockers),
                'top': bfs(self.right, (self.top[0] - 1, self.top[1]), self.mundane_grid, blockers),
                'bottom': bfs(self.right, (self.bottom[0] + 1, self.bottom[1]), self.mundane_grid, blockers),
            },
            'top': {
                'left': bfs(self.top, (self.left[0], self.left[1] - 1), self.mundane_grid, blockers),
                'right': bfs(self.top, (self.right[0], self.right[1] + 1), self.mundane_grid, blockers),
                'bottom': bfs(self.top, (self.bottom[0] + 1, self.bottom[1]), self.mundane_grid, blockers),
            },
            'bottom': {
                'left': bfs(self.bottom, (self.left[0], self.left[1] - 1), self.mundane_grid, blockers),
                'right': bfs(self.bottom, (self.right[0], self.right[1] + 1), self.mundane_grid, blockers),
                'top': bfs(self.bottom, (self.top[0] - 1, self.top[1]), self.mundane_grid, blockers),
            }
        }

    def set_recursive_traversal_distances(self, rooms):
        self.recursive_traversal_distances = {
            'left': {
                'top': bfs_recursive_mode(self.left, (self.top[0] - 1, self.top[1]), self.recursive_grid, rooms, 'left'),
                'right': bfs_recursive_mode(self.left, (self.right[0], self.right[1] + 1), self.recursive_grid, rooms,  'left'),
                'bottom': bfs_recursive_mode(self.left, (self.bottom[0] + 1, self.bottom[1]), self.recursive_grid, rooms, 'left'),
            },
            'right': {
                'left': bfs_recursive_mode(self.right, (self.left[0], self.left[1] - 1), self.recursive_grid, rooms, 'right'),
                'top': bfs_recursive_mode(self.right, (self.top[0] - 1, self.top[1]), self.recursive_grid, rooms, 'right'),
                'bottom': bfs_recursive_mode(self.right, (self.bottom[0] + 1, self.bottom[1]), self.recursive_grid, rooms, 'right'),
            },
            'top': {
                'left': bfs_recursive_mode(self.top, (self.left[0], self.left[1] - 1), self.recursive_grid, rooms, 'top'),
                'right': bfs_recursive_mode(self.top, (self.right[0], self.right[1] + 1), self.recursive_grid, rooms, 'top'),
                'bottom': bfs_recursive_mode(self.top, (self.bottom[0] + 1, self.bottom[1]), self.recursive_grid, rooms, 'top'),
            },
            'bottom': {
                'left': bfs_recursive_mode(self.bottom, (self.left[0], self.left[1] - 1), self.recursive_grid, rooms, 'bottom'),
                'right': bfs_recursive_mode(self.bottom, (self.right[0], self.right[1] + 1), self.recursive_grid, rooms, 'bottom'),
                'top': bfs_recursive_mode(self.bottom, (self.top[0] - 1, self.top[1]), self.recursive_grid, rooms, 'bottom'),
            }
        }


def bfs_recursive_mode(start: tuple[int, int], end: tuple[int, int], grid: list[list[str]], rooms: dict[str, Room], side: str) -> BfsNode | None:
    queue: deque[BfsNode] = deque()
    queue.append(BfsNode(start, 0, None, {'side': side}))
    seen = set([start])
    side_opposites = {
        'left': 'right',
        'right': 'left',
        'top': 'bottom',
        'bottom': 'top'
    }
    while len(queue) > 0:
        curr = queue.popleft()
        pos = curr.pos
        cost = curr.cost
        side = curr.detail['side']
        if pos == end:
            return curr  # plus cost to exit
        neighbors = {
            'top': (pos[0] - 1, pos[1]),
            'bottom': (pos[0] + 1, pos[1]),
            'left': (pos[0], pos[1] - 1),
            'right': (pos[0], pos[1] + 1),
        }
        room_name = grid[pos[0]][pos[1]]
        room = rooms[room_name]
        traversal_map = room.traversal_distances
        for direction, neighbor in neighbors.items():
            if side == direction:
                continue
            traversal = traversal_map[side][direction]
            if (
                traversal == None or
                neighbor in seen or
                (neighbor != end and not is_on_grid(
                    neighbor[0], neighbor[1], grid))
            ):
                continue
            queue.append(BfsNode(neighbor, cost + traversal.cost,
                         curr, {'side': side_opposites[direction]}))
            seen.add(neighbor)
    return None


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
