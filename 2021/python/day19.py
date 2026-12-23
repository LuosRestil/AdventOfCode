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
    scanners[0].pos = [0, 0, 0]

    last_nones = len([scanner for scanner in scanners if scanner.pos == None])
    while any(scanner.pos == None for scanner in scanners):
        for i in range(len(scanners)):
            for j in range(len(scanners)):
                a = scanners[i]
                b = scanners[j]
                if a == b or a.pos == None or b.pos != None:
                    continue
                # print(f'comparing {i} to {j}')
                matched = compare(a, b)
                if (matched):
                    print(f'{i} matched with {j}')
                # print(matched)
                # if matched:
                #     break
        nones = len([scanner for scanner in scanners if scanner.pos == None])
        print(f'{nones} remain None')
        if nones == last_nones:
            break
        last_nones = nones

    if last_nones != 0:
        print(f'failure, {last_nones} scanner positions unfound')
        print([i for i in range(len(scanners)) if scanners[i].pos == None])

    print([scanner.pos for scanner in scanners])

    beacons = set()
    for scanner in scanners:
        assert scanner.pos != None
        for beacon in scanner.beacons:
            beacons.add((beacon[0] + scanner.pos[0], beacon[1] +
                        scanner.pos[1], beacon[2] + scanner.pos[2]))
    print(len(beacons))
    # 449 too high


class Scanner:
    def __init__(self, txt_chunk: str):
        self.beacons: list[Point] = [tuple(int(num) for num in row.strip( # type: ignore
        ).split(',')) for row in txt_chunk.split('\n')[1:]]
        self.normalized_beacons = normalize_beacons(self.beacons)
        self.pos: list[int] | None = None
        self.get_beacon_rotations()

    def get_beacon_rotations(self):
        self.beacon_rotations: list[list[Point]] = [[] for _ in range(24)]
        for beacon in self.beacons:
            self.beacon_rotations[0].append((beacon[0], beacon[1], beacon[2]))
            self.beacon_rotations[1].append((beacon[1], -beacon[0], beacon[2]))
            self.beacon_rotations[2].append((-beacon[0], -beacon[1], beacon[2]))
            self.beacon_rotations[3].append((-beacon[1], beacon[0], beacon[2]))

            self.beacon_rotations[4].append((beacon[0], -beacon[2], beacon[1]))
            self.beacon_rotations[5].append((-beacon[2], -beacon[0], beacon[1]))
            self.beacon_rotations[6].append((-beacon[0], beacon[2], beacon[1]))
            self.beacon_rotations[7].append((beacon[2], beacon[0], beacon[1]))

            self.beacon_rotations[8].append((beacon[0], -beacon[1], -beacon[2]))
            self.beacon_rotations[9].append((-beacon[1], -beacon[0], -beacon[2]))
            self.beacon_rotations[10].append((-beacon[0], beacon[1], -beacon[2]))
            self.beacon_rotations[11].append((beacon[1], beacon[0], -beacon[2]))

            self.beacon_rotations[12].append((beacon[0], beacon[2], -beacon[1]))
            self.beacon_rotations[13].append((beacon[2], -beacon[0], -beacon[1]))
            self.beacon_rotations[14].append((-beacon[0], -beacon[2], -beacon[1]))
            self.beacon_rotations[15].append((-beacon[2], beacon[1], -beacon[1]))

            self.beacon_rotations[16].append((beacon[1], beacon[2], beacon[0]))
            self.beacon_rotations[17].append((beacon[2], -beacon[1], beacon[0]))
            self.beacon_rotations[18].append((-beacon[1], -beacon[2], beacon[0]))
            self.beacon_rotations[19].append((-beacon[2], beacon[1], beacon[0]))

            self.beacon_rotations[20].append((beacon[1], -beacon[2], -beacon[0]))
            self.beacon_rotations[21].append((-beacon[2], -beacon[1], -beacon[0]))
            self.beacon_rotations[22].append((-beacon[1], beacon[2], -beacon[0]))
            self.beacon_rotations[23].append((beacon[2], beacon[1], -beacon[0]))

        self.normalized_beacon_rotations = [normalize_beacons(rotation) for rotation in self.beacon_rotations]
        


def normalize_beacons(beacons: list[Point]) -> dict[Point, list[Point]]:
    normalized_beacons = {}
    for beacon in beacons:
        normalized_beacons[beacon] = normalize_to(beacons, beacon)
    return normalized_beacons


def normalize_to(beacons: list[Point], beacon: Point) -> list[Point]:
    normalized = []
    for each in beacons:
        normalized.append((each[0] - beacon[0], each[1] -
                       beacon[1], each[2] - beacon[2]))
    return normalized


def compare(a: Scanner, b: Scanner, update_pos: bool = True) -> bool:
    a_rots = a.normalized_beacon_rotations
    b_rots = b.normalized_beacon_rotations
    for a_rot in a_rots:
        for b_rot in b_rots:
            for a_norm_pt, a_beacons in a_rot.items():
                for b_norm_pt, b_beacons in b_rot.items():
                    common = set(a_beacons).intersection(b_beacons)
                    if len(common) >= 12:
                        if update_pos:
                            # TODO how to update pos???
                            assert a.pos != None
                            common_pt = common.pop()
                            # have to un-rotate the point with respect to a
                            a_pos = [common_pt[0] + a_norm_pt[0] + a.pos[0], common_pt[1] +
                                     a_norm_pt[1] + a.pos[1], common_pt[2] + a_norm_pt[2] + a.pos[2]]
                            b_pos = [common_pt[0] + b_norm_pt[0], common_pt[1] +
                                     b_norm_pt[1], common_pt[2] + b_norm_pt[2]]
                            b.pos = [a_pos[0] - b_pos[0], a_pos[1] -
                                     b_pos[1], a_pos[2] - b_pos[2]]
                            # have to set reference rotation of b
                        return True
    return False

    for a_beacon in a.beacons:
        a_normalized = normalize_to(a.beacons, a_beacon)
        for b_rot in b.beacon_rotations:
            for b_beacon in b_rot:
                b_normalized = normalize_to(b_rot, b_beacon)
                common = a_normalized.intersection(b_normalized)
                if len(common) >= 12:
                    if update_pos:
                        assert a.pos != None
                        example = common.pop()
                        a_pos_global = [example[0] + a_beacon[0] + a.pos[0], example[1] +
                                        a_beacon[1] + a.pos[1], example[2] + a_beacon[2] + a.pos[2]]
                        b_pos = [example[0] + b_beacon[0], example[1] +
                                 b_beacon[1], example[2] + b_beacon[2]]
                        b.pos = [a_pos_global[0] - b_pos[0], a_pos_global[1] -
                                 b_pos[1], a_pos_global[2] - b_pos[2]]
                        b.beacons = b_rot
                        b.normalized_beacons = normalize_beacons(b.beacons)
                    return True
    return False


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
