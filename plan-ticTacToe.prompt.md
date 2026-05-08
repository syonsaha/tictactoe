## Plan: Tic Tac Toe Console Game

Build a simple Python command-line Tic Tac Toe game with a clean game loop, board rendering, input validation, game-state checks, and optional replay support.

**Steps**
1. Create the core game file `tic_tac_toe.py`.
   - Define the board as a list of 9 cells.
   - Add helper functions: `display_board()`, `get_player_move()`, `apply_move()`, `check_win()`, `check_draw()`, `switch_player()`.
   - Implement the main loop: show board, prompt current player, validate and apply move, check for win/draw, switch players, repeat.
2. Implement user-friendly console input and output.
   - Display the board with positions labeled 1-9.
   - Validate entered moves for range and availability.
   - Show messages for invalid input, current player turn, win, draw, and replay prompt.
3. Add a replay option at the end of a game.
   - Prompt the players to play again or quit.
   - Reset board state cleanly if replaying.
4. Add basic tests in `tests/test_tic_tac_toe.py`.
   - Test win detection for rows, columns, diagonals.
   - Test draw detection.
   - Test move validation and board updating.
5. Optionally add a `README.md`.
   - Document how to run the game and the expected Python version.

**Verification**
1. Run `python tic_tac_toe.py` and play a full game to verify the board renders, moves accept input correctly, and win/draw conditions behave properly.
2. Run `pytest` or execute the test file to verify `check_win()`, `check_draw()`, and move validation logic.

**Decisions**
- The scope is a local two-player console game, not a networked or AI opponent version.
- The implementation will favor clarity and ease of play over advanced features.

**Further considerations**
1. If desired later, add a simple computer opponent using random or minimax logic.
2. Keep the code self-contained so it can run in any standard Python 3 environment.