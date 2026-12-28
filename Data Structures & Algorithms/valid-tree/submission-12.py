
# Definition for a Node.
class Solution:
    def has_cycle_undirected_and_connected(self, V, adj):
        state = [0] * V  # 0: unvisited, 1: visiting, 2: visited

        def dfs(u,parent):
            state[u] = 1
            for v in adj[u]:
                if state[v] == 1:
                    if v!=parent:
                        return True
                else:
                    if dfs(v,u):
                        return True
            return False

        if dfs(0,-1):
            return False
        return state.count(0)==0

    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = {}
        for i in range(n):
            adj[i] = []
        for i,j in edges:
            adj[j].append(i)
            adj[i].append(j)
        return self.has_cycle_undirected_and_connected(n,adj)
        