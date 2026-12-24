import time
import os
import pprint

type Point = tuple[int, int, int]


def main():
    filename = 'day19.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    chunks = infile.read().split('\n\n')
    infile.close()
    scanners = [Scanner(chunk) for chunk in chunks]
    scanners[0].pos = (0, 0, 0)
    
    last_nones = len([scanner for scanner in scanners if scanner.pos == None])
    while any(scanner.pos == None for scanner in scanners):
        for i in range(len(scanners)):
            for j in range(len(scanners)):
                a = scanners[i]
                b = scanners[j]
                if a == b or a.pos == None or b.pos != None:
                    continue
                matched = compare(a, b)
                if (matched):
                    print(f'{i} matched with {j}')
        nones = len([scanner for scanner in scanners if scanner.pos == None])
        print(f'{nones} remain None')
        if nones == last_nones:
            break
        last_nones = nones

    if last_nones != 0:
        print(f'failure, {last_nones} scanner positions unfound')
        print([i for i in range(len(scanners)) if scanners[i].pos == None])

    beacons = set()
    for scanner in scanners:
        if scanner.pos != None:
            for beacon in scanner.beacons:
                beacons.add((beacon[0] + scanner.pos[0], beacon[1] +
                            scanner.pos[1], beacon[2] + scanner.pos[2]))
    print(f'Part 1: {len(beacons)}')

    max_manhattan = 0
    for a in scanners:
        for b in scanners:
            assert a.pos != None
            assert b.pos != None
            manhattan_dist = get_manhattan_dist(a.pos, b.pos)
            if manhattan_dist > max_manhattan:
                max_manhattan = manhattan_dist
    print(f'Part 2: {max_manhattan}')


class Scanner:
    def __init__(self, txt_chunk: str):
        self.beacons: list[Point] = [tuple(int(num) for num in row.strip(  # type: ignore
        ).split(',')) for row in txt_chunk.split('\n')[1:]]
        self.pos: Point | None = None
        self.get_beacon_rotations()

    def get_beacon_rotations(self):
        self.beacon_rotations: list[list[Point]] = [[] for _ in range(24)]
        for beacon in self.beacons:
            self.beacon_rotations[0].append((beacon[0], beacon[1], beacon[2]))
            self.beacon_rotations[1].append((beacon[1], -beacon[0], beacon[2]))
            self.beacon_rotations[2].append(
                (-beacon[0], -beacon[1], beacon[2]))
            self.beacon_rotations[3].append((-beacon[1], beacon[0], beacon[2]))

            self.beacon_rotations[4].append((beacon[0], -beacon[2], beacon[1]))
            self.beacon_rotations[5].append(
                (-beacon[2], -beacon[0], beacon[1]))
            self.beacon_rotations[6].append((-beacon[0], beacon[2], beacon[1]))
            self.beacon_rotations[7].append((beacon[2], beacon[0], beacon[1]))

            self.beacon_rotations[8].append(
                (beacon[0], -beacon[1], -beacon[2]))
            self.beacon_rotations[9].append(
                (-beacon[1], -beacon[0], -beacon[2]))
            self.beacon_rotations[10].append(
                (-beacon[0], beacon[1], -beacon[2]))
            self.beacon_rotations[11].append(
                (beacon[1], beacon[0], -beacon[2]))

            self.beacon_rotations[12].append(
                (beacon[0], beacon[2], -beacon[1]))
            self.beacon_rotations[13].append(
                (beacon[2], -beacon[0], -beacon[1]))
            self.beacon_rotations[14].append(
                (-beacon[0], -beacon[2], -beacon[1]))
            self.beacon_rotations[15].append(
                (-beacon[2], beacon[0], -beacon[1]))

            self.beacon_rotations[16].append((beacon[1], beacon[2], beacon[0]))
            self.beacon_rotations[17].append(
                (beacon[2], -beacon[1], beacon[0]))
            self.beacon_rotations[18].append(
                (-beacon[1], -beacon[2], beacon[0]))
            self.beacon_rotations[19].append(
                (-beacon[2], beacon[1], beacon[0]))

            self.beacon_rotations[20].append(
                (beacon[1], -beacon[2], -beacon[0]))
            self.beacon_rotations[21].append(
                (-beacon[2], -beacon[1], -beacon[0]))
            self.beacon_rotations[22].append(
                (-beacon[1], beacon[2], -beacon[0]))
            self.beacon_rotations[23].append(
                (beacon[2], beacon[1], -beacon[0]))


def normalize_to(beacons: list[Point], beacon: Point) -> list[Point]:
    normalized = []
    for each in beacons:
        normalized.append((each[0] - beacon[0], each[1] -
                           beacon[1], each[2] - beacon[2]))
    return normalized


def compare(a: Scanner, b: Scanner, update_pos: bool = True) -> bool:
    """
    a must already have a known position, and its beacons must be set to the global rotation
    """
    if a == b: return False
    b_rots = b.beacon_rotations
    for rot in b_rots:
        matches = match_beacons(a.beacons, rot, a, b, update_pos)
        if matches:
            return True
    return False


def match_beacons(a_beacons: list[Point], b_beacons: list[Point], a: Scanner, b: Scanner, update_pos: bool = True) -> bool:
    for point in a_beacons:
        a_norm = normalize_to(a_beacons, point)
        a_norm_set = set(a_norm)
        for other in b_beacons:
            b_norm = normalize_to(b_beacons, other)
            common = a_norm_set.intersection(set(b_norm))
            if len(common) >= 12:
                if update_pos:
                    assert a.pos != None
                    ref = common.pop()
                    ref_global = plus(ref, point, a.pos)
                    b_relative = plus(ref, other)
                    b.pos = minus(ref_global, b_relative)
                    b.beacons = b_beacons
                    # b.get_beacon_rotations()
                return True
    return False


def plus(*args: Point) -> Point:
    ans = [0, 0, 0]
    for arg in args:
        ans[0] += arg[0]
        ans[1] += arg[1]
        ans[2] += arg[2]
    return (ans[0], ans[1], ans[2])


def minus(a: Point, b: Point) -> Point:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def get_manhattan_dist(a: Point, b: Point) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
