class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [nums[:]]
        while True:
            pivot = -1
            pivoti = -1
            for i in range(len(nums)-2,-1,-1):
                if nums[i] < nums[i+1]:
                    pivot = nums[i]
                    pivoti = i
                    break
            if pivoti == -1: break
            for i in range(len(nums)-1,-1,-1):
                if nums[i] > pivot:
                    nums[i],nums[pivoti] = nums[pivoti], nums[i]
                    nums[pivoti+1:] = nums[pivoti+1:][::-1]
                    break
            res.append(nums[:])
        return res