import time
import json
from collections import deque
from input_helpers import readlines


def main():
    filename = 'day07samplex.txt'
    lines = readlines(filename)
    locs = build_locs(lines)
    print(f'Part 1: {locs['SHOVEL']}')


def build_locs(lines) -> dict[str, tuple[int, int]]:
    locs = dict()
    create_keys(locs, lines)
    prev_none_ct = len(locs)
    done = False
    while not done:
        for line in lines:
            process_line(line, locs)
        none_ct = sum(1 for key in locs if locs[key] == None)
        done = none_ct == 0 or none_ct == prev_none_ct
        prev_none_ct = none_ct
    return locs


def create_keys(locs, lines):
    for line in lines:
        split_line = line.split()
        key = split_line[0]
        if key not in locs:
            locs[key] = None
        if "from" in line:
            relative_key = split_line[-1]
            if relative_key not in locs:
                locs[relative_key] = None
        elif "is between" in line:
            a = split_line[3]
            b = split_line[5]
            if a not in locs:
                locs[a] = None
            if b not in locs:
                locs[b] = None


def process_line(line, locs):
    split_line = line.split()
    key = split_line[0]
    if "is at" in line:
        coords = split_line[-1].split(',')
        locs[key] = (int(coords[0]), int(coords[1]))
    elif "from" in line:
        relative_key = split_line[-1]
        dist = split_line[2].split(',')
        if locs[key] == None and locs[relative_key] != None:
            relative_coords = locs[relative_key]
            locs[key] = (relative_coords[0] + int(dist[0]),
                         relative_coords[1] + int(dist[1]))
        elif locs[relative_key] == None and locs[key] != None:
            coords = locs[key]
            locs[relative_key] = (coords[0] - int(dist[0]),
                                  coords[1] - int(dist[1]))
    elif "is between" in line:
        a = split_line[3]
        b = split_line[5]
        if locs[key] == None and locs[a] != None and locs[b] != None:
            relative_coords_a = locs[a]
            relative_coords_b = locs[b]
            locs[key] = ((relative_coords_a[0] + relative_coords_b[0]) //
                         2, (relative_coords_a[1] + relative_coords_b[1]) // 2)
        elif locs[key] != None and locs[a] == None and locs[b] != None:
            coords = locs[key]
            relative_coords_b = locs[b]
            locs[a] = (2 * coords[0] - relative_coords_b[0],
                       2 * coords[1] - relative_coords_b[1])
        elif locs[key] != None and locs[a] != None and locs[b] == None:
            coords = locs[key]
            relative_coords_a = locs[a]
            locs[b] = (2 * coords[0] - relative_coords_a[0],
                       2 * coords[1] - relative_coords_a[1])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
