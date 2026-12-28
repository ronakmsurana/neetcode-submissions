class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        es = set()
        path = [1]
        def dfs(x,parent):
            for i in adj[x]:
                if visited[i]:
                    if i != parent:
                        path.append(i)
                        return True
                else:
                    visited[i] = 1
                    path.append(i)
                    if dfs(i,x): 
                        return True
                    path.pop()
            return False
        visited = [0]*(n+1)
        adj = [[] for _ in range(n+1)]
        for i,j in edges:
            adj[j].append(i)
            adj[i].append(j)
        visited[1] = 1
        p = dfs(1,-1)
        s = set()
        path = path[path.index(path[-1]):]
        # print(path)
        # for i in range(start,len(path)-1):
        #     s.add((path[i],path[i+1]))
        for x,y in edges[::-1]:
            if x in path and y in path:
                return [x,y]