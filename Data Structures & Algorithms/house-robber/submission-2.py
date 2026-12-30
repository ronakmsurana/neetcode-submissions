class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        cache = [-1]*n
        def dfs(x):
            if x==n-2:
                return max(nums[n-1],nums[n-2])
            if x== n-1:
                return nums[n-1]
            if cache[x+2] == -1:
                cache[x+2] = dfs(x+2)
            if cache[x+1] ==-1:
                cache[x+1] = dfs(x+1)
            return max(nums[x]+cache[x+2],cache[x+1])
        return dfs(0)