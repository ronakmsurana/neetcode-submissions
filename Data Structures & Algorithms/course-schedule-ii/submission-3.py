# Definition for a Node.
class Solution:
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
        if len(res) != n: return []
        return res




