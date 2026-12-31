class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0: return 0
        c = [-1]*(amount+1)
        m = amount
        def dfs(amount):
            if amount == 0:
                return 0
            if c[amount]!=-1:
                return c[amount]

            res = m+1
            for coin in coins:
                if amount - coin >= 0:
                    res = min(res, 1 + dfs(amount - coin))
            c[amount] = res
            return res

        minCoins = dfs(amount)
        return -1 if minCoins > amount else minCoins
