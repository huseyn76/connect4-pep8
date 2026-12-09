board = [[' ' for _ in range(7)] for _ in range(6)]
turn = 0
players = ['X', 'O']
def show():
    print(" 1 2 3 4 5 6 7")
    for r in range(6):
        row_str = "| "
        for c in range(7):
            row_str += board[r][c] + " "
        print(row_str + "|")
    print(" -------------")
def drop(col, p):
    for r in range(5,-1,-1):
        if board[r][col]==' ':
            board[r][col]=p
            return True
    return False
def check_win(p):
    # horizontal
    for r in range(6):
        for c in range(4):
            if board[r][c]==p and board[r][c+1]==p and board[r][c+2]==p and board[r][c+3]==p:
                return True
    # vertical
    for r in range(3):
        for c in range(7):
            if board[r][c]==p and board[r+1][c]==p and board[r+2][c]==p and board[r+3][c]==p:
                return True
    # diag down-right
    for r in range(3):
        for c in range(4):
            if board[r][c]==p and board[r+1][c+1]==p and board[r+2][c+2]==p and board[r+3][c+3]==p:
                return True
    # diag up-right
    for r in range(3,6):
        for c in range(4):
            if board[r][c]==p and board[r-1][c+1]==p and board[r-2][c+2]==p and board[r-3][c+3]==p:
                return True
    return False
def full():
    for r in range(6):
        for c in range(7):
            if board[r][c]==' ':
                return False
    return True
while True:
    show()
    p = players[turn % 2]
    move = input("Player " + p + " choose col (1-7): ")
    col = int(move) - 1
    if col < 0 or col >= 7:
        print("Bad col")
        continue
    if not drop(col, p):
        print("Full col")
        continue
    if check_win(p):
        show()
        print("Player " + p + " wins!")
        break
    if full():
        show()
        print("Draw!")
        break
    turn += 1