import time
from input_helpers import readfile
from utils import bfs


def main():
    filename = 'day12.txt'
    text = readfile(filename)
    chunks = text.split('\n\n')

    rooms = {}
    for i in range(0, len(chunks), 3):
        name_text = chunks[i].strip()
        recursive_room = chunks[i + 1].strip()
        mundane_room = chunks[i + 2].strip()

        connection_chars = ['═', '║', '╔', '╗', '╚', '╝', '╠', '╣', '╦', '╩', '╬']

        name = name_text[6]
        recursive_grid = [list(row) for row in recursive_room.split('\n')]
        mundane_grid = [list(row) for row in mundane_room.split('\n')]

        room = Room(name, recursive_grid, mundane_grid)
        rooms[name] = room

    # grid = expand(rooms["T"].recursive_grid, "recursive", rooms)
    # grid = expand(grid, "recursive", rooms)
    # grid = expand(grid, "recursive", rooms)
    # grid = expand(grid, "recursive", rooms)
    # grid = expand(grid, "mundane", rooms)
    # print(trace_shortest_path(grid))
    


class Room:
    def __init__(self, name: str, recursive_grid: list[list[str]], mundane_grid: list[list[str]]):
        self.name = name
        self.recursive_grid = recursive_grid
        self.mundane_grid = mundane_grid


def is_on_grid(grid, row, col):
    return row >= 0 and col >= 0 and row < len(grid) and col < len(grid[0])


def expand(recursive: list[list[str]], mode: str, rooms: dict[str, Room]) -> list[list[str]]:
    output = [['' for j in range(len(recursive) * len(rooms['T'].mundane_grid))] for i in range(len(recursive) * len(rooms['T'].mundane_grid))]
    for row in range(len(recursive)):
        for col in range(len(recursive)):
            source = rooms[recursive[row][col]].recursive_grid if mode == 'recursive' else rooms[recursive[row][col]].mundane_grid
            dest_row = row * len(source)
            dest_col = col * len(source)
            for i in range(len(source)):
                for j in range(len(source[0])):
                    output[dest_row + i][dest_col + j] = source[i][j]
    return output

def trace_shortest_path(grid: list[list[str]]):
    blockers = set(['#'])
    row = len(grid) // 2
    cost = a_star((row, 0), (row, len(grid[0]) - 1), grid, blockers)
    return cost 


def a_star(start, end, grid, blockers):
    start_heuristic = manhattan_dist(start, end)
    open_set = {start: {'cost': 0, 'heuristic': start_heuristic, 'total': start_heuristic}}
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
                open_set[neighbor] = {'cost': cost + 1, 'heuristic': heuristic, 'total': heuristic + cost + 1}
    return -1


def manhattan_dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
