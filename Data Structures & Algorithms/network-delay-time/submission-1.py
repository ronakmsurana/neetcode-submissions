import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        def dijkstra(adj, start):
            num_nodes = len(adj)
            distances = [-1] * num_nodes
            distances[start] = 0

            # Min-heap storing (current_distance, node)
            pq = [(0, start)]

            while pq:
                current_dist, u = heapq.heappop(pq)

                # Skip if we already found a shorter path to u
                if current_dist > distances[u]:
                    continue

                for v, weight in adj[u]:
                    distance = current_dist + weight

                    # Relaxation step: update if a shorter path is found
                    if distance < distances[v] or distances[v]==-1:
                        distances[v] = distance
                        heapq.heappush(pq, (distance, v))

            return distances

        adj = [[] for _ in range(n)]
        t = len(times)
        for i,j,w in times:
            adj[i-1].append((j-1,w))
        d = dijkstra(adj,k-1)

        for i in d:
            if i == -1:
                return -1
        return max(d)
        
