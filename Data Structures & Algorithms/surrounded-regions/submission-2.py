class Solution:
    def solve(self, grid: List[List[str]]) -> None:
        ni = len(grid)
        nj = len(grid[0])
        q = deque()
        for i in range(ni):
            for j in range(nj):
                if (i == 0 or j == 0 or i == ni - 1 or j == nj - 1) and grid[i][j] == 'O':
                    grid[i][j] = 1
                    q.append((i, j))
        while(q):
            n = len(q)
            for _ in range(n):
                x,y = q.popleft()
                for i,j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = x + i, y + j
                    if 0<=nr<ni and 0<=nc<nj and grid[nr][nc] == 'O':
                        grid[nr][nc] = 1
                        q.append((nr,nc))
        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == 'O':
                    grid[i][j] = 'X'
                if grid[i][j] == 1:
                    grid[i][j] = 'O'
                

                