import time
import pprint
import json
from collections import deque
from input_helpers import readfile
from utils import bfs, BfsNode, is_on_grid

# 988832952477162 wrong
# 992320612423308 wrong

# G top bottom 29, bottom top 31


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

    print(rooms['G'].traversal_distances['top']['bottom'].cost)
    print(rooms['G'].traversal_distances['bottom']['top'].cost)

    blockers = set(['#'])
    print(bfs(rooms['G'].top, (rooms['G'].bottom[0], rooms['G'].bottom[1] + 1), rooms['G'].mundane_grid, blockers).cost)
    print(bfs(rooms['G'].bottom, (rooms['G'].top[0], rooms['G'].top[1] - 1), rooms['G'].mundane_grid, blockers).cost)

    # for room in rooms.values():
    #     room.set_recursive_traversal_distances(rooms)

    # for name, room in rooms.items():
    #     print("#####")
    #     print("#####")
    #     print(name)
    #     trav_dist = room.traversal_distances
    #     for direction, val in trav_dist.items():
    #         for other_dir, node in val.items():
    #             print(direction, other_dir, node.cost if node is not None else 'None')

    # side_opposites = {
    #     'left': 'right',
    #     'right': 'left',
    #     'top': 'bottom',
    #     'bottom': 'top'
    # }
    
    # tgrid = rooms['T'].recursive_grid
    # lr_path = rooms['T'].recursive_traversal_distances['left']['right']
    # rl_path = rooms['T'].recursive_traversal_distances['right']['left']
    # lr_path_nodes = []
    # rl_path_nodes = []
    # curr = lr_path
    # last_dir = None
    # while curr != None:
    #     char = None
    #     if is_on_grid(curr.pos[0], curr.pos[1], tgrid):
    #         char = tgrid[curr.pos[0]][curr.pos[1]]
    #     side = curr.detail['side']
    #     other_side = side_opposites[last_dir] if last_dir is not None else None
    #     lr_path_nodes.append([curr.pos, char, side, other_side, curr.cost])
    #     last_dir = curr.detail['side']
    #     curr = curr.from_node
    # lr_path_nodes.reverse()
    # for node in lr_path_nodes:
    #     char = node[1]
    #     from_dir = node[2]
    #     to_dir = node[3]
    #     if to_dir != None:
    #         node.insert(4, rooms[char].traversal_distances[from_dir][to_dir].cost) # type: ignore

    # curr = rl_path
    # last_dir = None
    # while curr != None:
    #     char = None
    #     if is_on_grid(curr.pos[0], curr.pos[1], tgrid):
    #         char = tgrid[curr.pos[0]][curr.pos[1]]
    #     side = curr.detail['side']
    #     other_side = side_opposites[last_dir] if last_dir is not None else None
    #     rl_path_nodes.append([curr.pos, char, side, other_side, curr.cost])
    #     last_dir = curr.detail['side']
    #     curr = curr.from_node
    # rl_path_nodes.reverse()
    # for node in rl_path_nodes:
    #     char = node[1]
    #     from_dir = node[2]
    #     to_dir = node[3]
    #     if to_dir != None:
    #         node.insert(4, rooms[char].traversal_distances[from_dir][to_dir].cost) # type: ignore
    # # pprint.pp(lr_path_nodes)
    # # print()
    # # pprint.pp(rl_path_nodes)

    # lr_costs = [node[4] for node in lr_path_nodes if node[4] is not None][:-1]
    # rl_costs = list(reversed([node[4] for node in rl_path_nodes if node[4] is not None]))[1:]
    
    # print(lr_costs)
    # print(rl_costs)


    # for i in range(9):
    #     for room in rooms.values():
    #         room.set_recursive_traversal_distances(rooms)
    #     for room in rooms.values():
    #         room.traversal_distances = room.recursive_traversal_distances
    #     print(rooms['T'].traversal_distances['left']['right'].cost) # type: ignore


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
                'bottom': bfs(self.top, (self.bottom[0], self.bottom[1] + 1), self.mundane_grid, blockers),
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
                'bottom': bfs_recursive_mode(self.top, (self.bottom[0], self.bottom[1] + 1), self.recursive_grid, rooms, 'top'),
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
