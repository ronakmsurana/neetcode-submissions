class Solution:
    def search(self, nums: List[int], t: int) -> int:
        n=len(nums)
        l=0
        r=n-1
        while l<=r:
            m = (l+r)//2
            a = nums[l]
            b = nums[m]
            c = nums[r]
            if t == b:
                return m
            if (a>t>b) or (b>=a and (t<a or t>b)):
                l = m+1
            else:
                r = m-1
        return -1