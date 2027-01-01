class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        rlt = float("-inf")

        new_arr = []

        m = 0
        count_one = 0
        while m < n:
            if nums[m] == 1:
                rlt = max(rlt, 1)
            elif nums[m] == -1:
                count_one += 1
            else:
                if count_one % 2 == 1:
                    new_arr.append(-1)
                elif count_one != 0:
                    print(count_one)
                    new_arr = new_arr + [-1, -1]
                new_arr.append(nums[m])
                count_one = 0
            m += 1

        if count_one % 2 == 1:
            new_arr.append(-1)
        elif count_one != 0:
            new_arr = new_arr + [-1, -1]

        l = len(new_arr)

        dp = [[new_arr[i] for i in range(l)] for _ in range(l)]

        for i in range(0, l):
            for j in range(i + 1, l):
                new_product = new_arr[j] * dp[i][j - 1]
                rlt = max(rlt, new_product, new_arr[j])
                dp[i][j] = new_product if abs(new_product) > new_arr[j] else new_arr[j]

        return rlt
