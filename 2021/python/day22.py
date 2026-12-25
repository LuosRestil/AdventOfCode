import time
import os


def main():
    filename = 'day22sample1.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()
    all_steps = [cube_from(line) for line in lines]
    pt1_steps = [step for step in all_steps if in_pt1_range(step)]

    pt1 = process(pt1_steps)
    # pt2 = process(all_steps)

    print(pt1)



    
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
            self.xmax < other.xmin or
            self.ymax < other.ymin or
            self.zmax < other.zmin or
            self.xmin > other.xmax or
            self.ymin > other.ymax or
            self.zmin > other.zmax
        )


def cube_from(line: str) -> Cube:
    words = line.split()
    instruction = words[0]
    ranges = words[1].split(',')
    x_range = [int(num) for num in ranges[0][2:].split('..')]
    y_range = [int(num) for num in ranges[1][2:].split('..')]
    z_range = [int(num) for num in ranges[2][2:].split('..')]
    xmin = x_range[0]
    xmax = x_range[1]
    ymin = y_range[0]
    ymax = y_range[1]
    zmin = z_range[0]
    zmax = z_range[1]
    return Cube(instruction, xmin, xmax, ymin, ymax,zmin, zmax)


def in_pt1_range(cube: Cube) -> bool:
    return (
        cube.xmin >= -50 and cube.xmax <= 50 and
        cube.ymin >= -50 and cube.ymax <= 50 and 
        cube.zmin >= -50 and cube.zmax <= 50
    )


def process(steps: list[Cube]) -> int:
    cubes = []
    for cube in steps:
        to_remove = []
        to_add = []
        for other in cubes:
            if not cube.intersects(other):
                continue
            # left
            if cube.xmin >= other.xmin:
                to_add.append(Cube(other.instruction, other.xmin, cube.xmin-1, other.ymin, other.ymax, other.zmin, other.zmax))
                other.xmin = cube.xmin
            # right
            if cube.xmax <= other.xmax:
                to_add.append(Cube(other.instruction, cube.xmax+1, other.xmax, other.ymin, other.ymax, other.zmin, other.zmax))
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
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, other.ymin, other.ymax, other.zmin, cube.zmin))
                other.zmin = cube.zmin
            # front
            if cube.zmax < other.zmax:
                to_add.append(Cube(other.instruction, other.xmin, other.xmax, other.ymin, other.ymax, cube.ymax, other.ymax))
                other.zmax = cube.zmax

            to_remove.append(other)

        cubes += to_add
        if cube.instruction == "on":
            cubes.append(cube)

    return sum([(cube.xmax - cube.xmin) * (cube.ymax - cube.ymin) * (cube.zmax - cube.zmin) for cube in cubes])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
