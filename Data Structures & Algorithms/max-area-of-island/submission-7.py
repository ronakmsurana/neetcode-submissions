class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ni = len(grid)
        nj = len(grid[0])
        def dfs(i,j):
            r = 0
            if j - 1 >= 0 and grid[i][j - 1] == 1:
                grid[i][j - 1] = -1
                r += 1 + dfs(i,j-1)
            if j + 1 < nj and grid[i][j + 1] == 1:
                grid[i][j + 1] = -1
                r += 1 + dfs(i,j+1)
            if i - 1 >= 0 and grid[i - 1][j] == 1:
                grid[i - 1][j] = -1
                r += 1 + dfs(i-1,j)
            if i + 1 < ni and grid[i + 1][j] == 1:
                grid[i + 1][j] = -1
                r += 1 + dfs(i+1,j)
            return r

        m = 0
        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == 1:
                    grid[i][j] = -1
                    m = max(1+dfs(i,j),m)
        return m