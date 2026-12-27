class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        inf = 2147483647
        ni = len(grid)
        nj = len(grid[0])
        q = deque()
        p = [[0] * nj for _ in range(ni)]
        a = [[0] * nj for _ in range(ni)]
        for i in range(ni):
            for j in range(nj):
                is_p = i == 0 or j == 0
                is_a = i == ni - 1 or j == nj - 1
                if is_p:
                    p[i][j] = 1
                if is_a:
                    a[i][j] = 1
                if is_p or is_a:
                    q.append((i, j))
        while(q):
            n = len(q)
            for _ in range(n):
                x,y = q.popleft()
                for i,j in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = x + i, y + j
                    if 0<=nr<ni and 0<=nc<nj and grid[nr][nc] >= grid[x][y]:
                        if (p[x][y] and not p[nr][nc]) or (a[x][y] and not a[nr][nc]):
                            p[nr][nc] = p[x][y] or p[nr][nc]
                            a[nr][nc] = a[x][y] or a[nr][nc]
                            q.append((nr,nc))
            # print(x,y)
            # print(*(i for i in p),*(j for j in a),sep="\n")
            # print()
        return([[i,j] for i in range(ni) for j in range(nj) if p[i][j]==1 and a[i][j]==1])
                