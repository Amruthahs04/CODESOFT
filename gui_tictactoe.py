import tkinter as tk
from tkinter import messagebox
import copy

# Initialize main window
root = tk.Tk()
root.title("🎮 Tic-Tac-Toe AI")
root.configure(bg="#3c2f2f")
root.geometry("400x450")

# Global variables
board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]
game_over = False

# Check winner
def check_winner(b):
    for i in range(3):
        if b[i][0] == b[i][1] == b[i][2] != "":
            return b[i][0]
        if b[0][i] == b[1][i] == b[2][i] != "":
            return b[0][i]
    if b[0][0] == b[1][1] == b[2][2] != "":
        return b[0][0]
    if b[0][2] == b[1][1] == b[2][0] != "":
        return b[0][2]
    return None

# Minimax algorithm
def minimax(b, is_maximizing):
    winner = check_winner(b)
    if winner == "O":
        return 1
    elif winner == "X":
        return -1
    elif all(cell != "" for row in b for cell in row):
        return 0

    if is_maximizing:
        best_score = -float("inf")
        for i in range(3):
            for j in range(3):
                if b[i][j] == "":
                    b[i][j] = "O"
                    score = minimax(b, False)
                    b[i][j] = ""
                    best_score = max(score, best_score)
        return best_score
    else:
        best_score = float("inf")
        for i in range(3):
            for j in range(3):
                if b[i][j] == "":
                    b[i][j] = "X"
                    score = minimax(b, True)
                    b[i][j] = ""
                    best_score = min(score, best_score)
        return best_score

# AI move
def ai_move():
    global board, game_over
    if game_over:
        return
    best_score = -float("inf")
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == "":
                board[i][j] = "O"
                score = minimax(board, False)
                board[i][j] = ""
                if score > best_score:
                    best_score = score
                    move = (i, j)
    if move:
        i, j = move
        board[i][j] = "O"
        buttons[i][j].config(text="O", fg="#5F9188", state="disabled")
        check_game_status()

# Check game status
def check_game_status():
    global game_over
    winner = check_winner(board)
    if winner:
        messagebox.showinfo("Game Over", f"{winner} wins!")
        game_over = True
        disable_all_buttons()
    elif all(cell != "" for row in board for cell in row):
        messagebox.showinfo("Game Over", "It's a draw!")
        game_over = True

# Disable all buttons
def disable_all_buttons():
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(state="disabled")

# Handle player move
def player_move(i, j):
    global board
    if board[i][j] == "" and not game_over:
        board[i][j] = "X"
        buttons[i][j].config(text="X", fg="#ff4081", state="disabled")
        check_game_status()
        if not game_over:
            root.after(300, ai_move)

# Reset game
def reset_game():
    global board, game_over
    board = [["" for _ in range(3)] for _ in range(3)]
    game_over = False
    for i in range(3):
        for j in range(3):
            buttons[i][j].config(text="", state="normal")

# Create buttons
frame = tk.Frame(root, bg="#2E2D2D")
frame.pack(pady=20)
for i in range(3):
    for j in range(3):
        btn = tk.Button(frame, text="", font=("Segoe UI", 20, "bold"), width=5, height=2,
                        bg="#AF8484", fg="white", activebackground="#444", relief="flat",
                        command=lambda i=i, j=j: player_move(i, j))
        btn.grid(row=i, column=j, padx=5, pady=5)
        buttons[i][j] = btn

# Reset button
tk.Button(root, text="🔄 Reset Game", font=("Segoe UI", 12, "bold"),
          bg="#ff4081", fg="white", relief="flat", command=reset_game).pack(pady=10)

root.mainloop()