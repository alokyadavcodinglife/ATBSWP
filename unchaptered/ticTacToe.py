theBoard = {
    "top-L": " ", "top-M": " ", "top-R": " ",
    "mid-L": " ", "mid-M": " ", "mid-R": " ",
    "low-L": " ", "low-M": " ", "low-R": " " 
}

def printBoard(board):
    print(board["top-L"] + '|' + board["top-M"] + "|" + board["top-R"])
    print("-+-+-")
    print(board["mid-L"] + '|' + board["mid-M"] + "|" + board["mid-R"])
    print("-+-+-")
    print(board["low-L"] + '|' + board["low-M"] + "|" + board["low-R"])

def checkWin(board, turn):
    return (
        # Horizontal
        (board["top-L"] == board["top-M"] == board["top-R"] == turn) or
        (board["mid-L"] == board["mid-M"] == board["mid-R"] == turn) or
        (board["low-L"] == board["low-M"] == board["low-R"] == turn) or
        # Vertical
        (board["top-L"] == board["mid-L"] == board["low-L"] == turn) or
        (board["top-M"] == board["mid-M"] == board["low-M"] == turn) or
        (board["top-R"] == board["mid-R"] == board["low-R"] == turn) or
        # Diagonal
        (board["top-L"] == board["mid-M"] == board["low-R"] == turn) or
        (board["top-R"] == board["mid-M"] == board["low-L"] == turn)
    )

turn = "X"
for i in range(9):
    printBoard(theBoard)
    print("Turn for: " + turn + ". Please enter a move:")
    move = input()

    if theBoard.get(move, None) != " ":
        print("Invalid move! Space already taken or doesn't exist.")
        continue

    theBoard[move] = turn

    if checkWin(theBoard, turn):
        printBoard(theBoard)
        print(turn + " wins!")
        break

    turn = "O" if turn == "X" else "X"

else:
    print("It's a tie!")

printBoard(theBoard)
