class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0
        n = len(s)
        nums = [0]*n + [1]
        nums[n-1] = 1
        not_merged = 0
        for i in range(n-2,-1,-1):
            o = s[i] in ['1','2']
            z = s[i+1] == '0'
            if not o and z:
                return 0
            nums[i] = nums[i+1]
            if not o or not_merged:
                not_merged = 0
            elif z:
                not_merged = 1
            elif s[i] == '1' or s[i+1] <= '6':
                    nums[i] = nums[i+1] + nums[i+2]
        return nums[0]

            
            