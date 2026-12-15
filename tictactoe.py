from tkinter import *
import random

HUMAN = "X"
AI = "o"

def make_win_lines(size = 3):
    lines = []
    for i in range(size):
        lines.append([(i,j) for j in range (size)])
        lines.append([(j,i) for j in range (size)])
    lines.append([(i,i) for i in range (size)])
    lines.append([(i, size-1-i) for i in range (size)])
    return lines

win_Lines = make_win_lines()


# ------- Game Logic (plain list) ----------

def winning_line(board):
    for line in win_Lines:
        first_row, first_column = line[0]
        first = board[first_row][first_column]
        if first != "" and all (board[row][column] == first for row, column in line):
            return line
    return None

def get_winner(board):
    line = winning_line(board)
    if line:
        row,column = line[0]
        return board[row][column]
    if all(cell != "" for row in board for cell in row):
        return "Tie"
    return None

def best_move():
    def search(depth, is_maximizing):
        result = get_winner(board)
        if result == AI:
            return 10 - depth
        if result == HUMAN:
            return depth - 10
        if result == "Tie":
            return 0
    
        if is_maximizing:
            best_score = -1000
            for row in range(3):
                for column in range(3):
                    if board[row][column] == "":
                        board[row][column] = AI
                        best_score = max(best_score, search(depth + 1, False))
                        board[row][column] = ""
            return best_score
    
        else:
            best_score= 1000
            for row in range(3):
                for column in range(3):
                    if board[row][column] == "":
                        board[row][column] = HUMAN
                        best_score = min(best_score, search(depth + 1, True))
                        board[row][column] = ""
            return best_score

    best_score = -1000
    best_moves = []
    for row in range(3):
        for column in range (3):
            if board[row][column] == "":
                board[row][column] = AI
                score = search(1, False)
                board[row][column] = ""
                if score > best_score:
                    best_score = score
                    best_moves = [(row, column)]
                elif score == best_score:
                    best_moves.append((row, column))

    if best_moves:
        return random.choice(best_moves)
    return None

#-------------GUI----------------

def place(row,column,symbol):
    board[row][column] = symbol
    buttons[row][column].config(text=symbol)

def check_game_over():
    result = get_winner(board)
    if result is None:
        return False

    if result == "Tie":
        label.config(text = "Tie!")
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg = "yellow")

    else:
        label.config(text = result + " wins!")
        for row, column in winning_line(board):
            buttons[row][column].config(bg = "green")

    return True

def ai_turn():
    move = best_move()
    if move is not None:
        place(move[0], move[1], AI)
    if not check_game_over():
        label.config(text = "You are " + HUMAN + " - your turn")

def next_turn(row, column):
    if board[row][column] != "" or get_winner(board) is not None:
        return

    place(row,column,HUMAN)
    if check_game_over():
        return

    label.config(text ="AI is thinking...")
    window.update()
    window.after(500,ai_turn())


def new_game():
    global HUMAN,AI

    HUMAN = random.choice(["X", "o"])
    AI = "O" if HUMAN == "X" else "X"

    for row in range(3):
        for column in range(3):
            board[row][column] =""
            buttons[row][column].config(text = "", bg = "#F0F0F0")


if __name__ == "__main__":
    window = Tk()
    window.title("Tic-Tac-Toe")
    window.geometry("800x900")

    board = [["", "", ""],
             ["", "", ""],
             ["", "", ""]]
    
    buttons = [[0,0,0], 
               [0,0,0], 
               [0,0,0]]

    label = Label(text = "", font = ('consolas', 40))
    label.pack(side="top")

    reset_button = Button(text = "restart", font=('consolas', 20), command = new_game)
    reset_button.pack(side="top")

    frame = Frame(window)
    frame.pack()

    for row in range (3):
        for column in range(3):
            buttons[row][column] = Button(frame, text = "", font = ('consolas', 40), width = 5, height = 2, command=lambda row=row, column = column: next_turn(row,column))
            buttons[row][column].grid(row=row, column=column)

    new_game()
    window.mainloop()



