class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]
        cur = []
        n= len(nums)
        def dfs(x):
            prev = -100
            for i in range(x,n):
                if nums[i]==prev:
                    continue
                cur.append(nums[i])
                res.append(cur[:])
                dfs(i+1)
                cur.pop()
                prev = nums[i]
        dfs(0)
        return res