class Solution:
    def longestPalindrome(self, s: str) -> str:
        m = 0
        n = len(s)
        def pal(x):
            i = 1
            while x-i >= 0 and x + i < n and s[x-i] == s[x+i]: 
                i += 1
            i -= 1
            return 2*i+1
        def pal2(x):
            i = 1
            while x-i >= 0 and x + i+1 < n and s[x-i] == s[x+i+1]: 
                i += 1
            i -= 1
            return 2*i+2
        a,b = 0,0
        for i in range(n):
            z = pal(i)
            if z > m:
                a,b = i - (z-1)//2, i + (z-1)//2
                m = z
            if i<n-1 and s[i] == s[i+1]:
                z = pal2(i)
                if z > m:
                    a,b = i - (z-2)//2, i + z//2
                    m = z
            if m==n: 
                return s[a:b+1]
            if i>n/2 and m>n/2: return s[a:b+1]
        return s[a:b+1]