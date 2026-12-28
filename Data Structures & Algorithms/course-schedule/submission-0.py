
# Definition for a Node.
class Solution:
    def has_cycle_directed(self, V, adj):
        state = [0] * V  # 0: unvisited, 1: visiting, 2: visited

        def dfs(u):
            state[u] = 1
            for v in adj[u]:
                if state[v] == 1:
                    return True
                if state[v] == 0 and dfs(v):
                    return True
            state[u] = 2
            return False

        for i in range(V):
            if state[i] == 0:
                if dfs(i):
                    return True
        return False

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = {}
        for i in range(n):
            adj[i] = []
        for i,j in prerequisites:
            adj[i].append(j)
        return not self.has_cycle_directed(n,adj)
