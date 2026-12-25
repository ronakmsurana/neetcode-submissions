class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        res = []
        cur = []
        def check(start):
            if start == n:
                res.append(cur[:])
                return
            for end in range(start + 1, n + 1):
                sub = s[start:end]
                if sub == sub[::-1]:
                    cur.append(sub)
                    check(end)
                    cur.pop()
        check(0)
        return res