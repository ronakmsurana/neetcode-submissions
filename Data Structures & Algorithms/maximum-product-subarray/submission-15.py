class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # number of -ve = even
        # number of -ve = odd
        n = len(nums)
        start = 0
        def mult(i, j):
            p = 1
            for x in nums[i:j]:
                p *= x
            return p

        def solve(i, j):
            if j - i == 1:
                return nums[i]
            
            total = mult(i, j)
            if total > 0:
                return total

            left = -1
            for x in range(i, j):
                if nums[x] < 0:
                    left = x
                    break

            right = -1
            for x in range(j-1, i-1, -1):
                if nums[x] < 0:
                    right = x
                    break
            leftm = mult(i, left+1)
            rightm = mult(right, j)
            return max(total/leftm, total/rightm)
        
        res = nums[0]
        start = 0
        for i in range(n):
            if nums[i] == 0:
                if start < i:
                    res = max(res, solve(start, i))
                res = max(0, res)
                start = i + 1
        if start < n:
            res = max(res, solve(start, n))
        return int(res)


        