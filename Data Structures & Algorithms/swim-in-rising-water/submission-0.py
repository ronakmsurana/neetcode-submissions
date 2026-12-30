class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if n == 1:
            return grid[0][0]
        if grid[0][0] == n * n - 1 or grid[n - 1][n - 1] == n * n - 1:
            return n * n - 1

        pq = [(grid[0][0], 0, 0)]
        grid[0][0] = -1
        target = n - 1
        res = 0

        while pq:
            t, r, c = heapq.heappop(pq)
            if t > res:
                res = t
            if r == target and c == target:
                return res

            if r > 0 and grid[r - 1][c] != -1:
                heapq.heappush(pq, (grid[r - 1][c], r - 1, c))
                grid[r - 1][c] = -1
            if r < target and grid[r + 1][c] != -1:
                heapq.heappush(pq, (grid[r + 1][c], r + 1, c))
                grid[r + 1][c] = -1
            if c > 0 and grid[r][c - 1] != -1:
                heapq.heappush(pq, (grid[r][c - 1], r, c - 1))
                grid[r][c - 1] = -1
            if c < target and grid[r][c + 1] != -1:
                heapq.heappush(pq, (grid[r][c + 1], r, c + 1))
                grid[r][c + 1] = -1