import pytest

from tic_tac_toe import (
    apply_move,
    check_draw,
    check_win,
    create_board,
    is_valid_move,
)


def test_check_win_rows():
    board = create_board()
    board[0] = board[1] = board[2] = "X"
    assert check_win(board, "X")


def test_check_win_columns():
    board = create_board()
    board[0] = board[3] = board[6] = "O"
    assert check_win(board, "O")


def test_check_win_diagonals():
    board = create_board()
    board[0] = board[4] = board[8] = "X"
    assert check_win(board, "X")
    board = create_board()
    board[2] = board[4] = board[6] = "O"
    assert check_win(board, "O")


def test_check_draw():
    board = [
        "X",
        "O",
        "X",
        "X",
        "O",
        "O",
        "O",
        "X",
        "O",
    ]
    assert check_draw(board)
    assert not check_win(board, "X")
    assert not check_win(board, "O")


def test_is_valid_move():
    board = create_board()
    assert is_valid_move(board, 1)
    apply_move(board, 1, "X")
    assert not is_valid_move(board, 1)


def test_apply_move_invalid_position_raises_value_error():
    board = create_board()
    with pytest.raises(ValueError):
        apply_move(board, 0, "X")
    with pytest.raises(ValueError):
        apply_move(board, 10, "O")


def test_apply_move_on_filled_cell_raises_value_error():
    board = create_board()
    apply_move(board, 5, "X")
    with pytest.raises(ValueError):
        apply_move(board, 5, "O")
