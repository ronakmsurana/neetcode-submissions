
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        inf = 2147483647
        ni = len(grid)
        nj = len(grid[0])
        q = deque()

        for i in range(ni):
            for j in range(nj):
                if grid[i][j] == 0:
                    q.append((i,j))
        
        while(q):
            x,y = q.popleft()
            for i,j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = x + i, y + j
                if 0<=nr<ni and 0<=nc<nj and grid[nr][nc] == inf:
                    grid[nr][nc] = grid[x][y]+1
                    q.append((nr,nc))
                