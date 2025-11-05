import matplotlib.pyplot as plot
board = ["", "", "", "", "", "", "", "", ""]
xoro = "x"
wins = [] #start with an empty list and keep track of who wins and loses.

def printBoardAsGrid():
    print("[" + board[0] + "] [" + board[1] + "] [" + board[2] + "]")
    print("[" + board[3] + "] [" + board[4] + "] [" + board[5] + "]")
    print("[" + board[6] + "] [" + board[7] + "] [" + board[8] + "]")


def won(a, b, c):
    return board[a] == xoro and board[b] == xoro and board[c] == xoro

while True:
    for i in range(9):
        printBoardAsGrid()

        try:
            turn = int(input("Place a number by typing 1-9: ")) - 1
        except ValueError:
            print("Invalid input. Please enter a number from 1 to 9.")
            i -= 1
            continue

        if turn < 0 or turn > 8:
            print("Out of range. Please choose a number from 1 to 9.")
            i -= 1
            continue

        if board[turn] != "":
            print("That spot is already taken. Try again.")
            i -= 1
            continue

        board[turn] = xoro

        if (
                won(0, 1, 2) or won(3, 4, 5) or won(6, 7, 8) or
                won(0, 3, 6) or won(1, 4, 7) or won(2, 5, 8) or
                won(0, 4, 8) or won(2, 4, 6)
        ):

            wins.append(xoro)
            break

        if xoro == "x":
            xoro = "o"
        else:
            xoro = "x"

    print("total wins: ", wins)
    new_game = input("Press Y to continue, any other key to exit.")
    board = ["", "", "", "", "", "", "", "", ""]
    if(new_game != "Y"):
        plot.pie([wins.count("x"), wins.count("o")], labels=["X Wins", "O Wins"])
        plot.show()
        break
