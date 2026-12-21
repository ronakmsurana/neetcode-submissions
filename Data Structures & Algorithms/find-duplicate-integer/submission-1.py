class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        s = set(nums)
        return (sum(nums) - sum(s))//(n-len(s))