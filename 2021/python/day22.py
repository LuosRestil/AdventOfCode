import time
import os


def main():
    filename = 'day22.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()

    print(
        f'Part 1: {process([step for step in [cube_from(line) for line in lines] if in_pt1_range(step)])}')
    print(f'Part 2: {process([cube_from(line) for line in lines])}')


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
    return Cube(instruction, xmin, xmax, ymin, ymax, zmin, zmax)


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
            if cube.xmin > other.xmin:
                # print('split left')
                to_add.append(Cube(other.instruction, other.xmin, cube.xmin-1,
                              other.ymin, other.ymax, other.zmin, other.zmax))
                other.xmin = cube.xmin
            # right
            if cube.xmax < other.xmax:
                # print('split right')
                to_add.append(Cube(other.instruction, cube.xmax+1, other.xmax,
                              other.ymin, other.ymax, other.zmin, other.zmax))
                other.xmax = cube.xmax
            # top
            if cube.ymin > other.ymin:
                # print('split top')
                to_add.append(Cube(other.instruction, other.xmin, other.xmax,
                              other.ymin, cube.ymin-1, other.zmin, other.zmax))
                other.ymin = cube.ymin
            # bottom
            if cube.ymax < other.ymax:
                # print('split bottom')
                to_add.append(Cube(other.instruction, other.xmin, other.xmax,
                              cube.ymax+1, other.ymax, other.zmin, other.zmax))
                other.ymax = cube.ymax
            # back
            if cube.zmin > other.zmin:
                # print('split back')
                to_add.append(Cube(other.instruction, other.xmin, other.xmax,
                              other.ymin, other.ymax, other.zmin, cube.zmin-1))
                other.zmin = cube.zmin
            # front
            if cube.zmax < other.zmax:
                # print('split front')
                to_add.append(Cube(other.instruction, other.xmin, other.xmax,
                              other.ymin, other.ymax, cube.zmax+1, other.zmax))
                other.zmax = cube.zmax

            to_remove.append(other)

        cubes += to_add
        cubes = [cube for cube in cubes if cube not in to_remove]
        if cube.instruction == "on":
            cubes.append(cube)
        # print(count_on(cubes))
        # for cube in cubes:
        #     print(f'x:{cube.xmin}..{cube.xmax}, y:{cube.ymin}..{cube.ymax}, z: {cube.zmin}..{cube.zmax}')

    return count_on(cubes)


def count_on(cubes: list[Cube]) -> int:
    return sum([((cube.xmax - cube.xmin)+1) * ((cube.ymax - cube.ymin)+1) * ((cube.zmax - cube.zmin)+1) for cube in cubes])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
