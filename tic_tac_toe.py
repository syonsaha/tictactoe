WIN_COMBINATIONS = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def create_board():
    return [" "] * 9


def display_board(board):
    labels = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    print(f" {labels[0]} | {labels[1]} | {labels[2]}")
    print("---+---+---")
    print(f" {labels[3]} | {labels[4]} | {labels[5]}")
    print("---+---+---")
    print(f" {labels[6]} | {labels[7]} | {labels[8]}")


def is_valid_move(board, position):
    return 1 <= position <= 9 and board[position - 1] == " "


def apply_move(board, position, player):
    if not is_valid_move(board, position):
        raise ValueError("Move must be a number from 1 to 9 and the cell must be empty.")
    board[position - 1] = player
    return board


def check_win(board, player):
    return any(all(board[index] == player for index in combo) for combo in WIN_COMBINATIONS)


def check_draw(board):
    return all(cell != " " for cell in board)


def switch_player(player):
    return "O" if player == "X" else "X"


def get_player_move(board, player):
    while True:
        try:
            raw_input = input(f"Player {player}, enter your move (1-9): ")
            position = int(raw_input.strip())
            if is_valid_move(board, position):
                return position
            print("That position is not available. Choose an empty slot from 1 to 9.")
        except ValueError:
            print("Invalid input. Enter a number from 1 to 9.")


def ask_replay():
    while True:
        answer = input("Play again? (y/n): ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please type 'y' or 'n'.")


def play_round():
    board = create_board()
    current_player = "X"

    while True:
        display_board(board)
        position = get_player_move(board, current_player)
        apply_move(board, position, current_player)

        if check_win(board, current_player):
            display_board(board)
            print(f"Player {current_player} wins!")
            break
        if check_draw(board):
            display_board(board)
            print("It's a draw!")
            break

        current_player = switch_player(current_player)


def main():
    print("Welcome to Tic Tac Toe!")
    while True:
        play_round()
        if not ask_replay():
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
