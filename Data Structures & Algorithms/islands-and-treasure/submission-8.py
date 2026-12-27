from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:   
        queue = deque([])
        INF = 2**31 - 1

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    queue.append((r,c))
        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()
                if r+1 < len(grid) and grid[r+1][c] == INF:
                    queue.append((r+1,c))
                    grid[r+1][c] = grid[r][c]+1
                if r-1 >= 0 and grid[r-1][c] == INF:
                    queue.append((r-1,c))
                    grid[r-1][c] = grid[r][c]+1
                if c+1 < len(grid[0]) and grid[r][c+1] == INF:
                    queue.append((r,c+1))
                    grid[r][c+1] = grid[r][c]+1
                if c-1 >= 0 and grid[r][c-1] == INF:
                    queue.append((r,c-1))
                    grid[r][c-1] = grid[r][c]+1




