class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        l = []
        n = len(s)
        for i in wordDict:
            l.append(len(i))
        y = [0]*(n) + [1]
        def rec(x):
            if x==n: return True
            for i,w in enumerate(wordDict):
                if s.startswith(w,x):
                    le = l[i]
                    if y[x+le] == 1:
                        return True
                    if y[x+le] == -1:
                        continue
                    if rec(x+le):
                        y[x+le] = 1
                        return True
                    else:
                        y[x+le] = -1
                    print(y,x)
            return False
        return rec(0)
