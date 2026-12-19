import itertools
import random

import pytest

from game_board import GameBoard
from player import MinimaxMachinePlayer, RandomMachinePlayer
from symbol import Symbol

NUMBER_OF_GAMES = 20


def play_game(first_player, second_player):
    """Play a whole game and return the winning symbol, or None for a draw."""
    board = GameBoard()
    players = itertools.cycle([first_player, second_player])
    while board.check_winner() is None and not board.is_board_full():
        next(players).make_move(board)
    return board.check_winner()


@pytest.mark.parametrize("minimax_symbol", list(Symbol), ids=str)
def test_minimax_blocks_the_opponents_winning_line(minimax_symbol):
    opponent_symbol = minimax_symbol.opponent
    board = GameBoard()
    board[8] = opponent_symbol
    board[5] = minimax_symbol
    board[9] = opponent_symbol

    MinimaxMachinePlayer(minimax_symbol).make_move(board)

    # The opponent threatens the bottom row (7, 8, 9): 7 is the only move that does not lose
    assert board[7] == minimax_symbol


@pytest.mark.parametrize("minimax_symbol", list(Symbol), ids=str)
def test_minimax_never_loses_against_a_random_player(minimax_symbol):
    random.seed(0)
    minimax_player = MinimaxMachinePlayer(minimax_symbol)
    random_player = RandomMachinePlayer(minimax_symbol.opponent)

    # The random player starts, in the centre, so each minimax search is short
    winners = [play_game(random_player, minimax_player) for _ in range(NUMBER_OF_GAMES)]

    assert winners.count(random_player.symbol) == 0
