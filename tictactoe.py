from tkinter import *
import random

HUMAN = None
AI = None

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

def set_choice_buttons(state):
    x_button.config(state = state)
    o_button.config(state=state)


def restart():
    global HUMAN
    HUMAN = None
    set_choice_buttons("normal")
    new_game()

def chooseSymbol(symbol):
    global HUMAN
    if HUMAN is not None:
          return
    
    HUMAN = symbol
    set_choice_buttons("disabled")
    new_game()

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
ai_job = None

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

def run_ai_turn():
    global ai_job
    ai_job = None
    ai_turn()

def next_turn(row, column):
    global ai_job

    if HUMAN is None or ai_job is not None or board[row][column] != "" or get_winner(board) is not None:
     return

    place(row,column,HUMAN)
    if check_game_over():
        return

    label.config(text="AI is thinking...")
    ai_job = window.after(500, run_ai_turn)


def new_game():

    global AI,ai_job

    if ai_job is not None:
        window.after_cancel(ai_job)
        ai_job = None

    for row in range(3):
        for column in range(3):
            board[row][column] =""
            buttons[row][column].config(text = "", bg = "#F0F0F0")

    if HUMAN is None:
        label.config(text="Choose X or o to start.")
        return

    AI = "o" if HUMAN == "X" else "X"

    if AI == "X":
        label.config(text="AI is thinking...")
        window.update()
        ai_turn()
    else:
        label.config(text="You are " + HUMAN + "- your turn")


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

    reset_button = Button(text = "restart", font=('consolas', 20), command = restart)
    reset_button.pack(side="top")

    choice_frame = Frame(window)
    choice_frame.pack()

    x_button = Button(choice_frame, text=("Play as X"), font=('consolas',20), command = lambda:chooseSymbol("X"))
    x_button.pack(side = "left")
    o_button = Button(choice_frame, text=("Play as o"), font=('consolas',20), command = lambda:chooseSymbol("o"))
    o_button.pack(side = "left")

    frame = Frame(window)
    frame.pack()

    for row in range (3):
        for column in range(3):
            buttons[row][column] = Button(frame, text = "", font = ('consolas', 40), width = 5, height = 2, command=lambda row=row, column = column: next_turn(row,column))
            buttons[row][column].grid(row=row, column=column)

    new_game()
    window.mainloop()



