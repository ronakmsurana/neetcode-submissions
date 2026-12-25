class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        a = ['(','']*n
        res = []
        def dfs(i,c,u):
            if i>=2*n-1:
                res.append(''.join(a)+c*')')
                return
            # for i in range(i,2*n,2):
            for j in range(0,min(c,i//2+1-u)+1):
                if j!=0: a[i] = j*')'
                dfs(i+2,c-j,u+j)
                a[i] = ''
        dfs(1,n,0)
        return res
                


