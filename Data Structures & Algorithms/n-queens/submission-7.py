class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        p = [-1] * n
        board = {}
        cols = set()
        d = set()
        ad = set()
        for i in range(n):
            board[i] = '.'*i + 'Q' + '.'*(n-i-1)
        res = []
        def solve(x):
            for y in range(n):
                if y in cols or (x-y) in d or (x+y) in ad: continue
                cols.add(y)
                d.add(x-y)
                ad.add(x+y)
                p[x] = y
                if x == n-1: 
                    res.append([board[i] for i in p])
                    cols.remove(y)
                    d.remove(x-y)
                    ad.remove(x+y)
                    return
                solve(x+1)
                cols.remove(y)
                d.remove(x-y)
                ad.remove(x+y)
        solve(0)
        return res
