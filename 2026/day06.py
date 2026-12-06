import time
import itertools
import math
import copy
from input_helpers import readlines


def main():
    filename = 'day06.txt'
    lines = readlines(filename)
    graph = dict()
    for line in lines:
        node, connection_str = line.split('-')
        connections = connection_str.split(',')
        if node not in graph:
            graph[node] = set()
        for connection in connections:
            graph[node].add(connection)
            if connection not in graph:
                graph[connection] = set()
            graph[connection].add(node)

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
    middle = curr.pop()
    print(f'Part 1: {middle}')

    starting_positions = itertools.permutations(sorted(list(graph[middle]), reverse=True))
    for starting_position in starting_positions:
        board = construct_board(starting_position, middle, graph)
        if board == None:
            continue
        one = (-1, -1)
        two = (-1, -1)
        three = (-1, -1)
        twenty_twenty_six = (-1, -1)
        for row in range(len(board)):
            for col in range(len(board)):
                if board[row][col] == '1':
                    one = (row, col)
                if board[row][col] == '2':
                    two = (row, col)
                if board[row][col] == '3':
                    three = (row, col)
                if board[row][col] == '2026':
                    twenty_twenty_six = (row, col)
        offset_row = 47 - one[0]
        offset_col = 30 - one[1]
        if (
            two[0] + offset_row == 29 and
            two[1] + offset_col == 59 and
            three[0] + offset_row == 56 and
            three[1] + offset_col == 35
        ):
            print(
                f'Part 2: {twenty_twenty_six[0] + offset_row},{twenty_twenty_six[1] + offset_col}')
            break


def construct_board(starting_position, middle, graph):
    graph = copy.deepcopy(graph)
    dim = int(math.sqrt(len(graph)))  # 41
    board = [['' for col in range(dim)] for row in range(dim)]
    middle_idx = dim // 2
    board[middle_idx][middle_idx] = middle

    seen = set()
    seen.add(middle)

    dirs = (
        (0, 1),
        (0, -1),
        (1, 0),
        (-1, 0)
    )

    for i in range(len(dirs)):
        board[middle_idx + dirs[i][0]][middle_idx +
                                       dirs[i][1]] = starting_position[i]
        seen.add(starting_position[i])

    last_unfilled = len(board) * len(board[0])
    while True:
        for row in range(len(board)):
            for col in range(len(board)):
                if board[row][col] != '':
                    continue
                neighbors = []
                for direction in dirs:
                    neighbor = (row + direction[0], col + direction[1])
                    if is_on_board(neighbor, board) and board[neighbor[0]][neighbor[1]] != '':
                        neighbors.append(board[neighbor[0]][neighbor[1]])
                if len(neighbors) == 2:
                    a = neighbors[0]
                    b = neighbors[1]
                    a_connections = graph[a].difference(seen)
                    b_connections = graph[b].difference(seen)
                    common = a_connections & b_connections
                    if len(common) != 1:
                        return None
                    elem = common.pop()
                    board[row][col] = elem
                    seen.add(elem)
        for row in range(len(board)):
            for col in range(len(board)):
                if board[row][col] == '':
                    continue
                connections = graph[board[row][col]].difference(seen)
                if len(connections) == 1:
                    neighbors = []
                    for direction in dirs:
                        neighbor = (row + direction[0], col + direction[1])
                        if is_on_board(neighbor, board) and board[neighbor[0]][neighbor[1]] == '':
                            neighbors.append(neighbor)
                    if len(neighbors) != 1:
                        raise Exception('uhhhhhmmmm')
                    neighbor = neighbors[0]
                    elem = connections.pop()
                    board[neighbor[0]][neighbor[1]] = elem
                    seen.add(elem)

        unfilled = [col for row in board for col in row if col == '']
        if len(unfilled) == 0:
            return board
        elif last_unfilled == len(unfilled):
            raise Exception('no progress')
        else:
            last_unfilled = len(unfilled)


def is_on_board(pos: tuple[int, int], board: list[list[str]]) -> bool:
    return pos[0] >= 0 and pos[1] >= 0 and pos[0] < len(board) and pos[1] < len(board[0])


if __name__ == "__main__":
    start = time.time()
    main()
    print(f"{round((time.time() - start) * 1000, 3)}ms")
