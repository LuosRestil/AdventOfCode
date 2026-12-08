import time
import z3
from input_helpers import readlines


def main():
    filename = 'day07.txt'
    lines = readlines(filename)

    s = z3.Solver()

    for line in lines:
        split_line = line.split()
        key = split_line[0]
        a0 = z3.Real(key + '0')
        a1 = z3.Real(key + '1')
        if "is at" in line:
            coords = split_line[-1].split(',')
            s.add(a0 == z3.RealVal(int(coords[0])))
            s.add(a1 == z3.RealVal(int(coords[1])))
        elif "from" in line:
            b = split_line[-1]
            dist = split_line[2].split(',')
            b0 = z3.Real(b + '0')
            b1 = z3.Real(b + '1')
            s.add(a0 == b0 + z3.RealVal(int(dist[0])))
            s.add(a1 == b1 + z3.RealVal(int(dist[1])))
        elif "is between" in line:
            b = split_line[3]
            c = split_line[5]
            b0 = z3.Real(b + '0')
            b1 = z3.Real(b + '1')
            c0 = z3.Real(c + '0')
            c1 = z3.Real(c + '1')
            s.add(a0 == (b0 + c0) / z3.RealVal(2))
            s.add(a1 == (b1 + c1) / z3.RealVal(2))
    result = s.check()
    if result == z3.sat:
        model = s.model()
        for x in model:
            print(x, model[x])
    else:
        print("oh god oh fuck")


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
