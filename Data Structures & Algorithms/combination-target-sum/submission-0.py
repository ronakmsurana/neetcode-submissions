class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        m = min(nums)
        nums = [i for i in nums if i<= target]
        if target < m:
            return []
        res = []
        cur = []
        n = len(nums)
        def bfs(x,psum,rs):
            if x > target//m:
                return
            for i in range(rs,n):
                cur.append(nums[i])
                s = psum+nums[i]
                if s == target:
                    res.append(cur[:])
                if s < target:
                    bfs(x+1,s,i)
                cur.pop()
        bfs(0,0,0)
        return [list(i) for i in res]