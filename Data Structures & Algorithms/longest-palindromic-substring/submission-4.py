# Second solution - do even first, then expand to odd 

class Solution:
    def longestPalindrome(self, s: str) -> str:
        length = len(s)
        # Case 1: Odd number palindrome such as 'aba'
        # Case 2: Even number palindrome such as 'aaaa'
        
        maxPalindrome = ""
        i = 0
        while i < length:
            j = i
            while j < length and s[i] == s[j]:
                l, r = i, j
                j += 1

            while l >= 0 and r < length and s[l] == s[r]:
                l -= 1
                r += 1
            if r - l - 1 > len(maxPalindrome):
                maxPalindrome = s[l + 1 : r]
            
            i = j
            
        return maxPalindrome