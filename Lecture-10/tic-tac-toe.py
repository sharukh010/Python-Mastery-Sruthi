board = [
    [" "," "," "],
    [" "," "," "],
    [" "," "," "],
]
turn = True 

while True: 
    board_str = f"""board: 
    +---+---+---+
    | {board[0][0]} | {board[0][1]} | {board[0][2]} |
    +---+---+---+
    | {board[1][0]} | {board[1][1]} | {board[1][2]} |
    +---+---+---+
    | {board[2][0]} | {board[2][1]} | {board[2][2]} |
    +---+---+---+"""
    print(board_str)
    player = "X" if turn else "O"
    print(f"{player} Turn: ")
    row = int(input("Enter the row number: "))
    col = int(input("Enter the col number: "))
    # check if the row and col are valid or not 
    row = row - 1
    col = col - 1 
    if row >= 0 and row <= 2 and col >= 0 and col <= 2: 
        board[row][col] = player 
        turn = not turn 
    else: 
        print("Invalid row/col number..")