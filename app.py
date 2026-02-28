from flask import Flask, render_template, request, jsonify
import math
import copy

app = Flask(__name__)

HUMAN = "X"
AI = "O"
EMPTY = ""


def check_winner(board, player):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in wins:
        if board[a] == board[b] == board[c] == player:
            return True
    return False


def is_draw(board):
    return EMPTY not in board


def minimax(board, is_max):

    if check_winner(board, AI):
        return 1
    if check_winner(board, HUMAN):
        return -1
    if is_draw(board):
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, False)
                board[i] = EMPTY
                best = max(best, score)
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True)
                board[i] = EMPTY
                best = min(best, score)
        return best


def best_move(board):
    best_score = -math.inf
    move = -1

    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY

            if score > best_score:
                best_score = score
                move = i

    return move


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    data = request.json
    board = data["board"]

    board = [cell if cell is not None else "" for cell in board]

    if check_winner(board, HUMAN):
        return jsonify({"board": board, "status": "Human wins"})

    if is_draw(board):
        return jsonify({"board": board, "status": "Draw"})

    ai_pos = best_move(board)

    if ai_pos != -1:
        board[ai_pos] = AI

    if check_winner(board, AI):
        status = "AI wins"
    elif is_draw(board):
        status = "Draw"
    else:
        status = "Continue"

    return jsonify({
        "board": board,
        "status": status
    })


if __name__ == "__main__":
    app.run(debug=True)
