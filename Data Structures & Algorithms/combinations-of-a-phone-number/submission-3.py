class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        lets = { '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
            }
        n = len(digits)
        def solve(x):
            if x==n:
                return []
            res = []
            combs = solve(x+1)
            for i in lets[digits[x]]:
                if combs:
                    for c in combs:
                        res.append(i+c)
                else:
                    res.append(i)
            return res
        return solve(0)

