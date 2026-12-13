import time
from input_helpers import readfile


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
        rooms[name] = Room(name, recursive_grid, mundane_grid)


class Room:
    def __init__(self, name, recursive_grid, mundane_grid):
        self.name = name
        self.recursive_grid = recursive_grid
        self.mundane_grid = mundane_grid


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
