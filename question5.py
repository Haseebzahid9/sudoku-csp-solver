import sys
from copy import deepcopy

backtrack_calls = 0
backtrack_failures = 0


def parse_board(filename):
    board = []
    with open(filename) as f:
        for line in f:
            row = [int(c) for c in line.strip()]
            board.append(row)
    return board


def get_peers(r, c):
    peers = set()
    for i in range(9):
        if i != c:
            peers.add((r, i))
        if i != r:
            peers.add((i, c))
    box_r = (r // 3) * 3
    box_c = (c // 3) * 3
    for i in range(box_r, box_r + 3):
        for j in range(box_c, box_c + 3):
            if (i, j) != (r, c):
                peers.add((i, j))
    return peers


def build_domains(board):
    domains = {}
    for r in range(9):
        for c in range(9):
            if board[r][c] != 0:
                domains[(r, c)] = {board[r][c]}
            else:
                domains[(r, c)] = set(range(1, 10))
    return domains


def ac3(domains):
    queue = []
    for r in range(9):
        for c in range(9):
            for peer in get_peers(r, c):
                queue.append(((r, c), peer))

    while queue:
        (xi, xj) = queue.pop(0)
        if revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False
            for peer in get_peers(xi[0], xi[1]):
                if peer != xj:
                    queue.append((peer, xi))
    return True


def revise(domains, xi, xj):
    revised = False
    if len(domains[xj]) == 1:
        val = next(iter(domains[xj]))
        if val in domains[xi]:
            domains[xi].remove(val)
            revised = True
    return revised


def select_unassigned(domains):
    unassigned = [(cell, len(d)) for cell, d in domains.items() if len(d) > 1]
    if not unassigned:
        return None
    unassigned.sort(key=lambda x: x[1])
    return unassigned[0][0]


def is_complete(domains):
    return all(len(d) == 1 for d in domains.values())


def forward_check(domains, cell, value):
    new_domains = deepcopy(domains)
    new_domains[cell] = {value}
    for peer in get_peers(cell[0], cell[1]):
        if value in new_domains[peer]:
            new_domains[peer].remove(value)
            if len(new_domains[peer]) == 0:
                return None
    return new_domains


def backtrack(domains):
    global backtrack_calls, backtrack_failures
    backtrack_calls += 1

    if is_complete(domains):
        return domains

    cell = select_unassigned(domains)
    if cell is None:
        backtrack_failures += 1
        return None

    for value in sorted(domains[cell]):
        new_domains = forward_check(domains, cell, value)
        if new_domains is not None:
            if ac3(new_domains):
                result = backtrack(new_domains)
                if result is not None:
                    return result

    backtrack_failures += 1
    return None


def print_board(domains):
    for r in range(9):
        row = ""
        for c in range(9):
            val = next(iter(domains[(r, c)]))
            row += str(val) + " "
        print(row.strip())


def solve(filename):
    global backtrack_calls, backtrack_failures
    backtrack_calls = 0
    backtrack_failures = 0

    board = parse_board(filename)
    domains = build_domains(board)

    print("\n==============================")
    print(f"Solution for {filename}")
    print("==============================")

    if not ac3(domains):
        print("No solution found after AC-3")
        return

    result = backtrack(domains)

    if result:
        print_board(result)
    else:
        print("No solution found")

    print(f"Backtrack calls: {backtrack_calls}")
    print(f"Backtrack failures: {backtrack_failures}")


boards = ["easy.txt", "medium.txt", "hard.txt", "veryhard.txt"]

for b in boards:
    try:
        solve(b)
    except FileNotFoundError:
        print(f"{b} not found")