from collections import deque
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        directions = [(0,1), (1,0), (-1,0), (0, -1)]

        def dfs(x, y):
            if x < 0 or y < 0 or x == len(board) or y == len(board[0]) or board[x][y] == 'X' or board[x][y] == "XO":
                return
            
            board[x][y] = "XO"
            for a, b in directions:
                dfs(x + a, y + b)

        for i in range(len(board)):
            if board[i][0] == 'O':
                dfs(i, 0)
            if board[i][len(board[0]) - 1] == 'O':
                dfs(i, len(board[0]) - 1)
            
        for j in range(len(board[0])):
            if board[0][j] == 'O':
                dfs(0, j)
            if board[len(board) - 1][j]== 'O':
                dfs(len(board) - 1, j)
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == 'XO':
                    board[i][j] = 'O'