import time
import os


def main():
    filename = 'day19.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    chunks = infile.read().split('\n\n')
    infile.close()
    scanners = [Scanner(chunk) for chunk in chunks]
    


class Scanner:
    def __init__(self, txt_chunk: str):
        self.beacons = [[int(num) for num in row.strip().split(',')]
                        for row in txt_chunk.split('\n')[1:]]
        self.pos = None
        self.beacon_rotations = self.get_beacon_rotations()

    def get_beacon_rotations(self):
        self.beacon_rotations = [[] for _ in range(24)]
        for beacon in self.beacons:
            self.beacon_rotations[0].append([beacon[0], beacon[1], beacon[2]])
            self.beacon_rotations[1].append([beacon[1], -beacon[0], beacon[2]])
            self.beacon_rotations[2].append([-beacon[0], -beacon[1], beacon[2]])
            self.beacon_rotations[3].append([-beacon[1], beacon[0], beacon[2]])

            self.beacon_rotations[4].append([beacon[0], -beacon[2], beacon[1]])
            self.beacon_rotations[5].append([-beacon[2], -beacon[0], beacon[1]])
            self.beacon_rotations[6].append([-beacon[0], beacon[2], beacon[1]])
            self.beacon_rotations[7].append([beacon[2], beacon[0], beacon[1]])

            self.beacon_rotations[8].append([beacon[0], -beacon[1], -beacon[2]])
            self.beacon_rotations[9].append([-beacon[1], -beacon[0], -beacon[2]])
            self.beacon_rotations[10].append([-beacon[0], beacon[1], -beacon[2]])
            self.beacon_rotations[11].append([beacon[1], beacon[0], -beacon[2]])

            self.beacon_rotations[12].append([beacon[0], beacon[2], -beacon[1]])
            self.beacon_rotations[13].append([beacon[2], -beacon[0], -beacon[1]])
            self.beacon_rotations[14].append([-beacon[0], -beacon[2], -beacon[1]])
            self.beacon_rotations[15].append([-beacon[2], beacon[1], -beacon[1]])

            self.beacon_rotations[16].append([beacon[1], beacon[2], beacon[0]])
            self.beacon_rotations[17].append([beacon[2], -beacon[1], beacon[0]])
            self.beacon_rotations[18].append([-beacon[1], -beacon[2], beacon[0]])
            self.beacon_rotations[19].append([-beacon[2], beacon[1], beacon[0]])

            self.beacon_rotations[20].append([beacon[1], -beacon[2], -beacon[0]])
            self.beacon_rotations[21].append([-beacon[2], -beacon[1], -beacon[0]])
            self.beacon_rotations[22].append([-beacon[1], beacon[2], -beacon[0]])
            self.beacon_rotations[23].append([beacon[2], beacon[1], -beacon[0]])
            


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
