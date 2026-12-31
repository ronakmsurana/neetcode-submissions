class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0
        n = len(s)
        nums = [0]*n + [1]
        nums[n-1] = 1
        not_merged = [0]*n
        for i in range(n-2,-1,-1):
            o = s[i] in ['1','2']
            z = s[i+1] == '0'
            if not o and z:
                return 0
            if o:
                if not_merged[i+1]:
                    nums[i] = nums[i+1]
                    continue
                if z:
                    nums[i] = nums[i+1]
                    not_merged[i] = 1
                else:
                    if s[i] == '2' and s[i+1] >= '7':
                        nums[i] = nums[i+1]
                    else:
                        nums[i] = nums[i+1] + nums[i+2]
            else:
                nums[i] = nums[i+1]
            print
        return nums[0]

            
            