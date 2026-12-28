class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        memo = defaultdict(list)
        for u, v, t in times :
            memo[u].append((v,t))
        
        heap = [(0, k)]
        heapq.heapify(heap)
        visit = set()
        while heap :
            w1, n1 = heapq.heappop(heap)
            if n1 in visit :
                continue
            visit.add(n1)
            t = w1
            for n2, w2 in memo[n1] :
                heapq.heappush(heap, (w2+w1, n2))

        return t if len(visit) == n else -1
        
                