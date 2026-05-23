import math
from ai_logic import MOVES, empty_cells, max_tile

cache = {}

def _board_key(board):
    return tuple(tuple(row) for row in board)

def expectimax(board,depth, is_player):
    key = (_board_key(board),depth, is_player)
    if key in cache:
        return cache[key]