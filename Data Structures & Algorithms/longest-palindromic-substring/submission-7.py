class Solution:
    def longestPalindrome(self, s: str) -> str:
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
            if z > m:
                a,b = i - (z-k)//2, i +k-1 + (z-k)//2
                m = z
            i += k
            if m==n: 
                return s[a:b+1]
            if i>n/2 and m>n/2: return s[a:b+1]
        return s[a:b+1]