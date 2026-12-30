class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        minHeap = []
        heapq.heappush(minHeap, (grid[0][0], 0, 0))

        directions = [(1,0), (0,1), (-1,0), (0,-1)]

        visited = set()
        visited.add((0,0))

        while minHeap:
            cost, r, c = heapq.heappop(minHeap)
            
            if (r,c) == (N-1, N-1):
                return cost

            for dr, dc in directions:
                neiR, neiC = r+dr, c+dc
                if (
                    neiR < 0
                    or neiR >= N
                    or neiC < 0
                    or neiC >= N
                    or (neiR, neiC) in visited
                ):
                    continue
                visited.add((neiR, neiC))
                heapq.heappush(minHeap, (max(cost, grid[neiR][neiC]), neiR, neiC))