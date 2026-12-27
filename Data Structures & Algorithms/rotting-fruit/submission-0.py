class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        inf = 2147483647
        ni = len(grid)
        nj = len(grid[0])
        q = deque()

        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == 2:
                    q.append((i,j))
        c = 0
        while(q):
            n = len(q)
            f = 0
            for _ in range(n):
                x,y = q.popleft()
                for i,j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = x + i, y + j
                    if 0<=nr<ni and 0<=nc<nj and grid[nr][nc] == 1:
                        f = 1
                        grid[nr][nc] = grid[x][y]+1
                        q.append((nr,nc))
            if f:
                c+=1
        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == 1:
                    return -1
        return c
