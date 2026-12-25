class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_pal(x):
            return all(1 if i==i[::-1] else 0 for i in x)
        n = len(s)
        res = []
        cur = [s]
        def check(x):
            if x == n-1:
                if is_pal(cur):
                    res.append(cur[:])
                return
            if len(cur) >1 and cur[-2] != cur[-2][::-1]:
                return
            t = cur.pop()
            cur.append(t[:-(n-x-1)])
            cur.append(t[-(n-x-1):])
            # print(x,t,cur)
            check(x+1)
            cur.pop()
            cur.pop()
            cur.append(t)
            check(x+1)
        check(0)
        return res

                