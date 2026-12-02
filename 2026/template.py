import time
from input_helpers import readlines

def main():
    filename = 'day01.txt'
    lines = readlines(filename)

if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")