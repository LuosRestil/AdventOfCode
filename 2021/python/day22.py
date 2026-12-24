import time
import os


def main():
    filename = 'day22sample1.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()
    steps = [Step(line) for line in lines]

    did_split = False
    while not did_split:
        for step in steps:
            for other in steps:
                if overlap(step, other):
                    split(step, other, steps)
                    did_split = True
                    break
            if did_split:
                break

    
class Step:
    def __init__(self, line):
        words = line.split()
        self.instruction = words[0]
        ranges = words[1].split(',')
        self.xrange = [int(num) for num in ranges[0][2:].split('..')]
        self.yrange = [int(num) for num in ranges[1][2:].split('..')]
        self.zrange = [int(num) for num in ranges[2][2:].split('..')]
        self.xmin = self.xrange[0]
        self.xmax = self.xrange[1]
        self.ymin = self.yrange[0]
        self.ymax = self.yrange[1]
        self.zmin = self.zrange[0]
        self.zmax = self.zrange[1]


def overlap(a: Step, b: Step) -> bool:
    return not (
        a.xmax <= b.xmin or
        a.ymax <= b.ymin or
        a.zmax <= b.zmin or
        a.xmin >= b.xmax or
        a.ymin >= b.ymax or
        a.zmin >= b.zmax
    )


def split(a: Step, b: Step, steps: list[Step]) -> None:
    pass
    
    
if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
