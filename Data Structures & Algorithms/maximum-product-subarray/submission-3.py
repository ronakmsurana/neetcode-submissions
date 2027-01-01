class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        found_fn = 0
        found_sln = 0
        bfn = 1
        sln = 0
        cur_prod = 1
        max_p = nums[0]
        count = 0
        count_bfn = 0
        count_sln = 0
        for i, x in enumerate(nums):
            if x != 0:
                cur_prod *= x
                if found_sln:
                    sln *= x
                    count_sln += 1
                if x < 0:
                    if not found_fn:
                        found_fn = x
                    found_sln = x
                    sln = 1
                    count_sln = 0
                if not found_fn:
                    bfn *= x
                    count_bfn += 1
                count += 1

            if x == 0 or i == n - 1:
                if x == 0:
                    max_p = max(max_p, 0)
                if count == 0:
                    continue
                max_p = max(max_p, cur_prod)
                if cur_prod < 0:
                    if found_fn:
                        a = cur_prod // found_fn
                        if count_bfn:
                            a = a // bfn
                            max_p = max(max_p, bfn)
                        if count > count_bfn + 1:
                            max_p = max(max_p, a)
                    if found_sln:
                        a = cur_prod // found_sln
                        if count_sln:
                            a = a // sln
                            max_p = max(max_p, sln)
                        if count > count_sln + 1:
                            max_p = max(max_p, a)
                found_fn, found_sln, bfn, count_bfn, count_sln, sln, cur_prod = 0,0,1,0,0,0,1
                count = 0

        return max_p