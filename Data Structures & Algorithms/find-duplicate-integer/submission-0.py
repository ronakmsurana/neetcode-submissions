class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        n = len(nums)
        return (sum(nums) - sum(set(nums)))//(n-len(set(nums)))