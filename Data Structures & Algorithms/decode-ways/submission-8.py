class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0

        n = len(s)
        nums = [0] * n + [1]
        nums[n - 1] = 1
        not_merged = False

        for i in range(n - 2, -1, -1):
            is_one_or_two = s[i] in ('1', '2')
            next_is_zero = s[i + 1] == '0'

            if not is_one_or_two and next_is_zero:
                return 0

            nums[i] = nums[i + 1]

            if not is_one_or_two or not_merged:
                not_merged = False
            elif next_is_zero:
                not_merged = True
            elif s[i] == '1' or s[i + 1] <= '6':
                nums[i] += nums[i + 2]

        return nums[0]