board = [' '] * 9
win = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def check():
    for a, b, c in win:
        if board[a] == board[b] == board[c] != ' ': return board[a]
    return 'D' if ' ' not in board else None

def play(i, p):
    board[i] = p
    v = minimax('O' if p == 'X' else 'X')
    board[i] = ' '
    return v

def minimax(p):
    r = check()
    if r: return {'X': 1, 'O': -1, 'D': 0}[r]
    vals = [play(i, p) for i in range(9) if board[i] == ' ']
    return max(vals) if p == 'X' else min(vals)

def show():
    for r in (0, 3, 6): print(board[r:r+3])

while True:
    board[int(input("Player O - Enter position (0-8): "))] = 'O'
    show()
    if check(): break
    move = max([i for i in range(9) if board[i] == ' '], key=lambda i: play(i, 'X'))
    board[move] = 'X'
    print("Player X chose:", move)
    show()
    if check(): break
result = check()
print("DRAW" if result == 'D' else f"Winner: {result}")
