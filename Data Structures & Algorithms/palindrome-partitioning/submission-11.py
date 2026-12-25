class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_pal(x):
            return all(1 if i==i[::-1] else 0 for i in x)
        n = len(s)
        res = []
        cur = [s]
        def check(x):
            if x == n-1:
                x1 = cur[-1]
                if x1 == x1[::-1]:
                    res.append(cur[:])
                return
            t = cur.pop()
            x1 = t[:-(n-x-1)]
            if x==0 or x1 == x1[::-1]:
                cur.append(x1)
                cur.append(t[-(n-x-1):])
                check(x+1)
                cur.pop()
                cur.pop()
            cur.append(t)
            check(x+1)
        check(0)
        return res

                