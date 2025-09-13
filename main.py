board = [["", "", ""],
         ["", "", ""],
         ["", "", ""]]
from utils import print_board, check_winner
from ai import ai_move

def human_move(board):
    while True:
        try:
            row = int(input("Enter row (0-2): "))
            col = int(input("Enter col (0-2): "))
            if board[row][col] == "":
                board[row][col] = "X"
                break
            else:
                print("Cell already taken. Try again.")
        except:
            print("Invalid input. Try again.")

def play_game():
    board = [["", "", ""], ["", "", ""], ["", "", ""]]
    print_board(board)

    while True:
        human_move(board)
        print_board(board)
        if check_winner(board):
            print(f"{check_winner(board)} wins!")
            break
        if all(cell != "" for row in board for cell in row):
            print("It's a draw!")
            break

        ai_move(board)
        print("AI played:")
        print_board(board)
        if check_winner(board):
            print(f"{check_winner(board)} wins!")
            break
        if all(cell != "" for row in board for cell in row):
            print("It's a draw!")
            break

if __name__ == "__main__":
    play_game()