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

    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        adj = {}
        inc = {}
        for i in range(n):
            adj[i] = []
            inc[i] = set()
        for i,j in prerequisites:
            adj[j].append(i)
            inc[i].add(j)
        if self.has_cycle_directed(n,adj):
            return []
        state = [0] * n
        res = []
        q = deque()
        for i in range(n):
            if not inc[i]:
                q.append(i)
        res = []
        while(q):
            x = q.popleft()
            res.append(x)
            for i in adj[x]:
                inc[i].remove(x)
                if not inc[i]:
                    q.append(i)
        return res




