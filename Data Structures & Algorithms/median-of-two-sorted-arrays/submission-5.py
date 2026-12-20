class Solution:
    def findMedianSortedArrays(self, n1: List[int], n2: List[int]) -> float:
        m = len(n1)
        n = len(n2)
        if m > n:
            n1,n2 = n2,n1
        m = len(n1)
        n = len(n2)
        if m == 0:
            return (n2[(n-1)//2] + n2[n//2])/2
        tot = (m+n+1)//2
        p1l = max(1,tot-n)
        p1r = min(m,tot)
        p1 = p2 =0
        f = True
        while f:
            p1 = (p1l+p1r)//2
            p2 = tot - p1 
            a1 = n1[p1 - 1] if p1 > 0 else float('-inf')
            b1 = n1[p1] if p1 < m else float('inf')
            a2 = n2[p2 - 1] if p2 > 0 else float('-inf')
            b2 = n2[p2] if p2 < n else float('inf')
            if p1l>p1r or b1 >= a2 and b2 >= a1:
                f = False
            elif b1 < a2:
                p1l = p1 + 1
            elif b2 < a1:
                p1r = p1 - 1

        if (m + n) % 2 == 1:
            return float(max(a1, a2))
        return (max(a1, a2) + min(b1, b2)) / 2
