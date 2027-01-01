class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        found_bfn = 0
        count_bfn = 0
        prod_bfn = 1 
        found_sln = 0
        count_sln = 0
        prod_sln = 1 
        cur_prod = 1 
        max_p = nums[0]
        count = 0
        for i, x in enumerate(nums):
            if x != 0:
                cur_prod *= x
                if x>0:
                    if found_sln:
                        prod_sln *= x
                        count_sln += 1             
                    if not found_bfn:
                        prod_bfn *=x
                        count_bfn +=1         
                else:
                    prod_sln = 1             
                    count_sln = 0
                    found_sln = x
                    if not found_bfn: found_bfn = x 
                count += 1     
            if x==0 or i == n-1:
                if x==0:
                    max_p = max(max_p,0)
                if count:
                    max_p = max(max_p,cur_prod)
                    if cur_prod<0:
                        if found_bfn and count>1:
                            t1 = t2 = cur_prod//found_bfn
                            if count_bfn: 
                                t1 //= prod_bfn 
                                t2 = prod_bfn
                            max_p = max(max_p,t1,t2)
                        if found_sln and count>1:
                            t1 = t2 = cur_prod//found_sln
                            if count_sln:
                                t1 //= prod_sln
                                t2 = prod_sln               
                            max_p = max(max_p,t1,t2)
                found_bfn, count_bfn, found_sln, count_sln, count = 0,0,0,0,0
                prod_bfn, prod_sln, cur_prod = 1,1,1
        return max_p

                
                




