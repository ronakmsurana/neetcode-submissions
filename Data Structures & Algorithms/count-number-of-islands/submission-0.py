class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ni = len(grid)
        nj = len(grid[0])
        def dfs(i,j):
            # Left: (i, j - 1)
            if j - 1 >= 0 and grid[i][j - 1] == '1':
                grid[i][j - 1] = -1
                dfs(i,j-1)

            # Right: (i, j + 1)
            if j + 1 < nj and grid[i][j + 1] == '1':
                grid[i][j + 1] = -1
                dfs(i,j+1)

            # Up: (i - 1, j)
            if i - 1 >= 0 and grid[i - 1][j] == '1':
                grid[i - 1][j] = -1
                dfs(i-1,j)

            # Down: (i + 1, j)
            if i + 1 < ni and grid[i + 1][j] == '1':
                grid[i + 1][j] = -1
                dfs(i+1,j)

        count = 0
        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == '1':
                    count +=1
                    dfs(i,j)
        return count