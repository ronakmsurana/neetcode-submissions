class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=3:
            return n
        x= [0] *(n+1)
        x[1],x[2],x[3] = 1,2,3
        for i in range(4,n+1):
            x[i] = x[i-1] + x[i-2]
        return x[n]