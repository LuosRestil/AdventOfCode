import time
import os


def main():
    filename = 'day22sample1.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()
    steps = [cube_from(line) for line in lines]
    cubes = []

    for cube in steps:
        to_remove = []
        to_add = []
        for other in cubes:
            if not cube.intersects(other):
                continue
            # left
            if cube.xmin > other.xmin:
                to_add.append(Cube(other.instruction, other.xmin, cube.xmin, other.ymin, other.max, other.zmin, other.zmax))
                other.xmin = cube.xmin
            # right
            if cube.xmax < other.xmax:
                to_add.append(Cube(other.instruction, cube.xmax, other.xmax, other.ymin, other.ymax, other.zmin, other.zmax))
                other.xmax = cube.xmax
            #top
            if cube.ymin > other.ymin:
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, other.ymin, cube.ymin, other.zmin, other.zmax))
                other.ymin = cube.ymin
            # bottom
            if cube.ymax < other.ymax:
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, cube.ymax, other.ymax, other.zmin, other.zmax))
                other.ymax = cube.ymax
            # back
            if cube.zmin > other.zmin:
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, other.ymin, other.ymax, 0, 0))
                other.zmin = cube.zmin
            # front
            if cube.zmax < other.zmax:
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, other.ymin, other.ymax, 0, 0))
                other.zmax = cube.zmax

            to_remove.append(other)

        cubes.append(cube)

    
class Cube:
    def __init__(self, instruction, xmin, xmax, ymin, ymax, zmin, zmax):
        self.instruction = instruction
        self.xmin = xmin
        self.xmax = xmax
        self.ymin = ymin
        self.ymax = ymax
        self.zmin = zmin
        self.zmax = zmax

    def intersects(self, other: Cube) -> bool:
        return not (
            self.xmax <= other.xmin or
            self.ymax <= other.ymin or
            self.zmax <= other.zmin or
            self.xmin >= other.xmax or
            self.ymin >= other.ymax or
            self.zmin >= other.zmax
        )


def cube_from(line: str) -> Cube:
    words = line.split()
    instruction = words[0]
    ranges = words[1].split(',')
    xrange = [int(num) for num in ranges[0][2:].split('..')]
    yrange = [int(num) for num in ranges[1][2:].split('..')]
    zrange = [int(num) for num in ranges[2][2:].split('..')]
    xmin = xrange[0]
    xmax = xrange[1]
    ymin = yrange[0]
    ymax = yrange[1]
    zmin = zrange[0]
    zmax = zrange[1]
    return Cube(instruction, xmin, xmax, ymin, ymax,zmin, zmax)


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
