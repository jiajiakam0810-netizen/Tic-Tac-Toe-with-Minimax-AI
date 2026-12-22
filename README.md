# Tic-Tac-Toe-with-Minimax-AI

A Tic-Tac-Toe game built with Python and Tkinter, where you play against an unbeatable AI powered by the minimax algorithm.

<img width="988" height="1010" alt="image" src="https://github.com/user-attachments/assets/6b546557-fd98-4793-a7e8-4335af89d281" />

## Features

- Play against an AI that never loses (the best you can do is draw)
- Symbols are assigned randomly each game, so you may play as X or O
- Winning cells are highlighted in green, and a tie turns the board yellow
- Restart button to start a new game at any time

## How it works

The project is split into two layers:

| Layer | What it does |
|---|---|
| **Game logic** | Works only on a plain 3x3 list (`""`, `"X"`, `"O"`). Contains win detection and the AI. |
| **GUI** | Tkinter buttons that display the board and send clicks to the game logic. |

Keeping the AI separate from the GUI means it can test thousands of imaginary moves without touching the buttons.

### Win detection

All 8 winning lines (3 rows, 3 columns, 2 diagonals) are generated with loops in `make_win_lines()` instead of being typed out by hand. `winning_line()` checks whether any line is filled with the same symbol.

### The AI: minimax

For every empty cell, the AI tries a move, simulates every possible way the game could continue (assuming both players play perfectly), then undoes the move (backtracking). It picks the move with the best score.

| Outcome | Score |
|---|---|
| AI wins | `10 - depth` |
| Human wins | `depth - 10` |
| Tie | `0` |

Subtracting `depth` makes the AI prefer winning sooner and losing later. On the AI's turn it picks the **highest** score (`max`), and on the human's turn it assumes the **lowest** score (`min`). If several moves tie for the best score, one is chosen at random.

## What I learned

- How the minimax algorithm and recursion work
- Backtracking (place a move, evaluate it, undo it)
- Separating game logic from the user interface

## Possible improvements

- Let the player choose X or O (completed)
- Add difficulty levels (for example a depth-limited AI)
- Make a design for the layout
