class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        a = ['(','']*n
        res = []
        def dfs(i,used):
            if i>=2*n-1:
                res.append(''.join(a)+(n-used)*')')
                return
            for j in range(0,min(n-used,i//2+1-used)+1):
                if j!=0: a[i] = j*')'
                dfs(i+2,used+j)
                a[i] = ''
        dfs(1,0)
        return res
                


