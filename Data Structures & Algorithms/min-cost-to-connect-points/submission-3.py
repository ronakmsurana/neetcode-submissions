class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        def dist(a, b):
            return abs(a[1] - b[1]) + abs(a[0] - b[0])

        n = len(points)
        edges = [set() for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                d = dist(points[i], points[j])
                edges[i].add((d, i, j))
                edges[j].add((d, i, j))

        nc = n
        final = []

        while nc > 1:
            c = list(range(nc))
            round_chosen = set()

            for i in range(nc):
                mini = min(edges[i])
                if mini not in round_chosen:
                    round_chosen.add(mini)
                    final.append(mini)
                    x, y = mini[1], mini[2]
                    old_com, new_com = c[y], c[x]
                    if old_com != new_com:
                        for k in range(len(c)):
                            if c[k] == old_com:
                                c[k] = new_com
                        nc -= 1

            # Re-index surviving components to 0 .. nc-1
            comp_map = {comp: idx for idx, comp in enumerate(set(c))}
            c = [comp_map[comp] for comp in c]

            # Rebuild edges with updated component IDs, dropping internal edges
            cedges = [set() for _ in range(nc)]
            for u_edges in edges:
                for d, x, y in u_edges:
                    cx, cy = c[x], c[y]
                    if cx != cy:
                        a, b = (cx, cy) if cx < cy else (cy, cx)
                        cedges[a].add((d, a, b))
                        cedges[b].add((d, a, b))

            edges = cedges

        return sum(i[0] for i in final)