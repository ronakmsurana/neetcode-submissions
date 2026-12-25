class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        for i in range(2**len(nums)):
            res.append([])
            for x in range(len(nums)):
                if i & 1 << x:
                    res[i].append(nums[x])
        return res