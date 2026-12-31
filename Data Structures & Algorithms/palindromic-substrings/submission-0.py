class Solution:
    def countSubstrings(self, s: str) -> str:
        m = 0
        n = len(s)
        def pal2(x):
            i = 1
            k = 1
            while x+k<n and s[x+k]==s[x]:
                k += 1
            while x-i >= 0 and x +k-1 +i < n and s[x-i] == s[x+k-1+i]: 
                i += 1
            i -= 1
            return 2*i+k,k
        a,b = 0,0
        i=0
        while i < n:
            z,k = pal2(i)
            i += k
            m+= (z-k)//2 +  (k*k+k)//2
            print(z,k,m)
        return m