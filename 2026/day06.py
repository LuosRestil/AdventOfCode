import time
from input_helpers import readlines


def main():
    filename = 'day06.txt'
    lines = readlines(filename)
    graph = dict()
    for line in lines:
        node, connection_str = line.split('-')
        connections = connection_str.split(',')
        if node not in graph:
            graph[node] = []
        for connection in connections:
            graph[node].append(connection)
            if connection not in graph:
                graph[connection] = []
            graph[connection].append(node)

    outer = [key for key in graph if len(graph[key]) < 4]
    seen = set(outer)
    curr = set(outer)
    while len(curr) > 1:
        nxt = set()
        for key in curr:
            connections = graph[key]
            new = [connection for connection in connections if connection not in seen]
            seen.update(new)
            nxt.update(new)
        curr = nxt
    print(f'Part 1: {curr.pop()}')  # 1533


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
