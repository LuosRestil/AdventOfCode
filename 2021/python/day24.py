import time
import os


def main():
    filename = 'day22.txt'
    path = os.path.join(os.path.dirname(__file__), 'inputs', filename)
    infile = open(path, 'r')
    lines = infile.read().splitlines()
    infile.close()

    alu = {'x': 0, 'y': 0, 'z': 0, 'w': 0}



if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
