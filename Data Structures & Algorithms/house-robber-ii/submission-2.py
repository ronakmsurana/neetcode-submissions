class Solution:
    def rob(self, num: List[int]) -> int:
        n = len(num)
        def mrob(nums):
            if len(nums) == 1:
                return nums[0]
            dp = [0] * (len(nums))
            
            dp[0], dp[1] = nums[0], max(nums[0], nums[1])

            for i in range(2, len(nums)):
                dp[i] = max(nums[i] + dp[i-2], dp[i-1])
            
            return max(dp)
        if n==1:
                return num[0]
        return max(mrob(num[0:n-1]),mrob(num[1:]))