 import math

def print_board(board):
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")
    print()

def check_winner(board, player):
    win_conditions = [, [3, 4, 5], [6, 7, 8], # Rows, [1, 4, 7], [2, 5, 8], # Columns, [2, 4, 6]             # Diagonals
    ]
    return any(all(board[i] == player for i in combo) for combo in win_conditions)

def is_draw(board):
    return " " not in board

def minimax(board, depth, is_maximizing):
    if check_winner(board, "O"):
        return 10 - depth  # AI wins (prefers faster wins)
    if check_winner(board, "X"):
        return depth - 10  # Human wins (prefers slower losses)
    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth + 1, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score

def get_best_move(board):
    best_score = -math.inf
    best_move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                best_move = i
    return best_move

def play_game():
    board = [" "] * 9
    print("Board positions are 0-8 (top-left to bottom-right).")
    print_board([str(i) for i in range(9)])

    while True:
        # Human Turn
        move = int(input("Enter your move (0-8): "))
        if board[move] != " ":
            print("Invalid move. Try again.")
            continue
        board[move] = "X"
        print_board(board)

        if check_winner(board, "X"):
            print("You win!")
            break
        if is_draw(board):
            print("It's a draw!")
            break

        # AI Turn
        print("AI is thinking...")
        ai_move = get_best_move(board)
        board[ai_move] = "O"
        print_board(board)

        if check_winner(board, "O"):
            print("AI wins!")
            break
        if is_draw(board):
            print("It's a draw!")
            break

if __name__ == "__main__":
    play_game()
