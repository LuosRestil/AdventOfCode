import time
import os


def main():
    filename = 'day22sample1.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()
    steps = [Step(line) for line in lines]
    for step in steps: print(step.instruction, step.xrange, step.yrange, step.zrange)
    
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
    
    
if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
