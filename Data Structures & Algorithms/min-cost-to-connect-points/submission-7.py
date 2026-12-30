class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = []

        # 1. Generate all pairwise edges
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                cost = abs(xi - points[j][0]) + abs(yi - points[j][1])
                edges.append((cost, i, j))

        # 2. Sort edges by Manhattan distance
        edges.sort()

        # 3. Build MST with Union-Find
        uf = UnionFind(n)
        total_cost = 0
        edges_used = 0

        for cost, u, v in edges:
            if uf.union(u, v):
                total_cost += cost
                edges_used += 1
                if edges_used == n - 1:
                    break

        return total_cost