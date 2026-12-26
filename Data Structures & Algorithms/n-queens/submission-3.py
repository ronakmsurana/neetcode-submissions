class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        p = [-1] * n
        board = {}
        for i in range(n):
            board[i] = '.'*i + 'Q' + '.'*(n-i-1)
        def safe(x,y):
            for i in range(x):
                if p[i] == y or abs(i-x) == abs(p[i]-y): return False
            return True
        res = []
        def solve(x):
            for i in range(n):
                if safe(x,i):
                    p[x] = i
                    if x == n-1: 
                        res.append([board[i] for i in p])
                        return
                    solve(x+1)
        solve(0)
        return res
