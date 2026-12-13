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


"""
TODO for each room, find the distance from each room access to each other room access
make the recursive expansion, and shortest-path search the recursive graph
mundane graph is only used to get the costs of moving from room to room
width of the final graph is room width ^ 8
room width is 19. 19^8 is 16983563041
final graph cell count: 288441413567621170000
too many. we can't search through all that
we have to look for a pattern in the expansion
"""


class Room:
    def __init__(self, name, recursive_grid, mundane_grid):
        self.name = name
        self.recursive_grid = recursive_grid
        self.mundane_grid = mundane_grid


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
