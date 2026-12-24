from _heapq import *
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        c = 1
        for x, y in points:
            dist = (x ** 2) + (y ** 2)
            heappush_max(heap,[dist, x, y])
            if c>k:
                heappop_max(heap)
            c += 1
        return [[y,z] for x,y,z in heap ]