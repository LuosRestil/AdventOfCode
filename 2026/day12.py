import time
from input_helpers import readfile
from utils import bfs


def main():
    filename = 'day12sample.txt'
    text = readfile(filename)
    chunks = text.split('\n\n')

    rooms = {}
    for i in range(0, len(chunks), 3):
        name_text = chunks[i].strip()
        recursive_room = chunks[i + 1].strip()
        mundane_room = chunks[i + 2].strip()

        name = name_text[6]
        recursive_grid = [list(row) for row in recursive_room.split('\n')]
        mundane_grid = [list(row) for row in mundane_room.split('\n')]

        room = Room(name, recursive_grid, mundane_grid)
        room.set_doors()
        room.set_traversal_distances()

        rooms[name] = room


class Room:
    def __init__(self, name: str, recursive_grid: list[list[str]], mundane_grid: list[list[str]]):
        self.name = name
        self.recursive_grid = recursive_grid
        self.mundane_grid = mundane_grid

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
                'top': bfs(self.left, self.top, self.mundane_grid, blockers),
                'right': bfs(self.left, self.right, self.mundane_grid, blockers),
                'bottom': bfs(self.left, self.bottom, self.mundane_grid, blockers)
            },
            'right': {
                'left': bfs(self.right, self.left, self.mundane_grid, blockers),
                'top': bfs(self.right, self.top, self.mundane_grid, blockers),
                'bottom': bfs(self.right, self.bottom, self.mundane_grid, blockers)
            },
            'top': {
                'left': bfs(self.top, self.left, self.mundane_grid, blockers),
                'right': bfs(self.top, self.right, self.mundane_grid, blockers),
                'bottom': bfs(self.top, self.bottom, self.mundane_grid, blockers)
            },
            'bottom': {
                'left': bfs(self.bottom, self.left, self.mundane_grid, blockers),
                'right': bfs(self.bottom, self.right, self.mundane_grid, blockers),
                'top': bfs(self.bottom, self.top, self.mundane_grid, blockers)
            }
        }
        

if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
