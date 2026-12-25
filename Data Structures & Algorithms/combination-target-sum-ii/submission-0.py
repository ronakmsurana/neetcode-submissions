class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        m = min(nums)
        nums = sorted([i for i in nums if i<= target])
        if target < m:
            return []
        res = []
        cur = []
        n = len(nums)
        def dfs(psum,rs):
            prev = 0
            for i in range(rs,n):
                if nums[i] == prev:
                    continue
                cur.append(nums[i])
                s = psum+nums[i]
                if s == target:
                    res.append(cur[:])
                if s < target:
                    dfs(s,i+1)
                cur.pop()
                prev = nums[i]
        dfs(0,0)
        return res