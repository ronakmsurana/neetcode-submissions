class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        def dfs(x):
            for i in adj[x]:
                if not visited[i]:
                    visited[i] = 1
                    dfs(i)
        visited = [0]*n
        adj = [[] for _ in range(n)]
        for i,j in edges:
            adj[j].append(i)
            adj[i].append(j)
        c = 0
        for i in range(n):
            if not visited[i]:
                visited[i] = 1
                c += 1
                dfs(i)
        return c