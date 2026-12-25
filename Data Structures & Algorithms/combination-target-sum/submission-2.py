class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        m = min(nums)
        nums = sorted([i for i in nums if i<= target])
        if target < m:
            return []
        res = []
        cur = []
        n = len(nums)
        def bfs(psum,rs):
            for i in range(rs,n):
                cur.append(nums[i])
                s = psum+nums[i]
                if s == target:
                    res.append(cur[:])
                if s < target:
                    bfs(s,i)
                cur.pop()
        bfs(0,0)
        return res