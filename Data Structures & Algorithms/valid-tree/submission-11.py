from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False
        adj = {}
        for i in range(n):
            adj[i] = []
        for i,j in edges:
            adj[j].append(i)
            adj[i].append(j)
        q = deque()
        q.append(0)
        res = {0}
        while(q):
            x = q.popleft()
            for i in adj[x]:
                if i not in res:
                    res.add(i)
                    q.append(i)
        return len(res) == n