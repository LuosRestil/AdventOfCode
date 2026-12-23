import time
import os
import pprint

type Point = tuple[int, int, int]


def main():
    filename = 'day19sample.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    chunks = infile.read().split('\n\n')
    infile.close()
    scanners = [Scanner(chunk) for chunk in chunks]
    scanners[0].pos = (0, 0, 0)
    
    equivalence = {}
    for i, scanner in enumerate(scanners):
        for j, other in enumerate(scanners):
            if i == j: continue
            compare2(scanner, other, i, j, equivalence)
    
    seen = set()
    total = 0
    for i, scanner in enumerate(scanners):
        for j, beacon in enumerate(scanner.beacons):
            tup = (i, j)
            if not tup in seen:
                print('adding', tup)
                seen.add(tup)
                total += 1
            else:
                print(tup, 'seen')
            equivalent = equivalence.get(tup, [])
            for eq in equivalent:
                if eq not in seen:
                    seen.add(eq)
    print(total)
    
    
    # 1, 19, 28 all overlap 22
    # yet in the end 22 is unmatched

    # last_nones = len([scanner for scanner in scanners if scanner.pos == None])
    # while any(scanner.pos == None for scanner in scanners):
    #     print('1 matches 22?', compare(scanners[1], scanners[22], False))
    #     print('19 matches 22?', compare(scanners[19], scanners[22], False))
    #     print('28 matches 22?', compare(scanners[28], scanners[22], False))
    #     for i in range(len(scanners)):
    #         for j in range(len(scanners)):
    #             a = scanners[i]
    #             b = scanners[j]
    #             if a == b or a.pos == None or b.pos != None:
    #                 continue
    #             # print(f'comparing {i} to {j}')
    #             matched = compare(a, b)
    #             if (matched):
    #                 print(f'{i} matched with {j}')
    #             # print(matched)
    #             # if matched:
    #             #     break
    #     nones = len([scanner for scanner in scanners if scanner.pos == None])
    #     print(f'{nones} remain None')
    #     if nones == last_nones:
    #         break
    #     last_nones = nones

    # if last_nones != 0:
    #     print(f'failure, {last_nones} scanner positions unfound')
    #     print([i for i in range(len(scanners)) if scanners[i].pos == None])

    # beacons = set()
    # for scanner in scanners:
    #     if scanner.pos != None:
    #         for beacon in scanner.beacons:
    #             beacons.add((beacon[0] + scanner.pos[0], beacon[1] +
    #                         scanner.pos[1], beacon[2] + scanner.pos[2]))
    # print(len(beacons))
    # print(len(scanners[22].beacons))
    # 449 too high (423 + 26)
    # 436 too high (423 + 13)
    # 430 too high (423 + 7)
    # 423 wrong
    # 424 wrong


class Scanner:
    def __init__(self, txt_chunk: str):
        self.beacons: list[Point] = [tuple(int(num) for num in row.strip(  # type: ignore
        ).split(',')) for row in txt_chunk.split('\n')[1:]]
        # self.normalized_beacons = normalize_beacons(self.beacons)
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
                (-beacon[2], beacon[1], -beacon[1]))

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

        # self.normalized_beacon_rotations = [normalize_beacons(
        #     rotation) for rotation in self.beacon_rotations]


# def normalize_beacons(beacons: list[Point]) -> dict[Point, list[Point]]:
#     normalized_beacons = {}
#     for beacon in beacons:
#         normalized_beacons[beacon] = normalize_to(beacons, beacon)
#     return normalized_beacons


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

    
def compare2(a: Scanner, b: Scanner, a_idx: int, b_idx: int, equivalence: dict[tuple, list[tuple]]) -> bool:
    if a_idx == b_idx: return False
    b_rots = b.beacon_rotations
    for rot in b_rots:
        matches = match_beacons2(a.beacons, rot, a, b, a_idx, b_idx, equivalence)
        if matches:
            return True
    return False


def match_beacons2(a_beacons: list[Point], b_beacons: list[Point], a: Scanner, b: Scanner, a_idx: int, b_idx: int, equivalence) -> bool:
    for point in a_beacons:
        a_norm = normalize_to(a_beacons, point)
        a_norm_set = set(a_norm)
        for other in b_beacons:
            b_norm = normalize_to(b_beacons, other)
            common = a_norm_set.intersection(set(b_norm))
            if len(common) >= 12:
                for point in common:
                    a_point_idx = -1
                    b_point_idx = -1
                    a_point_idx = a_norm.index(point)
                    b_point_idx = b_norm.index(point)
                    
                    equivalence[(a_idx, a_point_idx)] = equivalence.get((a_idx, a_point_idx), []) + [(b_idx, b_point_idx)]
                    equivalence[(b_idx, b_point_idx)] = equivalence.get((b_idx, b_point_idx), []) + [(a_idx, a_point_idx)]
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


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
