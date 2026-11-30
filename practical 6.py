
# 1. MAP COLORING

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

colors = ['Red', 'Green', 'Blue']
color_map = {}

def is_valid(region, color):
    # Check neighboring regions for same color
    for neighbor in graph[region]:
        if color_map.get(neighbor) == color:
            return False
    return True

def map_coloring(regions):
    if not regions:
        return True

    region = regions[0]

    for color in colors:
        if is_valid(region, color):
            color_map[region] = color

            if map_coloring(regions[1:]):
                return True

            del color_map[region]

    return False

print("MAP COLORING:")
if map_coloring(list(graph.keys())):
    for region, color in color_map.items():
        print(region, ":", color)
else:
    print("No solution")


# 2. SUDOKU

board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

def valid_sudoku(row, col, num):
    # Check row and column
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    # Check 3x3 box
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3

    for i in range(start_row, start_row + 3):
        for j in range(start_col, start_col + 3):
            if board[i][j] == num:
                return False

    return True

def solve_sudoku():
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    if valid_sudoku(row, col, num):
                        board[row][col] = num

                        if solve_sudoku():
                            return True

                        board[row][col] = 0

                return False

    return True

print("\nSUDOKU:")
if solve_sudoku():
    for row in board:
        print(row)
else:
    print("No solution")


# 3. N-QUEENS

N = 4
queens = [-1] * N

def is_safe(row, col):
    # Check column and diagonal conflicts
    for i in range(row):
        if queens[i] == col or abs(queens[i] - col) == abs(i - row):
            return False
    return True

def solve_queens(row):
    if row == N:
        return True

    for col in range(N):
        if is_safe(row, col):
            queens[row] = col

            if solve_queens(row + 1):
                return True

            queens[row] = -1

    return False

print("\nN-QUEENS:")
if solve_queens(0):
    for i in range(N):
        for j in range(N):
            if queens[i] == j:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
else:
    print("No solution")
