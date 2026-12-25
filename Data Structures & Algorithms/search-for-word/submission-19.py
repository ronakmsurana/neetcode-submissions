class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ni = len(board)
        nj = len(board[0])
        n = len(word)
        def check(board,i,j,cur):
            if cur == n:
                return True
            c = word[cur]
            # Left: (i, j - 1)
            if j - 1 >= 0 and board[i][j - 1] == c:
                board[i][j - 1] = 1
                if cur == n - 1 or check(board, i, j - 1, cur + 1):
                    return True
                board[i][j - 1] = c

            # Right: (i, j + 1)
            if j + 1 < nj and board[i][j + 1] == c:
                board[i][j + 1] = 1
                if cur == n - 1 or check(board, i, j + 1, cur + 1):
                    return True
                board[i][j + 1] = c

            # Up: (i - 1, j)
            if i - 1 >= 0 and board[i - 1][j] == c:
                board[i - 1][j] = 1
                if cur == n - 1 or check(board, i - 1, j, cur + 1):
                    return True
                board[i - 1][j] = c

            # Down: (i + 1, j)
            if i + 1 < ni and board[i + 1][j] == c:
                board[i + 1][j] = 1
                if cur == n - 1 or check(board, i + 1, j, cur + 1):
                    return True
                board[i + 1][j] = c

            return False
        for x in range(ni):
            for y in range(nj):
                if word[0] == board[x][y]: 
                    board[x][y] = 1
                    if check(board,x,y,1):
                        return True
                    board[x][y] = word[0]
        return False

            