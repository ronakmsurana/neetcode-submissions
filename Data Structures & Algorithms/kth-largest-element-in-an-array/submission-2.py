class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        counts = [0] * 2001
        for num in nums:
            counts[num + 1000] += 1
        
        for i in range(2000, -1, -1):
            k -= counts[i]
            if k <= 0:
                return i - 1000
        
        return 0
