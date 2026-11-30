# Practical 4: Tic-Tac-Toe using Minimax
# and Alpha-Beta Pruning

import math

# Create the game board
board = [" "] * 9

# Display the board
def display_board():
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(board[i:i+3]))
        if i < 6:
            print("---+---+---")
    print()

# Check winning condition
def check_winner(player):
    win_positions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for pos in win_positions:
        if all(board[i] == player for i in pos):
            return True

    return False

# Check whether the board is full
def is_draw():
    return " " not in board

# Minimax with Alpha-Beta Pruning
def minimax(is_maximizing, alpha, beta):
    if check_winner("O"):
        return 1

    if check_winner("X"):
        return -1

    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False, alpha, beta)
                board[i] = " "

                best_score = max(best_score, score)
                alpha = max(alpha, best_score)

                if beta <= alpha:
                    break

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True, alpha, beta)
                board[i] = " "

                best_score = min(best_score, score)
                beta = min(beta, best_score)

                if beta <= alpha:
                    break

        return best_score

# Find the best move for computer
def best_move():
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False, -math.inf, math.inf)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    return move

# Main game
print("TIC-TAC-TOE GAME")
print("You are X and Computer is O")

while True:
    display_board()

    # Player move
    try:
        move = int(input("Enter position (1-9): ")) - 1

        if move < 0 or move > 8 or board[move] != " ":
            print("Invalid move! Try again.")
            continue

    except ValueError:
        print("Please enter a number.")
        continue

    board[move] = "X"

    if check_winner("X"):
        display_board()
        print("Congratulations! You win!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break

    # Computer move
    computer_move = best_move()
    board[computer_move] = "O"

    print("Computer chose position:", computer_move + 1)

    if check_winner("O"):
        display_board()
        print("Computer Wins!")
        break

    if is_draw():
        display_board()
        print("Game Draw!")
        break
