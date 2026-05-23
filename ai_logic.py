import random
from copy import deepcopy


def move_left(board):
    new_board = [row[:] for row in board]
    score = 0
    changed = False
    for i in range(4):
        # compress
        row = [v for v in new_board[i] if v != 0]
        # merge
        merged = []
        skip = False
        for j in range(len(row)):
            if skip:
                skip = False
                continue
            if j + 1 < len(row) and row[j] == row[j + 1]:
                merged.append(row[j] * 2)
                score += row[j] * 2
                skip = True
            else:
                merged.append(row[j])
        merged.extend([0] * (4 - len(merged)))
        if merged != new_board[i]:
            changed = True
        new_board[i] = merged
    return new_board, score, changed


def reverse(board):
    return [row[::-1] for row in board]


def transpose(board):
    return [list(row) for row in zip(*board)]


def move_right(board):
    b, s, c = move_left(reverse(board))
    return reverse(b), s, c


def move_up(board):
    b, s, c = move_left(transpose(board))
    return transpose(b), s, c


def move_down(board):
    b, s, c = move_right(transpose(board))
    return transpose(b), s, c


MOVES = {
    'a': move_left,
    'd': move_right,
    'w': move_up,
    's': move_down,
}


def empty_cells(board):
    return [(i, j) for i in range(4) for j in range(4) if board[i][j] == 0]


def spawn_tile(board, rng=random):
    cells = empty_cells(board)
    if not cells:
        return board
    i, j = rng.choice(cells)
    board[i][j] = 4 if rng.random() < 0.1 else 2
    return board


def is_game_over(board):
    if empty_cells(board):
        return False
    for move_fn in MOVES.values():
        _, _, changed = move_fn(board)
        if changed:
            return False
    return True


def max_tile(board):
    return max(max(row) for row in board)