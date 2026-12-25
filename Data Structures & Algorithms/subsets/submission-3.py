class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        for num in nums:
            for i in range(len(res)):
                curr = res[i].copy()
                curr.append(num)
                res.append(curr)
        
        return res
        