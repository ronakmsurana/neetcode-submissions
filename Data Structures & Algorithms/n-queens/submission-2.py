class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        p = [-1] * n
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
                        b = []
                        for i in range(n):
                            b.append('.'*p[i] + 'Q' + '.'*(n-p[i]-1))
                        res.append(b)
                        return
                    solve(x+1)
        solve(0)
        return res
