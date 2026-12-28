# Definition for a Node.
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        n = numCourses
        adj = {}
        inc = [0] * n
        for i in range(n):
            adj[i] = []
            inc[i] = 0
        for i,j in prerequisites:
            adj[j].append(i)
            inc[i] += 1
        q = deque()
        for i in range(n):
            if inc[i] == 0:
                q.append(i)
        res = []
        while(q):
            x = q.popleft()
            res.append(x)
            for i in adj[x]:
                inc[i] -= 1
                if inc[i] == 0:
                    q.append(i)
        if len(res) != n: return []
        return res




